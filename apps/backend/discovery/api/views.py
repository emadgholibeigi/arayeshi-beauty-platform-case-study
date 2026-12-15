from __future__ import annotations

from typing import Any

from django.db.models import Count, F
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import SKU, Product
from core.services import audit
from discovery.models import (
    ComparisonSet,
    ContentEntry,
    ContentRevision,
    FollowSubscription,
    GoldenQuery,
    QuerySuggestion,
    RecentView,
    SavedSearch,
    SearchEvent,
    SearchGap,
    SearchIndexRun,
    SynonymRule,
    Wishlist,
    WishlistItem,
)
from discovery.normalization import normalize_query, safe_filters
from discovery.search import (
    autocomplete,
    barcode_lookup,
    identify_candidate,
    reindex_catalog,
    search_products,
    visual_identify_candidate,
)
from discovery.services import (
    DiscoveryWorkflowError,
    comparison_payload,
    create_content_revision,
    publish_content,
    record_search_event,
    review_content,
    save_comparison,
    submit_content,
)
from iam.models import User
from iam.policies import evaluate_access

from .serializers import (
    AutocompleteItemSerializer,
    CompareInputSerializer,
    CompareResultSerializer,
    ComparisonSetSerializer,
    ContentEntrySerializer,
    ContentRevisionInputSerializer,
    ContentRevisionSerializer,
    FollowSerializer,
    GoldenQuerySerializer,
    IdentifyInputSerializer,
    IdentifyResultSerializer,
    PublicContentSerializer,
    QuerySuggestionSerializer,
    RecentViewInputSerializer,
    RelevanceResultSerializer,
    ReviewInputSerializer,
    SavedComparisonInputSerializer,
    SavedSearchSerializer,
    SearchEventInputSerializer,
    SearchGapSerializer,
    SearchGapTriageSerializer,
    SearchIndexRunSerializer,
    SearchResultSerializer,
    SynonymRuleSerializer,
    VisualIdentifyInputSerializer,
    WishlistItemInputSerializer,
    WishlistSerializer,
)


def require_access(request: Request, resource: str, action: str) -> None:
    if not getattr(request.auth, "mfa_verified_at", None):
        raise PermissionDenied("A recently MFA-verified session is required")
    if request.user.is_superuser:
        return
    if not evaluate_access(user=request.user, resource=resource, action=action).allowed:
        raise PermissionDenied("This operation is outside the assigned role and scope")


def parse_positive(value: str, name: str, maximum: int) -> int:
    try:
        parsed = int(value)
    except ValueError as error:
        raise ValidationError(f"{name} must be an integer") from error
    return min(max(parsed, 0), maximum)


def public_content(entry: ContentEntry) -> dict[str, Any]:
    revision = entry.published_revision
    if revision is None:
        raise NotFound("Content not found")
    return {
        "id": entry.id,
        "slug": entry.slug,
        "kind": entry.kind,
        "locale": entry.locale,
        "title": revision.title,
        "excerpt": revision.excerpt,
        "body": revision.body,
        "seo_title": revision.seo_title,
        "seo_description": revision.seo_description,
        "canonical_path": revision.canonical_path,
        "schema_type": revision.schema_type,
        "source_label": revision.source_label,
        "source_url": revision.source_url,
        "related_entities": revision.related_entities,
        "revision": revision.revision_number,
        "published_at": revision.published_at,
        "next_review_at": entry.next_review_at,
    }


