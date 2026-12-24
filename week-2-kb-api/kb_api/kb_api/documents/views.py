from django.shortcuts import render
from .models import Document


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