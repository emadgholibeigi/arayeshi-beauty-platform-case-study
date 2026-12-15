from django.urls import path

from .views import UploadDetailView, UploadListCreateView

urlpatterns = [
    path("uploads/", UploadListCreateView.as_view(), name="upload-list"),
    path("uploads/<uuid:upload_id>/", UploadDetailView.as_view(), name="upload-detail"),
]