class SearchView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=SearchResultSerializer)
    def get(self, request: Request) -> Response:
        query = request.query_params.get("q", "")[:300]
        limit = parse_positive(request.query_params.get("limit", "24"), "limit", 100) or 24
        offset = parse_positive(request.query_params.get("offset", "0"), "offset", 10000)
        sort = request.query_params.get("sort", "relevance")
        allowed_sorts = {
            "relevance",
            "newest",
            "price_asc",
            "price_desc",
            "rating",
            "popularity",
            "fastest_shipping",
        }
        if sort not in allowed_sorts:
            raise ValidationError("Unsupported sort")
        attributes = {
            key.removeprefix("attr."): value
            for key, value in request.query_params.items()
            if key.startswith("attr.")
        }
        filters: dict[str, Any] = {
            key: request.query_params.get(key)
            for key in ("brand", "category", "lifecycle", "country")
            if request.query_params.get(key)
        }
        filters["ingredient_include"] = request.query_params.getlist("ingredient_include")
        filters["ingredient_exclude"] = request.query_params.getlist("ingredient_exclude")
        if attributes:
            filters["attributes"] = attributes
        if request.query_params.get("in_stock") in ("true", "false"):
            filters["in_stock"] = request.query_params["in_stock"] == "true"
        for key in ("min_price", "max_price"):
            if request.query_params.get(key):
                try:
                    filters[key] = float(request.query_params[key])
                except ValueError as error:
                    raise ValidationError(f"{key} must be numeric") from error
        result = search_products(
            query=query,
            locale=request.query_params.get("locale", "fa-IR")[:15],
            filters=filters,
            sort=sort,
            limit=limit,
            offset=offset,
        )
        return Response(
            {
                **result.__dict__,
                "limit": limit,
                "offset": offset,
            }
        )


class AutocompleteView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=AutocompleteItemSerializer(many=True))
    def get(self, request: Request) -> Response:
        query = request.query_params.get("q", "")[:300]
        limit = parse_positive(request.query_params.get("limit", "10"), "limit", 20) or 10
        return Response(autocomplete(query, request.query_params.get("locale", "fa-IR"), limit))


class BarcodeView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=IdentifyResultSerializer)
    def get(self, request: Request, code: str) -> Response:
        return Response(
            {"method": "barcode", "persisted_input": False, "matches": barcode_lookup(code)}
        )


class IdentifyView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=IdentifyInputSerializer, responses=IdentifyResultSerializer)
    def post(self, request: Request) -> Response:
        serializer = IdentifyInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(identify_candidate(**serializer.validated_data))


class VisualIdentifyView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    parser_classes = (MultiPartParser, FormParser)

    @extend_schema(request=VisualIdentifyInputSerializer, responses=IdentifyResultSerializer)
    def post(self, request: Request) -> Response:
        serializer = VisualIdentifyInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            return Response(visual_identify_candidate(serializer.validated_data["image"]))
        except ValueError as error:
            raise ValidationError(str(error)) from error


class CompareView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=CompareInputSerializer, responses=CompareResultSerializer)
    def post(self, request: Request) -> Response:
        serializer = CompareInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            return Response(comparison_payload(serializer.validated_data["products"]))
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error


class SearchEventView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=SearchEventInputSerializer, responses={201: None, 204: None})
    def post(self, request: Request) -> Response:
        serializer = SearchEventInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            event = record_search_event(
                consent=serializer.validated_data.pop("analytics_consent"),
                user=request.user,
                **serializer.validated_data,
            )
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error
        if event is None:
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(
            {"id": str(event.id), "retention_expires_at": event.retention_expires_at}, status=201
        )


class PublicContentListView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=PublicContentSerializer(many=True))
    def get(self, request: Request) -> Response:
        queryset = ContentEntry.objects.select_related("published_revision").filter(
            status="published", published_revision__state=ContentRevision.State.PUBLISHED
        )
        if kind := request.query_params.get("kind"):
            queryset = queryset.filter(kind=kind)
        if locale := request.query_params.get("locale"):
            queryset = queryset.filter(locale=locale)
        return Response([public_content(item) for item in queryset[:100]])


class PublicContentDetailView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=PublicContentSerializer)
    def get(self, request: Request, slug: str) -> Response:
        entry = (
            ContentEntry.objects.select_related("published_revision")
            .filter(
                slug=slug,
                locale=request.query_params.get("locale", "fa-IR"),
                status="published",
                published_revision__state=ContentRevision.State.PUBLISHED,
            )
            .first()
        )
        if not entry:
            raise NotFound("Content not found")
        return Response(public_content(entry))


