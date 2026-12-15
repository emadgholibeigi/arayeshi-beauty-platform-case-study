from __future__ import annotations

from django.db.models import Count, Q
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import (
    SKU,
    AttributeDefinition,
    Brand,
    CatalogChangeProposal,
    CatalogName,
    CatalogProjection,
    CatalogRevision,
    Category,
    ConnectorDefinition,
    DuplicateCandidate,
    EntityCandidate,
    ImportBatch,
    MediaAsset,
    Product,
    QualityIssue,
    RecallNotice,
    RevisionEvidence,
    Source,
    SourceSnapshot,
)
from catalog.services import (
    CatalogEntity,
    CatalogWorkflowError,
    activate_recall,
    apply_import,
    create_revision,
    merge_duplicate,
    publish_revision,
    queue_counts,
    rebuild_category_closure,
    review_revision,
    rollback_publication,
    stage_import,
    submit_revision,
    suspend_source_publications,
)
from core.services import audit
from iam.policies import evaluate_access

from .serializers import (
    AttributeDefinitionSerializer,
    BrandMasterSerializer,
    CategorySerializer,
    DashboardSerializer,
    ImportBatchSerializer,
    ImportStageSerializer,
    MediaAssetSerializer,
    MergeResultSerializer,
    ProductMasterSerializer,
    ProposalResultSerializer,
    ProposalSerializer,
    PublicDocumentSerializer,
    PublicListSerializer,
    QueueSerializer,
    ReasonSerializer,
    RecallSerializer,
    ReviewActionSerializer,
    RevisionCreateSerializer,
    RevisionSerializer,
    SKUMasterSerializer,
    SourceSerializer,
    SourceSuspensionResultSerializer,
)


def require_access(request: Request, action: str) -> None:
    if not getattr(request.auth, "mfa_verified_at", None):
        raise PermissionDenied("A recently MFA-verified session is required")
    if request.user.is_superuser:
        return
    decision = evaluate_access(user=request.user, resource="catalog", action=action)
    if not decision.allowed:
        raise PermissionDenied("This catalog action is outside the assigned role and scope")


def workflow_response(error: CatalogWorkflowError) -> ValidationError:
    return ValidationError({"message": str(error), "issues": error.issues})


def pagination(request: Request) -> tuple[int, int]:
    try:
        limit = min(max(int(request.query_params.get("limit", "24")), 1), 100)
        offset = max(int(request.query_params.get("offset", "0")), 0)
    except ValueError as error:
        raise ValidationError("limit and offset must be integers") from error
    return limit, offset


def public_projection_list(request: Request, entity_type: str) -> Response:
    limit, offset = pagination(request)
    query = CatalogProjection.objects.filter(
        target=CatalogProjection.Target.PUBLIC,
        entity_type=entity_type,
        status="ready",
    ).order_by("-updated_at")
    search = request.query_params.get("q", "").strip()
    brand = request.query_params.get("brand", "").strip()
    category = request.query_params.get("category", "").strip()
    lifecycle = request.query_params.get("lifecycle", "").strip()
    if search:
        alias_ids = CatalogName.objects.filter(normalized_value__icontains=search).values_list(
            "entity_id", flat=True
        )
        if entity_type == CatalogRevision.EntityType.BRAND:
            query = query.filter(
                entity_id__in=Brand.objects.filter(
                    Q(canonical_name__icontains=search)
                    | Q(name_fa__icontains=search)
                    | Q(id__in=alias_ids)
                ).values_list("id", flat=True)
            )
        else:
            query = query.filter(
                entity_id__in=Product.objects.filter(
                    Q(canonical_name__icontains=search)
                    | Q(brand__canonical_name__icontains=search)
                    | Q(brand__name_fa__icontains=search)
                    | Q(id__in=alias_ids)
                ).values_list("id", flat=True)
            )
    if entity_type == CatalogRevision.EntityType.PRODUCT:
        product_filter = Q(published_revision__isnull=False)
        if brand:
            product_filter &= Q(brand__slug=brand)
        if category:
            product_filter &= Q(category__slug=category)
        if lifecycle:
            product_filter &= Q(lifecycle=lifecycle)
        market = request.query_params.get("market", "").strip().upper()
        if market:
            product_filter &= Q(skus__market=market)
        if brand or category or lifecycle or market:
            product_ids = Product.objects.filter(product_filter).values_list("id", flat=True)
            query = query.filter(entity_id__in=product_ids)
    count = query.count()
    results = list(query.values_list("document", flat=True)[offset : offset + limit])
    return Response(
        {
            "count": count,
            "next_offset": offset + limit if offset + limit < count else None,
            "results": results,
        }
    )


