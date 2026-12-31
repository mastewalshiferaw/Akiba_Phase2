from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import DocumentFilter
from .models import Category, Document, Tag
from .pagination import StandardResultsSetPagination
from .serializers import CategorySerializer, DocumentSerializer, TagSerializer


def documents_unoptimized(request):
    """Part A: Triggers the N+1 query problem on author, category, and tags."""
    documents = Document.objects.all()[:100]
    return render(
        request,
        "documents/document_list.html",
        {"documents": documents, "mode": "Unoptimized"},
    )


def documents_optimized(request):
    """Part B: Solves N+1 using select_related (FK) and prefetch_related (M2M)."""
    documents = (
        Document.objects.select_related("author", "category")
        .prefetch_related("tags")[:100]
    )
    return render(
        request,
        "documents/document_list.html",
        {"documents": documents, "mode": "Optimized"},
    )


@extend_schema_view(
    list=extend_schema(description="Retrieve a paginated list of categories."),
    retrieve=extend_schema(description="Retrieve a single category by ID."),
    create=extend_schema(description="Create a new category."),
    update=extend_schema(description="Update an existing category."),
    partial_update=extend_schema(description="Partially update an existing category."),
    destroy=extend_schema(description="Delete a category."),
)
class CategoryViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for knowledge base categories."""

    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    pagination_class = StandardResultsSetPagination


@extend_schema_view(
    list=extend_schema(description="Retrieve a paginated list of tags."),
    retrieve=extend_schema(description="Retrieve a single tag by ID."),
    create=extend_schema(description="Create a new tag."),
    update=extend_schema(description="Update an existing tag."),
    partial_update=extend_schema(description="Partially update an existing tag."),
    destroy=extend_schema(description="Delete a tag."),
)
class TagViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for knowledge base tags."""

    queryset = Tag.objects.all().order_by("name")
    serializer_class = TagSerializer
    pagination_class = StandardResultsSetPagination


@extend_schema_view(
    list=extend_schema(
        description=(
            "Retrieve a paginated list of documents. Supports filtering "
            "(category, is_published, min_views, tag), search (title, body, tags__name), "
            "and ordering (title, created_at, views)."
        )
    ),
    retrieve=extend_schema(description="Retrieve a single document by ID."),
    create=extend_schema(description="Create a new knowledge base document."),
    update=extend_schema(description="Fully update an existing document."),
    partial_update=extend_schema(description="Partially update an existing document."),
    destroy=extend_schema(description="Delete a document."),
)
class DocumentViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for knowledge base documents."""

    queryset = (
        Document.objects.select_related("author", "category")
        .prefetch_related("tags")
        .all()
    )
    serializer_class = DocumentSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = DocumentFilter
    search_fields = ["title", "body", "tags__name"]
    ordering_fields = ["title", "created_at", "views"]
    ordering = ["-created_at"]

    @extend_schema(description="Retrieve only published documents.")
    @action(detail=False, methods=["get"], url_path="published")
    def published(self, request):
        queryset = self.filter_queryset(self.get_queryset().filter(is_published=True))
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @extend_schema(description="Retrieve documents ordered by highest view count.")
    @action(detail=False, methods=["get"], url_path="most-viewed")
    def most_viewed(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        if "ordering" not in request.query_params:
            queryset = queryset.order_by("-views")
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)