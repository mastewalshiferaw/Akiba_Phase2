import os
import django


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "kb_api.settings")
django.setup()

from django.db.models import Avg, Count, F, Q
from documents.models import Category, Document


def run_orm_practice():
    print("=== Django ORM Practice ===\n")

    # Retrieve all documents
    all_docs = Document.objects.all()
    print(f"1. All documents count: {all_docs.count()}")

    # Retrieve only published documents
    published_docs = Document.objects.filter(is_published=True)
    print(f"2. Published documents count: {published_docs.count()}")

    # Retrieve unpublished documents
    unpublished_docs = Document.objects.filter(is_published=False)
    print(f"3. Unpublished documents count: {unpublished_docs.count()}")

    # Find documents containing the word "Django" in their title
    django_title_docs = Document.objects.filter(title__icontains="Django")
    print(f"4. Documents with 'Django' in title: {django_title_docs.count()}")
    for doc in django_title_docs[:3]:
        print(f"   - {doc.title}")

    # Retrieve the latest 10 documents
    latest_10 = Document.objects.order_by("-created_at", "-id")[:10]
    print("\n5. Latest 10 documents (showing first 3):")
    for doc in latest_10[:3]:
        print(f"   - [{doc.id}] {doc.title}")

    # Find documents with more than 100 views
    popular_docs = Document.objects.filter(views__gt=100)
    print(f"\n6. Documents with > 100 views: {popular_docs.count()}")

    # Retrieve documents belonging to a specific category
    category_docs = Document.objects.filter(category__name="Django Development")
    print(f"7. Documents in 'Django Development': {category_docs.count()}")

    # Find documents with zero views
    zero_view_docs = Document.objects.filter(views=0)
    print(f"8. Documents with 0 views: {zero_view_docs.count()}")

    # Count all published documents
    published_count = Document.objects.filter(is_published=True).count()
    print(f"9. Count of published documents: {published_count}")

    # Retrieve categories containing more than 5 documents
    categories_over_5 = Category.objects.annotate(
        doc_count=Count("documents")
    ).filter(doc_count__gt=5)
    print("\n10. Categories with > 5 documents:")
    for cat in categories_over_5:
        print(f"   - {cat.name}: {cat.doc_count} docs")

    print("\n=== Advanced ORM Requirements ===\n")

    # Q objects: search titles OR document bodies
    q_docs = Document.objects.filter(
        Q(title__icontains="PostgreSQL") | Q(body__icontains="PostgreSQL")
    )
    print(f"11. Q search ('PostgreSQL' in title OR body): {q_docs.count()} docs")

    # F objects: increment document views safely at the database level
    sample_doc = Document.objects.first()
    if sample_doc:
        before_views = sample_doc.views
        Document.objects.filter(pk=sample_doc.pk).update(views=F("views") + 1)
        sample_doc.refresh_from_db()
        print(
            f"12. F() atomic increment on '{sample_doc.title}': "
            f"{before_views} -> {sample_doc.views}"
        )

    # aggregate(): calculate total documents and average views
    summary = Document.objects.aggregate(
        total_documents=Count("id"),
        average_views=Avg("views"),
    )
    avg_views = round(summary["average_views"] or 0, 2)
    print(
        f"13. aggregate(): Total docs = {summary['total_documents']}, "
        f"Average views = {avg_views}"
    )

    # annotate(): count documents in each category
    annotated_categories = Category.objects.annotate(
        doc_count=Count("documents")
    ).order_by("-doc_count")
    print("\n14. annotate(): Document count for every category:")
    for cat in annotated_categories:
        print(f"   - {cat.name}: {cat.doc_count}")


if __name__ == "__main__":
    run_orm_practice()