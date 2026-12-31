from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Document, Tag

User = get_user_model()


class KnowledgeBaseAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            email="tester@example.com",
            password="testpassword123",
        )
        self.category_backend = Category.objects.create(
            name="Backend",
            description="Backend engineering docs",
        )
        self.category_frontend = Category.objects.create(
            name="Frontend",
            description="Frontend engineering docs",
        )
        self.tag_python = Tag.objects.create(name="python")
        self.tag_django = Tag.objects.create(name="django")
        self.tag_react = Tag.objects.create(name="react")

        self.doc1 = Document.objects.create(
            title="Django REST Basics",
            slug="django-rest-basics",
            body="Learn how to build REST APIs with Django REST Framework.",
            author=self.user,
            category=self.category_backend,
            is_published=True,
            views=150,
        )
        self.doc1.tags.add(self.tag_python, self.tag_django)

        self.doc2 = Document.objects.create(
            title="Alpha Draft Guide",
            slug="alpha-draft-guide",
            body="Work in progress content.",
            author=self.user,
            category=self.category_frontend,
            is_published=False,
            views=25,
        )
        self.doc2.tags.add(self.tag_react)

    def test_category_crud(self):
        list_url = reverse("category-list")
        create_res = self.client.post(
            list_url,
            {"name": "DevOps", "description": "CI/CD and deployment guides"},
            format="json",
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        cat_id = create_res.data["id"]

        list_res = self.client.get(list_url)
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(list_res.data["count"], 3)

        detail_url = reverse("category-detail", args=[cat_id])
        patch_res = self.client.patch(
            detail_url,
            {"description": "Updated DevOps guides"},
            format="json",
        )
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_res.data["description"], "Updated DevOps guides")

        del_res = self.client.delete(detail_url)
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_tag_crud(self):
        list_url = reverse("tag-list")
        create_res = self.client.post(list_url, {"name": "postgres"}, format="json")
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        tag_id = create_res.data["id"]

        detail_url = reverse("tag-detail", args=[tag_id])
        get_res = self.client.get(detail_url)
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)
        self.assertEqual(get_res.data["name"], "postgres")

        put_res = self.client.put(detail_url, {"name": "postgresql"}, format="json")
        self.assertEqual(put_res.status_code, status.HTTP_200_OK)
        self.assertEqual(put_res.data["name"], "postgresql")

        del_res = self.client.delete(detail_url)
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_document_crud(self):
        list_url = reverse("document-list")
        payload = {
            "title": "PostgreSQL Indexing Tips",
            "body": "Use B-tree and GIN indexes carefully.",
            "author": self.user.id,
            "category": self.category_backend.id,
            "tags": [self.tag_python.id],
            "is_published": True,
            "views": 10,
        }
        create_res = self.client.post(list_url, payload, format="json")
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        doc_id = create_res.data["id"]
        self.assertEqual(create_res.data["author_username"], "tester")
        self.assertEqual(create_res.data["category_name"], "Backend")
        self.assertEqual(create_res.data["tag_names"], ["python"])

        detail_url = reverse("document-detail", args=[doc_id])
        get_res = self.client.get(detail_url)
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        put_payload = {
            "title": "PostgreSQL Indexing Updated",
            "body": "Updated indexing guide body.",
            "author": self.user.id,
            "category": self.category_backend.id,
            "tags": [self.tag_django.id],
            "is_published": True,
            "views": 50,
        }
        put_res = self.client.put(detail_url, put_payload, format="json")
        self.assertEqual(put_res.status_code, status.HTTP_200_OK)
        self.assertEqual(put_res.data["title"], "PostgreSQL Indexing Updated")

        patch_res = self.client.patch(
            detail_url, {"views": 75, "is_published": False}, format="json"
        )
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_res.data["views"], 75)
        self.assertFalse(patch_res.data["is_published"])

        del_res = self.client.delete(detail_url)
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(
            self.client.get(detail_url).status_code, status.HTTP_404_NOT_FOUND
        )

    def test_document_validation(self):
        list_url = reverse("document-list")

        short_title = self.client.post(
            list_url,
            {"title": "Hi", "body": "Valid body", "author": self.user.id},
            format="json",
        )
        self.assertEqual(short_title.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("title", short_title.data)

        empty_title = self.client.post(
            list_url,
            {"title": "   ", "body": "Valid body", "author": self.user.id},
            format="json",
        )
        self.assertEqual(empty_title.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("title", empty_title.data)

        publish_no_body = self.client.post(
            list_url,
            {
                "title": "Published Without Body",
                "body": "",
                "author": self.user.id,
                "is_published": True,
            },
            format="json",
        )
        self.assertEqual(publish_no_body.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("body", publish_no_body.data)

        bad_category = self.client.post(
            list_url,
            {
                "title": "Invalid Category Doc",
                "body": "Valid body",
                "author": self.user.id,
                "category": 99999,
            },
            format="json",
        )
        self.assertEqual(bad_category.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("category", bad_category.data)

        bad_tags = self.client.post(
            list_url,
            {
                "title": "Invalid Tag Doc",
                "body": "Valid body",
                "author": self.user.id,
                "tags": [99999],
            },
            format="json",
        )
        self.assertEqual(bad_tags.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("tags", bad_tags.data)

    def test_nonexistent_document_returns_404(self):
        url = reverse("document-detail", args=[999999])
        res = self.client.get(url)
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_filtering_searching_ordering(self):
        list_url = reverse("document-list")

        cat_res = self.client.get(f"{list_url}?category={self.category_backend.id}")
        self.assertEqual(cat_res.status_code, status.HTTP_200_OK)
        self.assertEqual(cat_res.data["count"], 1)

        pub_res = self.client.get(f"{list_url}?is_published=true")
        self.assertEqual(pub_res.data["count"], 1)

        views_res = self.client.get(f"{list_url}?min_views=100")
        self.assertEqual(views_res.data["count"], 1)

        tag_res = self.client.get(f"{list_url}?tag=python")
        self.assertEqual(tag_res.data["count"], 1)

        search_res = self.client.get(f"{list_url}?search=django")
        self.assertEqual(search_res.data["count"], 1)

        order_title_res = self.client.get(f"{list_url}?ordering=title")
        self.assertEqual(
            order_title_res.data["results"][0]["title"], "Alpha Draft Guide"
        )

        order_views_res = self.client.get(f"{list_url}?ordering=-views")
        self.assertEqual(
            order_views_res.data["results"][0]["title"], "Django REST Basics"
        )

    def test_pagination(self):
        for i in range(15):
            Document.objects.create(
                title=f"Generated Document {i}",
                slug=f"generated-document-{i}",
                body="Sample body content.",
                author=self.user,
                is_published=True,
                views=i,
            )
        list_url = reverse("document-list")
        default_page = self.client.get(list_url)
        self.assertEqual(default_page.status_code, status.HTTP_200_OK)
        self.assertEqual(len(default_page.data["results"]), 10)
        self.assertEqual(default_page.data["count"], 17)

        custom_page = self.client.get(f"{list_url}?page=1&page_size=20")
        self.assertEqual(len(custom_page.data["results"]), 17)

        page_2 = self.client.get(f"{list_url}?page=2")
        self.assertEqual(len(page_2.data["results"]), 7)

    def test_schema_and_docs_endpoints(self):
        schema_res = self.client.get(reverse("schema"))
        self.assertEqual(schema_res.status_code, status.HTTP_200_OK)

        docs_res = self.client.get(reverse("swagger-ui"))
        self.assertEqual(docs_res.status_code, status.HTTP_200_OK)

    def test_bonus_endpoints(self):
        pub_res = self.client.get("/api/documents/published/")
        self.assertEqual(pub_res.status_code, status.HTTP_200_OK)
        self.assertEqual(pub_res.data["count"], 1)

        mv_res = self.client.get("/api/documents/most-viewed/")
        self.assertEqual(mv_res.status_code, status.HTTP_200_OK)
        self.assertEqual(mv_res.data["results"][0]["title"], "Django REST Basics")
