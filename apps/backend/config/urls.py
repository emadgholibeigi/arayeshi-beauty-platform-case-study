from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/v1/", include(("core.api.urls", "core"), namespace="v1")),
    path("api/v1/", include("iam.api.urls")),
    path("api/v1/", include("uploads.api.urls")),
    path("api/v1/", include("catalog.api.urls")),
    path("api/v1/", include("discovery.api.urls")),
    path("api/v1/", include("marketplace.api.urls")),
    path("api/v1/", include("commerce.api.urls")),
    path("api/v1/", include("operations.api.urls")),
    path("api/v1/", include("engagement.api.urls")),
]