class PublicCategoryListView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(responses=CategorySerializer(many=True))
    def get(self, request: Request) -> Response:
        categories = Category.objects.filter(active=True).select_related("parent", "source")
        return Response(CategorySerializer(categories, many=True).data)


class PublicCategoryDetailView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(responses=CategorySerializer)
    def get(self, request: Request, slug: str) -> Response:
        category = Category.objects.filter(slug=slug, active=True).first()
        if not category:
            raise NotFound("Published category not found")
        descendants = category.closure_descendants.values_list("descendant_id", flat=True)
        product_ids = Product.objects.filter(
            category_id__in=descendants, published_revision__isnull=False
        ).values_list("id", flat=True)
        products = CatalogProjection.objects.filter(
            target=CatalogProjection.Target.PUBLIC,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            entity_id__in=product_ids,
        ).values_list("document", flat=True)[:24]
        data = CategorySerializer(category).data
        data["children"] = CategorySerializer(category.children.filter(active=True), many=True).data
        data["products"] = list(products)
        return Response(data)


class PublicBrandListView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(operation_id="catalog_brand_list", responses=PublicListSerializer)
    def get(self, request: Request) -> Response:
        return public_projection_list(request, CatalogRevision.EntityType.BRAND)


class PublicBrandDetailView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(operation_id="catalog_brand_retrieve", responses=PublicDocumentSerializer)
    def get(self, request: Request, slug: str) -> Response:
        brand = Brand.objects.filter(slug=slug).first()
        if not brand:
            raise NotFound("Brand not found")
        if brand.merged_into_id:
            canonical_brand = brand.merged_into
            if canonical_brand is None:
                raise NotFound("Canonical brand not found")
            return Response(
                {"canonical_slug": canonical_brand.slug, "redirect": True},
                status=status.HTTP_308_PERMANENT_REDIRECT,
            )
        projection = CatalogProjection.objects.filter(
            target=CatalogProjection.Target.PUBLIC,
            entity_type=CatalogRevision.EntityType.BRAND,
            entity_id=brand.id,
            status="ready",
        ).first()
        if not projection:
            raise NotFound("Published brand not found")
        data = dict(projection.document)
        data["products"] = list(
            CatalogProjection.objects.filter(
                target=CatalogProjection.Target.PUBLIC,
                entity_type=CatalogRevision.EntityType.PRODUCT,
                entity_id__in=brand.products.values_list("id", flat=True),
            ).values_list("document", flat=True)[:24]
        )
        return Response(data)


class PublicProductListView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(operation_id="catalog_product_list", responses=PublicListSerializer)
    def get(self, request: Request) -> Response:
        return public_projection_list(request, CatalogRevision.EntityType.PRODUCT)


class PublicProductDetailView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(operation_id="catalog_product_retrieve", responses=PublicDocumentSerializer)
    def get(self, request: Request, slug: str) -> Response:
        product = Product.objects.filter(slug=slug).first()
        if not product:
            raise NotFound("Product not found")
        if product.merged_into_id:
            canonical_product = product.merged_into
            if canonical_product is None:
                raise NotFound("Canonical product not found")
            return Response(
                {"canonical_slug": canonical_product.slug, "redirect": True},
                status=status.HTTP_308_PERMANENT_REDIRECT,
            )
        projection = CatalogProjection.objects.filter(
            target=CatalogProjection.Target.PUBLIC,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            entity_id=product.id,
            status="ready",
        ).first()
        if not projection:
            raise NotFound("Published product not found")
        return Response(projection.document)


