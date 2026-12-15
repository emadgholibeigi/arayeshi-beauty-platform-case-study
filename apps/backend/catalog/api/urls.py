from django.urls import path

from .views import (
    AttributeListCreateView,
    CatalogDashboardView,
    CatalogQueueView,
    ChangeProposalView,
    DuplicateMergeView,
    ImportApplyView,
    ImportListCreateView,
    MasterEntityCreateView,
    MediaApproveView,
    MediaListCreateView,
    PublicBrandDetailView,
    PublicBrandListView,
    PublicCategoryDetailView,
    PublicCategoryListView,
    PublicProductDetailView,
    PublicProductListView,
    PublicSKUDetailView,
    RecallActivateView,
    RecallListCreateView,
    RevisionDetailView,
    RevisionListCreateView,
    RevisionPublishView,
    RevisionReviewView,
    RevisionRollbackView,
    RevisionSubmitView,
    SourceListCreateView,
    SourceSuspendView,
    TaxonomyListCreateView,
)

urlpatterns = [
    path("catalog/categories/", PublicCategoryListView.as_view(), name="catalog-categories"),
    path(
        "catalog/categories/<slug:slug>/",
        PublicCategoryDetailView.as_view(),
        name="catalog-category-detail",
    ),
    path("catalog/brands/", PublicBrandListView.as_view(), name="catalog-brands"),
    path(
        "catalog/brands/<slug:slug>/", PublicBrandDetailView.as_view(), name="catalog-brand-detail"
    ),
    path("catalog/products/", PublicProductListView.as_view(), name="catalog-products"),
    path(
        "catalog/products/<slug:slug>/",
        PublicProductDetailView.as_view(),
        name="catalog-product-detail",
    ),
    path("catalog/skus/<uuid:sku_id>/", PublicSKUDetailView.as_view(), name="catalog-sku-detail"),
    path("catalog/proposals/", ChangeProposalView.as_view(), name="catalog-proposal"),
    path("console/catalog/dashboard/", CatalogDashboardView.as_view(), name="catalog-dashboard"),
    path("console/catalog/queue/", CatalogQueueView.as_view(), name="catalog-queue"),
    path("console/catalog/sources/", SourceListCreateView.as_view(), name="catalog-sources"),
    path(
        "console/catalog/sources/<uuid:source_id>/suspend/",
        SourceSuspendView.as_view(),
        name="catalog-source-suspend",
    ),
    path("console/catalog/taxonomy/", TaxonomyListCreateView.as_view(), name="catalog-taxonomy"),
    path(
        "console/catalog/attributes/", AttributeListCreateView.as_view(), name="catalog-attributes"
    ),
    path(
        "console/catalog/master/<str:entity_type>/",
        MasterEntityCreateView.as_view(),
        name="catalog-master-create",
    ),
    path("console/catalog/revisions/", RevisionListCreateView.as_view(), name="catalog-revisions"),
    path(
        "console/catalog/revisions/<uuid:revision_id>/",
        RevisionDetailView.as_view(),
        name="catalog-revision-detail",
    ),
    path(
        "console/catalog/revisions/<uuid:revision_id>/submit/",
        RevisionSubmitView.as_view(),
        name="catalog-revision-submit",
    ),
    path(
        "console/catalog/revisions/<uuid:revision_id>/review/",
        RevisionReviewView.as_view(),
        name="catalog-revision-review",
    ),
    path(
        "console/catalog/revisions/<uuid:revision_id>/publish/",
        RevisionPublishView.as_view(),
        name="catalog-revision-publish",
    ),
    path(
        "console/catalog/<str:entity_type>/<uuid:entity_id>/rollback/",
        RevisionRollbackView.as_view(),
        name="catalog-revision-rollback",
    ),
    path("console/catalog/imports/", ImportListCreateView.as_view(), name="catalog-imports"),
    path(
        "console/catalog/imports/<uuid:batch_id>/apply/",
        ImportApplyView.as_view(),
        name="catalog-import-apply",
    ),
    path("console/catalog/media/", MediaListCreateView.as_view(), name="catalog-media"),
    path(
        "console/catalog/media/<uuid:asset_id>/approve/",
        MediaApproveView.as_view(),
        name="catalog-media-approve",
    ),
    path("console/catalog/recalls/", RecallListCreateView.as_view(), name="catalog-recalls"),
    path(
        "console/catalog/recalls/<uuid:recall_id>/activate/",
        RecallActivateView.as_view(),
        name="catalog-recall-activate",
    ),
    path(
        "console/catalog/duplicates/<uuid:duplicate_id>/merge/",
        DuplicateMergeView.as_view(),
        name="catalog-duplicate-merge",
    ),
]