class SavedSearchListView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=SavedSearchSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(SavedSearchSerializer(request.user.saved_searches.all(), many=True).data)

    @extend_schema(request=SavedSearchSerializer, responses=SavedSearchSerializer)
    def post(self, request: Request) -> Response:
        serializer = SavedSearchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save(
            user=request.user,
            normalized_query=normalize_query(serializer.validated_data.get("query", "")),
            filters=safe_filters(serializer.validated_data.get("filters", {})),
        )
        return Response(SavedSearchSerializer(item).data, status=201)


class SavedSearchDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    def _item(self, request: Request, item_id: str) -> SavedSearch:
        item = SavedSearch.objects.filter(pk=item_id, user=request.user).first()
        if not item:
            raise NotFound("Saved search not found")
        return item

    @extend_schema(request=SavedSearchSerializer, responses=SavedSearchSerializer)
    def patch(self, request: Request, item_id: str) -> Response:
        item = self._item(request, item_id)
        serializer = SavedSearchSerializer(item, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = serializer.save()
        updated.normalized_query = normalize_query(updated.query)
        updated.filters = safe_filters(updated.filters)
        updated.save(update_fields=("normalized_query", "filters", "updated_at"))
        return Response(SavedSearchSerializer(updated).data)

    @extend_schema(responses={204: None})
    def delete(self, request: Request, item_id: str) -> Response:
        self._item(request, item_id).delete()
        return Response(status=204)


class WishlistListView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=WishlistSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(WishlistSerializer(request.user.wishlists.all(), many=True).data)

    @extend_schema(request=WishlistSerializer, responses=WishlistSerializer)
    def post(self, request: Request) -> Response:
        serializer = WishlistSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save(user=request.user)
        return Response(WishlistSerializer(item).data, status=201)


class WishlistDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    def _item(self, request: Request, wishlist_id: str) -> Wishlist:
        item = Wishlist.objects.filter(pk=wishlist_id, user=request.user).first()
        if not item:
            raise NotFound("Wishlist not found")
        return item

    @extend_schema(responses=WishlistSerializer)
    def get(self, request: Request, wishlist_id: str) -> Response:
        return Response(WishlistSerializer(self._item(request, wishlist_id)).data)

    @extend_schema(request=WishlistSerializer, responses=WishlistSerializer)
    def patch(self, request: Request, wishlist_id: str) -> Response:
        item = self._item(request, wishlist_id)
        serializer = WishlistSerializer(item, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        return Response(WishlistSerializer(serializer.save()).data)

    @extend_schema(responses={204: None})
    def delete(self, request: Request, wishlist_id: str) -> Response:
        self._item(request, wishlist_id).delete()
        return Response(status=204)


class WishlistItemCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=WishlistItemInputSerializer, responses=WishlistSerializer)
    def post(self, request: Request, wishlist_id: str) -> Response:
        wishlist = Wishlist.objects.filter(pk=wishlist_id, user=request.user).first()
        if not wishlist:
            raise NotFound("Wishlist not found")
        serializer = WishlistItemInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = Product.objects.filter(
            pk=serializer.validated_data["product"], published_revision__isnull=False
        ).first()
        if not product:
            raise NotFound("Published product not found")
        sku_id = serializer.validated_data.get("sku")
        sku = SKU.objects.filter(pk=sku_id, product=product).first() if sku_id else None
        if sku_id and not sku:
            raise ValidationError("SKU does not belong to this product")
        WishlistItem.objects.update_or_create(
            wishlist=wishlist,
            product=product,
            sku=sku,
            defaults={"note": serializer.validated_data.get("note", "")},
        )
        return Response(WishlistSerializer(wishlist).data, status=201)


class WishlistItemDeleteView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses={204: None})
    def delete(self, request: Request, wishlist_id: str, item_id: str) -> Response:
        deleted, _ = WishlistItem.objects.filter(
            pk=item_id, wishlist_id=wishlist_id, wishlist__user=request.user
        ).delete()
        if not deleted:
            raise NotFound("Wishlist item not found")
        return Response(status=204)


