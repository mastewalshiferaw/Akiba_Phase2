import random
import uuid
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Seed the database with categories, tags, authors, and 1,000 documents."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=1000,
            help="Number of documents to create (default: 1000)",
        )

    def handle(self, *args, **options):
        doc_count = options["count"]
        User = get_user_model()

        # Create at least 5 authors
        author_names = [
            ("abebe_k", "abebe@kbapi.dev"),
            ("sara_t", "sara@kbapi.dev"),
            ("dawit_m", "dawit@kbapi.dev"),
            ("hana_g", "hana@kbapi.dev"),
            ("yonas_b", "yonas@kbapi.dev"),
            ("liya_a", "liya@kbapi.dev"),
        ]
        authors = []
        for username, email in author_names:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={"email": email},
            )
            if created:
                user.set_password("AuthorPass123!")
                user.save()
            authors.append(user)

        category_data = [
            ("Python Programming", "Core Python syntax, data structures, and virtual environments."),
            ("Django Development", "Models, ORM queries, migrations, views, and Django Admin."),
            ("PostgreSQL", "Relational schemas, indexing, query plans, and SQL tuning."),
            ("API Development", "REST principles, serialization, pagination, and HTTP status codes."),
            ("Authentication & Security", "Permissions, hashing, JWT, and environment variable safety."),
            ("Testing & DevOps", "Unit tests, integration tests, Git workflows, and deployment."),
            ("Release Notes", "Occasional platform announcements and changelog updates."),
        ]
        categories = []
        for name, desc in category_data:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": desc},
            )
            categories.append(category)

        main_categories = categories[:-1]
        small_category = categories[-1]

        tag_names = [
            "Python",
            "Django",
            "PostgreSQL",
            "ORM",
            "REST API",
            "Authentication",
            "JWT",
            "Testing",
            "Indexing",
            "Optimization",
            "Security",
            "Best Practices",
        ]
        tags = []
        for tag_name in tag_names:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)

        title_templates = [
            "Getting Started with Django ORM Part {n}",
            "Mastering PostgreSQL Indexing Guide {n}",
            "Building Scalable Django REST APIs #{n}",
            "Understanding Python Asyncio Patterns #{n}",
            "Fixing N+1 Queries in Django Applications #{n}",
            "Securing API Endpoints with JWT Authentication #{n}",
            "Database Migration Best Practices in Django #{n}",
            "Writing Automated Tests with Pytest #{n}",
            "Optimizing PostgreSQL Query Plans #{n}",
            "Managing Environment Variables Safely #{n}",
        ]

        body_templates = [
            "This support article explains how Django ORM translates QuerySets into SQL and how to optimize database round trips with select_related and prefetch_related.",
            "Learn how to structure PostgreSQL tables, apply indexes on foreign keys, and inspect execution plans cleanly in production.",
            "A practical guide covering backend engineering patterns, clean validation, error handling, and automated testing workflows.",
            "Step-by-step troubleshooting notes for Django models, database migrations, authentication middleware, and API serialization.",
        ]

        documents_to_create = []
        for i in range(1, doc_count + 1):
            base_title = random.choice(title_templates).format(n=i)
            unique_slug = f"{slugify(base_title)}-{uuid.uuid4().hex[:6]}"
            body = f"{random.choice(body_templates)} Document reference #{i}."

            if i <= 3:
                category = small_category
            elif i <= 10:
                category = None
            else:
                category = random.choice(main_categories)

            # ~70% published, ~30% draft; ~10% with 0 views
            is_published = random.random() < 0.70
            views = 0 if random.random() < 0.10 else random.randint(1, 1500)

            documents_to_create.append(
                Document(
                    title=base_title,
                    slug=unique_slug,
                    body=body,
                    author=random.choice(authors),
                    category=category,
                    is_published=is_published,
                    views=views,
                )
            )

        created_docs = Document.objects.bulk_create(documents_to_create, batch_size=500)

        through_model = Document.tags.through
        m2m_links = []
        for doc in created_docs:
            selected_tags = random.sample(tags, k=random.randint(1, 4))
            for tag in selected_tags:
                m2m_links.append(through_model(document_id=doc.id, tag_id=tag.id))

        through_model.objects.bulk_create(m2m_links, batch_size=1000, ignore_conflicts=True)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(created_docs)} documents! "
                f"(Totals -> Categories: {Category.objects.count()}, "
                f"Tags: {Tag.objects.count()}, "
                f"Authors: {User.objects.count()}, "
                f"Documents: {Document.objects.count()})"
            )
        )
