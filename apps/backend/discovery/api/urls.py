from django.urls import path

from .views import (
    AutocompleteView,
    BarcodeView,
    CompareView,
    ContentEntryListCreateView,
    ContentPublishView,
    ContentReviewView,
    ContentRevisionListCreateView,
    ContentSubmitView,
    DiscoveryDashboardView,
    FollowDeleteView,
    FollowListCreateView,
    GoldenEvaluateView,
    GoldenQueryListView,
    IdentifyView,
    PublicContentDetailView,
    PublicContentListView,
    QuerySuggestionListCreateView,
    RecentViewList,
    SavedComparisonListView,
    SavedSearchDetailView,
    SavedSearchListView,
    SearchEventView,
    SearchGapListView,
    SearchGapTriageView,
    SearchIndexListCreateView,
    SearchView,
    SharedComparisonView,
    SharedWishlistView,
    SynonymActivateView,
    SynonymListCreateView,
    VisualIdentifyView,
    WishlistDetailView,
    WishlistItemCreateView,
    WishlistItemDeleteView,
    WishlistListView,
)

urlpatterns = [
    path("discovery/search/", SearchView.as_view(), name="discovery-search"),
    path("discovery/autocomplete/", AutocompleteView.as_view(), name="discovery-autocomplete"),
    path("discovery/barcode/<str:code>/", BarcodeView.as_view(), name="discovery-barcode"),
    path("discovery/identify/", IdentifyView.as_view(), name="discovery-identify"),
    path(
        "discovery/identify/image/",
        VisualIdentifyView.as_view(),
        name="discovery-identify-image",
    ),
    path("discovery/compare/", CompareView.as_view(), name="discovery-compare"),
    path("discovery/events/", SearchEventView.as_view(), name="discovery-event"),
    path("content/", PublicContentListView.as_view(), name="public-content"),
    path("content/<slug:slug>/", PublicContentDetailView.as_view(), name="public-content-detail"),
    path("me/saved-searches/", SavedSearchListView.as_view(), name="saved-searches"),
    path(
        "me/saved-searches/<uuid:item_id>/",
        SavedSearchDetailView.as_view(),
        name="saved-search-detail",
    ),
    path("me/wishlists/", WishlistListView.as_view(), name="wishlists"),
    path("me/wishlists/<uuid:wishlist_id>/", WishlistDetailView.as_view(), name="wishlist-detail"),
    path(
        "me/wishlists/<uuid:wishlist_id>/items/",
        WishlistItemCreateView.as_view(),
        name="wishlist-item-add",
    ),
    path(
        "me/wishlists/<uuid:wishlist_id>/items/<uuid:item_id>/",
        WishlistItemDeleteView.as_view(),
        name="wishlist-item-delete",
    ),
    path("wishlists/shared/<uuid:token>/", SharedWishlistView.as_view(), name="shared-wishlist"),
    path("me/follows/", FollowListCreateView.as_view(), name="follows"),
    path("me/follows/<uuid:item_id>/", FollowDeleteView.as_view(), name="follow-delete"),
    path("me/recent-views/", RecentViewList.as_view(), name="recent-views"),
    path("me/comparisons/", SavedComparisonListView.as_view(), name="saved-comparisons"),
    path(
        "comparisons/shared/<uuid:token>/", SharedComparisonView.as_view(), name="shared-comparison"
    ),
    path(
        "console/discovery/dashboard/", DiscoveryDashboardView.as_view(), name="discovery-dashboard"
    ),
    path("console/discovery/synonyms/", SynonymListCreateView.as_view(), name="discovery-synonyms"),
    path(
        "console/discovery/synonyms/<uuid:rule_id>/activate/",
        SynonymActivateView.as_view(),
        name="discovery-synonym-activate",
    ),
    path("console/discovery/gaps/", SearchGapListView.as_view(), name="discovery-gaps"),
    path(
        "console/discovery/gaps/<uuid:gap_id>/triage/",
        SearchGapTriageView.as_view(),
        name="discovery-gap-triage",
    ),
    path(
        "console/discovery/content/", ContentEntryListCreateView.as_view(), name="content-entries"
    ),
    path(
        "console/discovery/content/revisions/",
        ContentRevisionListCreateView.as_view(),
        name="content-revisions",
    ),
    path(
        "console/discovery/content/revisions/<uuid:revision_id>/submit/",
        ContentSubmitView.as_view(),
        name="content-submit",
    ),
    path(
        "console/discovery/content/revisions/<uuid:revision_id>/review/",
        ContentReviewView.as_view(),
        name="content-review",
    ),
    path(
        "console/discovery/content/revisions/<uuid:revision_id>/publish/",
        ContentPublishView.as_view(),
        name="content-publish",
    ),
    path(
        "console/discovery/suggestions/",
        QuerySuggestionListCreateView.as_view(),
        name="query-suggestions",
    ),
    path("console/discovery/indexes/", SearchIndexListCreateView.as_view(), name="search-indexes"),
    path("console/discovery/golden/", GoldenQueryListView.as_view(), name="golden-queries"),
    path(
        "console/discovery/golden/evaluate/", GoldenEvaluateView.as_view(), name="golden-evaluate"
    ),
]