class SharedWishlistView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=WishlistSerializer)
    def get(self, request: Request, token: str) -> Response:
        item = Wishlist.objects.filter(
            share_token=token,
            visibility__in=(Wishlist.Visibility.PUBLIC, Wishlist.Visibility.UNLISTED),
        ).first()
        if not item:
            raise NotFound("Shared wishlist not found")
        return Response(WishlistSerializer(item).data)


class FollowListCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=FollowSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(FollowSerializer(request.user.follows.all(), many=True).data)

    @extend_schema(request=FollowSerializer, responses=FollowSerializer)
    def post(self, request: Request) -> Response:
        serializer = FollowSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save(user=request.user)
        return Response(FollowSerializer(item).data, status=201)


class FollowDeleteView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses={204: None})
    def delete(self, request: Request, item_id: str) -> Response:
        deleted, _ = FollowSubscription.objects.filter(pk=item_id, user=request.user).delete()
        if not deleted:
            raise NotFound("Follow not found")
        return Response(status=204)


class RecentViewList(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses={200: None})
    def get(self, request: Request) -> Response:
        items = RecentView.objects.filter(user=request.user).select_related("product")[:50]
        return Response(
            [
                {
                    "product_id": str(item.product_id),
                    "slug": item.product.slug,
                    "name": item.product.canonical_name,
                    "view_count": item.view_count,
                    "last_viewed_at": item.last_viewed_at,
                }
                for item in items
            ]
        )

    @extend_schema(request=RecentViewInputSerializer, responses={201: None})
    def post(self, request: Request) -> Response:
        serializer = RecentViewInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = Product.objects.filter(
            pk=serializer.validated_data["product"], published_revision__isnull=False
        ).first()
        if not product:
            raise NotFound("Published product not found")
        item, created = RecentView.objects.get_or_create(user=request.user, product=product)
        if not created:
            RecentView.objects.filter(pk=item.pk).update(view_count=F("view_count") + 1)
            item.refresh_from_db()
        return Response({"product_id": str(product.id), "view_count": item.view_count}, status=201)

    @extend_schema(responses={204: None})
    def delete(self, request: Request) -> Response:
        RecentView.objects.filter(user=request.user).delete()
        return Response(status=204)


class SavedComparisonListView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=ComparisonSetSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(ComparisonSetSerializer(request.user.comparison_sets.all(), many=True).data)

    @extend_schema(request=SavedComparisonInputSerializer, responses=ComparisonSetSerializer)
    def post(self, request: Request) -> Response:
        serializer = SavedComparisonInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            item = save_comparison(user=request.user, **serializer.validated_data)
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error
        return Response(ComparisonSetSerializer(item).data, status=201)


class SharedComparisonView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=CompareResultSerializer)
    def get(self, request: Request, token: str) -> Response:
        item = ComparisonSet.objects.filter(share_token=token, public=True).first()
        if not item:
            raise NotFound("Shared comparison not found")
        return Response(
            comparison_payload([row.product.slug for row in item.items.select_related("product")])
        )


class DiscoveryDashboardView(APIView):  # type: ignore[misc]
    @extend_schema(responses={200: None})
    def get(self, request: Request) -> Response:
        require_access(request, "analytics", "read")
        events = SearchEvent.objects.values("event_type").annotate(count=Count("id"))
        return Response(
            {
                "synonyms": SynonymRule.objects.count(),
                "active_synonyms": SynonymRule.objects.filter(status="active").count(),
                "open_gaps": SearchGap.objects.filter(status="open").count(),
                "overdue_gaps": SearchGap.objects.filter(
                    status__in=("open", "triaged"), due_at__lt=timezone.now()
                ).count(),
                "saved_searches": SavedSearch.objects.count(),
                "wishlists": Wishlist.objects.count(),
                "published_content": ContentEntry.objects.filter(status="published").count(),
                "latest_index": SearchIndexRunSerializer(SearchIndexRun.objects.first()).data
                if SearchIndexRun.objects.exists()
                else None,
                "events": {item["event_type"]: item["count"] for item in events},
            }
        )


class SynonymListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SynonymRuleSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "catalog", "review")
        return Response(SynonymRuleSerializer(SynonymRule.objects.all()[:500], many=True).data)

    @extend_schema(request=SynonymRuleSerializer, responses=SynonymRuleSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "catalog", "propose")
        serializer = SynonymRuleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        canonical = serializer.validated_data["canonical"]
        terms = serializer.validated_data["terms"]
        if not isinstance(terms, list) or not terms:
            raise ValidationError("terms must be a non-empty list")
        item = serializer.save(
            owner=request.user,
            status=SynonymRule.Status.DRAFT,
            normalized_canonical=normalize_query(canonical),
            normalized_terms=[normalize_query(str(term)) for term in terms],
        )
        return Response(SynonymRuleSerializer(item).data, status=201)


class SynonymActivateView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=SynonymRuleSerializer)
    def post(self, request: Request, rule_id: str) -> Response:
        require_access(request, "catalog", "review")
        item = SynonymRule.objects.filter(pk=rule_id).first()
        if not item:
            raise NotFound("Synonym rule not found")
        if item.owner_id == request.user.id:
            raise ValidationError("Rule owner cannot activate their own synonym")
        item.status = SynonymRule.Status.ACTIVE
        item.reviewed_by = request.user
        item.reviewed_at = timezone.now()
        item.save(update_fields=("status", "reviewed_by", "reviewed_at", "updated_at"))
        return Response(SynonymRuleSerializer(item).data)


class SearchGapListView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SearchGapSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "analytics", "read")
        queryset = SearchGap.objects.all()
        if gap_status := request.query_params.get("status"):
            queryset = queryset.filter(status=gap_status)
        return Response(SearchGapSerializer(queryset[:500], many=True).data)


class SearchGapTriageView(APIView):  # type: ignore[misc]
    @extend_schema(request=SearchGapTriageSerializer, responses=SearchGapSerializer)
    def post(self, request: Request, gap_id: str) -> Response:
        require_access(request, "catalog", "review")
        item = SearchGap.objects.filter(pk=gap_id).first()
        if not item:
            raise NotFound("Search gap not found")
        serializer = SearchGapTriageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        owner_id = serializer.validated_data.pop("owner", None)
        owner = User.objects.filter(pk=owner_id).first() if owner_id else request.user
        for key, value in serializer.validated_data.items():
            setattr(item, key, value)
        item.owner = owner
        item.save()
        audit(
            actor=request.user,
            action="discovery.gap.triaged",
            resource_type="search_gap",
            resource_id=str(item.id),
            request=request,
            reason=item.resolution,
        )
        return Response(SearchGapSerializer(item).data)


class ContentEntryListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=ContentEntrySerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        return Response(ContentEntrySerializer(ContentEntry.objects.all()[:200], many=True).data)

    @extend_schema(request=ContentEntrySerializer, responses=ContentEntrySerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        serializer = ContentEntrySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save(owner=request.user)
        return Response(ContentEntrySerializer(item).data, status=201)


class ContentRevisionListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=ContentRevisionSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        return Response(
            ContentRevisionSerializer(ContentRevision.objects.all()[:200], many=True).data
        )

    @extend_schema(request=ContentRevisionInputSerializer, responses=ContentRevisionSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        serializer = ContentRevisionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        entry_id = data.pop("entry")
        change_summary = data.pop("change_summary")
        entry = ContentEntry.objects.filter(pk=entry_id).first()
        if not entry:
            raise NotFound("Content entry not found")
        try:
            revision = create_content_revision(
                entry=entry, actor=request.user, data=data, change_summary=change_summary
            )
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error
        return Response(ContentRevisionSerializer(revision).data, status=201)


class ContentSubmitView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=ContentRevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "cms", "manage")
        revision = ContentRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Content revision not found")
        try:
            return Response(ContentRevisionSerializer(submit_content(revision, request.user)).data)
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error


class ContentReviewView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewInputSerializer, responses=ContentRevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "cms", "manage")
        serializer = ReviewInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        revision = ContentRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Content revision not found")
        try:
            result = review_content(revision, request.user, **serializer.validated_data)
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error
        return Response(ContentRevisionSerializer(result).data)