class PublicSKUDetailView(APIView):  # type: ignore[misc]
    permission_classes = [AllowAny]

    @extend_schema(responses=PublicDocumentSerializer)
    def get(self, request: Request, sku_id: str) -> Response:
        projection = CatalogProjection.objects.filter(
            target=CatalogProjection.Target.PUBLIC,
            entity_type=CatalogRevision.EntityType.SKU,
            entity_id=sku_id,
            status="ready",
        ).first()
        if not projection:
            raise NotFound("Published SKU not found")
        return Response(projection.document)


class CatalogDashboardView(APIView):  # type: ignore[misc]
    @extend_schema(responses=DashboardSerializer)
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        coverage = {
            item["coverage_level"]: item["count"]
            for item in Brand.objects.values("coverage_level").annotate(count=Count("id"))
        }
        return Response(
            {
                "coverage": {
                    "brands": coverage,
                    "products_published": Product.objects.filter(
                        published_revision__isnull=False
                    ).count(),
                    "skus_published": SKU.objects.filter(published_revision__isnull=False).count(),
                    "candidates": EntityCandidate.objects.count(),
                },
                "quality": {
                    "open_issues": QualityIssue.objects.filter(status="open").count(),
                    "conflicts": CatalogRevision.objects.exclude(conflict_status="clear").count(),
                    "stale_products": Product.objects.filter(
                        next_review_at__lte=timezone.now()
                    ).count(),
                    "mean_completeness": 0,
                },
                "queues": queue_counts(),
                "sources": {
                    "active": Source.objects.filter(status=Source.Status.ACTIVE).count(),
                    "legal_review": Source.objects.filter(status=Source.Status.REVIEW).count(),
                    "raw_snapshots": SourceSnapshot.objects.count(),
                },
                "imports": {
                    "total": ImportBatch.objects.count(),
                    "applied": ImportBatch.objects.filter(
                        status=ImportBatch.Status.APPLIED
                    ).count(),
                    "failed": ImportBatch.objects.filter(status=ImportBatch.Status.FAILED).count(),
                    "connectors": list(
                        ConnectorDefinition.objects.filter(active=True).values(
                            "id", "code", "method", "parser_version"
                        )
                    ),
                },
            }
        )


class CatalogQueueView(APIView):  # type: ignore[misc]
    @extend_schema(responses=QueueSerializer)
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(
            {
                "counts": queue_counts(),
                "candidates": list(EntityCandidate.objects.order_by("-created_at").values()[:50]),
                "revisions": RevisionSerializer(
                    CatalogRevision.objects.filter(state=CatalogRevision.State.IN_REVIEW)[:50],
                    many=True,
                ).data,
                "quality_issues": list(
                    QualityIssue.objects.filter(status="open").order_by("severity").values()[:50]
                ),
            }
        )


class SourceListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SourceSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(SourceSerializer(Source.objects.all(), many=True).data)

    @extend_schema(request=SourceSerializer, responses=SourceSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "review")
        serializer = SourceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        source = serializer.save(owner=request.user)
        audit(
            actor=request.user,
            action="catalog.source.created",
            resource_type="source",
            resource_id=str(source.id),
            request=request,
        )
        return Response(SourceSerializer(source).data, status=201)


class SourceSuspendView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReasonSerializer, responses=SourceSuspensionResultSerializer)
    def post(self, request: Request, source_id: str) -> Response:
        require_access(request, "review")
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        source = Source.objects.filter(pk=source_id).first()
        if source is None:
            raise NotFound("Source not found")
        affected = suspend_source_publications(
            source=source,
            actor=request.user,
            reason=serializer.validated_data["reason"],
        )
        return Response(
            {
                "source_id": source.id,
                "status": Source.Status.PAUSED,
                "affected_revisions": affected,
            }
        )


class TaxonomyListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=CategorySerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(CategorySerializer(Category.objects.all(), many=True).data)

    @extend_schema(request=CategorySerializer, responses=CategorySerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "review")
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save(path="pending")
        try:
            rebuild_category_closure()
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(CategorySerializer(category).data, status=201)


class AttributeListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=AttributeDefinitionSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        queryset = AttributeDefinition.objects.select_related("category")
        if category := request.query_params.get("category"):
            queryset = queryset.filter(category__code=category)
        return Response(AttributeDefinitionSerializer(queryset, many=True).data)

    @extend_schema(request=AttributeDefinitionSerializer, responses=AttributeDefinitionSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "review")
        serializer = AttributeDefinitionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(AttributeDefinitionSerializer(serializer.save()).data, status=201)


class MasterEntityCreateView(APIView):  # type: ignore[misc]
    @extend_schema(request=BrandMasterSerializer, responses=BrandMasterSerializer)
    def post(self, request: Request, entity_type: str) -> Response:
        require_access(request, "propose")
        if entity_type == "brand":
            serializer = BrandMasterSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            entity = serializer.save(owner=request.user)
        elif entity_type == "product":
            serializer = ProductMasterSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            entity = serializer.save(owner=request.user)
        elif entity_type == "sku":
            serializer = SKUMasterSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            entity = serializer.save()
        else:
            raise NotFound("Unknown catalog entity type")
        audit(
            actor=request.user,
            action="catalog.master.created",
            resource_type=entity_type,
            resource_id=str(entity.id),
            request=request,
        )
        return Response(serializer.data, status=201)


class RevisionListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=RevisionSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        queryset = CatalogRevision.objects.select_related(
            "created_by", "reviewed_by", "published_by"
        )
        if state_value := request.query_params.get("state"):
            queryset = queryset.filter(state=state_value)
        return Response(RevisionSerializer(queryset[:100], many=True).data)

    @extend_schema(request=RevisionCreateSerializer, responses=RevisionSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "propose")
        serializer = RevisionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity_type = serializer.validated_data["entity_type"]
        entity_id = serializer.validated_data["entity_id"]
        entity: CatalogEntity | None
        if entity_type == CatalogRevision.EntityType.BRAND:
            entity = Brand.objects.filter(pk=entity_id).first()
        elif entity_type == CatalogRevision.EntityType.PRODUCT:
            entity = Product.objects.filter(pk=entity_id).first()
        else:
            entity = SKU.objects.filter(pk=entity_id).first()
        if not entity:
            raise NotFound("Catalog entity not found")
        revision = create_revision(
            entity=entity,
            entity_type=entity_type,
            data=serializer.validated_data["data"],
            actor=request.user,
            change_summary=serializer.validated_data["change_summary"],
        )
        for evidence in serializer.validated_data["evidence"]:
            snapshot_id = evidence.pop("snapshot", None)
            RevisionEvidence.objects.create(
                revision=revision,
                snapshot_id=snapshot_id,
                **evidence,
            )
        return Response(RevisionSerializer(revision).data, status=201)


class RevisionDetailView(APIView):  # type: ignore[misc]
    @extend_schema(responses=RevisionSerializer)
    def get(self, request: Request, revision_id: str) -> Response:
        require_access(request, "read")
        revision = CatalogRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Revision not found")
        return Response(RevisionSerializer(revision).data)


class RevisionSubmitView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=RevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "propose")
        revision = CatalogRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Revision not found")
        try:
            result = submit_revision(revision=revision, actor=request.user)
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(RevisionSerializer(result).data)


class RevisionReviewView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewActionSerializer, responses=RevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "review")
        serializer = ReviewActionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        revision = CatalogRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Revision not found")
        try:
            result = review_revision(
                revision=revision,
                reviewer=request.user,
                approve=serializer.validated_data["approve"],
                note=serializer.validated_data["note"],
            )
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(RevisionSerializer(result).data)


class RevisionPublishView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=RevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "publish")
        revision = CatalogRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Revision not found")
        try:
            result = publish_revision(revision=revision, publisher=request.user)
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(RevisionSerializer(result).data)


class RevisionRollbackView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReasonSerializer, responses=RevisionSerializer)
    def post(self, request: Request, entity_type: str, entity_id: str) -> Response:
        require_access(request, "publish")
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            result = rollback_publication(
                entity_type=entity_type,
                entity_id=entity_id,
                actor=request.user,
                reason=serializer.validated_data["reason"],
            )
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(RevisionSerializer(result).data)


class ImportListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=ImportBatchSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(ImportBatchSerializer(ImportBatch.objects.all()[:50], many=True).data)

    @extend_schema(request=ImportStageSerializer, responses=ImportBatchSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "propose")
        serializer = ImportStageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        batch = stage_import(
            connector=serializer.validated_data["connector"],
            rows=serializer.validated_data["rows"],
            actor=request.user,
            filename=serializer.validated_data["filename"],
        )
        return Response(ImportBatchSerializer(batch).data, status=201)


class ImportApplyView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=ImportBatchSerializer)
    def post(self, request: Request, batch_id: str) -> Response:
        require_access(request, "review")
        batch = ImportBatch.objects.filter(pk=batch_id).first()
        if not batch:
            raise NotFound("Import batch not found")
        try:
            result = apply_import(batch=batch, actor=request.user)
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response(ImportBatchSerializer(result).data)


class MediaListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=MediaAssetSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(MediaAssetSerializer(MediaAsset.objects.all()[:100], many=True).data)

    @extend_schema(request=MediaAssetSerializer, responses=MediaAssetSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "propose")
        serializer = MediaAssetSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        asset = serializer.save()
        return Response(MediaAssetSerializer(asset).data, status=201)


class MediaApproveView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=MediaAssetSerializer)
    def post(self, request: Request, asset_id: str) -> Response:
        require_access(request, "review")
        asset = MediaAsset.objects.filter(pk=asset_id).first()
        if not asset:
            raise NotFound("Media asset not found")
        if not asset.license_code or not asset.alt_fa:
            raise ValidationError("License and Persian alt text are required")
        asset.status = MediaAsset.Status.APPROVED
        asset.rights_verified_by = request.user
        asset.rights_verified_at = timezone.now()
        asset.save(
            update_fields=("status", "rights_verified_by", "rights_verified_at", "updated_at")
        )
        return Response(MediaAssetSerializer(asset).data)


class RecallListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=RecallSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "read")
        return Response(RecallSerializer(RecallNotice.objects.all()[:100], many=True).data)

    @extend_schema(request=RecallSerializer, responses=RecallSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "review")
        serializer = RecallSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        recall = serializer.save()
        return Response(RecallSerializer(recall).data, status=201)


class RecallActivateView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=RecallSerializer)
    def post(self, request: Request, recall_id: str) -> Response:
        require_access(request, "publish")
        recall = RecallNotice.objects.filter(pk=recall_id).first()
        if not recall:
            raise NotFound("Recall not found")
        result = activate_recall(recall=recall, actor=request.user)
        return Response(RecallSerializer(result).data)


class DuplicateMergeView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReasonSerializer, responses=MergeResultSerializer)
    def post(self, request: Request, duplicate_id: str) -> Response:
        require_access(request, "review")
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        duplicate = DuplicateCandidate.objects.filter(pk=duplicate_id).first()
        if not duplicate:
            raise NotFound("Duplicate candidate not found")
        try:
            merge = merge_duplicate(
                duplicate=duplicate, actor=request.user, reason=serializer.validated_data["reason"]
            )
        except CatalogWorkflowError as error:
            raise workflow_response(error) from error
        return Response({"merge_id": str(merge.id), "status": "merged"})


class ChangeProposalView(APIView):  # type: ignore[misc]
    @extend_schema(request=ProposalSerializer, responses=ProposalResultSerializer)
    def post(self, request: Request) -> Response:
        decision = evaluate_access(user=request.user, resource="catalog", action="propose")
        if not request.user.is_superuser and not decision.allowed:
            raise PermissionDenied("Catalog proposal permission is required")
        serializer = ProposalSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        proposal = CatalogChangeProposal.objects.create(
            requester=request.user, **serializer.validated_data
        )
        audit(
            actor=request.user,
            action="catalog.change_proposed",
            resource_type=proposal.entity_type,
            resource_id=str(proposal.entity_id or "new"),
            request=request,
        )
        return Response({"id": str(proposal.id), "status": proposal.status}, status=202)
