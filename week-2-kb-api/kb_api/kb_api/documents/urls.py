from django.urls import path
from . import views

urlpatterns = [
    path("unoptimized/", views.documents_unoptimized, name="documents-unoptimized"),
    path("optimized/", views.documents_optimized, name="documents-optimized"),
]