class ContentPublishView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=ContentRevisionSerializer)
    def post(self, request: Request, revision_id: str) -> Response:
        require_access(request, "cms", "manage")
        revision = ContentRevision.objects.filter(pk=revision_id).first()
        if not revision:
            raise NotFound("Content revision not found")
        try:
            result = publish_content(revision, request.user)
        except DiscoveryWorkflowError as error:
            raise ValidationError(str(error)) from error
        audit(
            actor=request.user,
            action="content.published",
            resource_type="content_revision",
            resource_id=str(result.id),
            request=request,
        )
        return Response(ContentRevisionSerializer(result).data)


class QuerySuggestionListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=QuerySuggestionSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        return Response(
            QuerySuggestionSerializer(QuerySuggestion.objects.all()[:500], many=True).data
        )

    @extend_schema(request=QuerySuggestionSerializer, responses=QuerySuggestionSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "cms", "manage")
        serializer = QuerySuggestionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = serializer.save(normalized_text=normalize_query(serializer.validated_data["text"]))
        return Response(QuerySuggestionSerializer(item).data, status=201)


class SearchIndexListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SearchIndexRunSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "system", "manage")
        return Response(SearchIndexRunSerializer(SearchIndexRun.objects.all()[:50], many=True).data)

    @extend_schema(request=None, responses=SearchIndexRunSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "system", "manage")
        try:
            run = reindex_catalog(request.user)
        except Exception as error:
            raise ValidationError(f"Reindex failed: {type(error).__name__}") from error
        audit(
            actor=request.user,
            action="search.reindexed",
            resource_type="search_index",
            resource_id=str(run.id),
            request=request,
            metadata={"documents": run.document_count, "checksum": run.checksum_sha256},
        )
        return Response(SearchIndexRunSerializer(run).data, status=201)


class GoldenEvaluateView(APIView):  # type: ignore[misc]
    @extend_schema(request=None, responses=RelevanceResultSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "analytics", "read")
        cases = []
        passed = 0
        for golden in GoldenQuery.objects.filter(enabled=True):
            suggestions = autocomplete(golden.query, golden.locale, 20)
            identifiers = [
                f"{item['type']}:{item['url'].rstrip('/').split('/')[-1]}" for item in suggestions
            ]
            expected = [str(item) for item in golden.expected]
            matched_ranks = [
                identifiers.index(item) + 1 for item in expected if item in identifiers
            ]
            ok = bool(matched_ranks) and min(matched_ranks) <= golden.max_rank
            passed += int(ok)
            cases.append(
                {
                    "code": golden.code,
                    "query": golden.query,
                    "expected": expected,
                    "actual": identifiers[: golden.max_rank],
                    "passed": ok,
                }
            )
        total = len(cases)
        return Response(
            {
                "passed": passed,
                "failed": total - passed,
                "total": total,
                "score": round(passed / total, 4) if total else 0,
                "cases": cases,
            }
        )


class GoldenQueryListView(APIView):  # type: ignore[misc]
    @extend_schema(responses=GoldenQuerySerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "analytics", "read")
        return Response(GoldenQuerySerializer(GoldenQuery.objects.all(), many=True).data)
