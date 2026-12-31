# Week 3 Knowledge Base REST API - Testing Guide & cURL Examples

Base URL: `http://127.0.0.1:8000`

## Interactive Documentation
- OpenAPI Schema: `GET /api/schema/`
- Swagger UI: `GET /api/docs/`

## Endpoints

| Resource | List / Create | Retrieve / Update / Delete |
| --- | --- | --- |
| Documents | `/api/documents/` | `/api/documents/<id>/` |
| Categories | `/api/categories/` | `/api/categories/<id>/` |
| Tags | `/api/tags/` | `/api/tags/<id>/` |
| Published Documents (Bonus) | `/api/documents/published/` | - |
| Most Viewed Documents (Bonus) | `/api/documents/most-viewed/` | - |

## cURL Examples

### Categories
```bash
# List categories
curl http://127.0.0.1:8000/api/categories/

# Create a category
curl -X POST http://127.0.0.1:8000/api/categories/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Backend", "description": "Backend engineering docs"}'
```

### Tags
```bash
# List tags
curl http://127.0.0.1:8000/api/tags/

# Create a tag
curl -X POST http://127.0.0.1:8000/api/tags/ \
  -H "Content-Type: application/json" \
  -d '{"name": "python"}'
```

### Documents CRUD
```bash
# Retrieve all documents (paginated, default page_size=10)
curl http://127.0.0.1:8000/api/documents/

# Retrieve one document
curl http://127.0.0.1:8000/api/documents/1/

# Create a document (replace author/category/tags IDs with existing ones)
curl -X POST http://127.0.0.1:8000/api/documents/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Django REST Basics", "body": "Guide to DRF.", "author": 1, "category": 1, "tags": [1], "is_published": true}'

# Full update (PUT)
curl -X PUT http://127.0.0.1:8000/api/documents/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Django REST Updated", "body": "Updated guide.", "author": 1, "category": 1, "tags": [1], "is_published": true, "views": 100}'

# Partial update (PATCH)
curl -X PATCH http://127.0.0.1:8000/api/documents/1/ \
  -H "Content-Type: application/json" \
  -d '{"views": 250}'

# Delete a document
curl -X DELETE http://127.0.0.1:8000/api/documents/1/
```

### Validation Errors (Expected 400 Bad Request)
```bash
# Title shorter than 5 characters
curl -X POST http://127.0.0.1:8000/api/documents/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Hi", "body": "Valid body", "author": 1}'

# Publishing without body
curl -X POST http://127.0.0.1:8000/api/documents/ \
  -H "Content-Type: application/json" \
  -d '{"title": "No Body Doc", "body": "", "author": 1, "is_published": true}'

# Nonexistent category
curl -X POST http://127.0.0.1:8000/api/documents/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Bad Category", "body": "Valid body", "author": 1, "category": 99999}'
```

### Filtering, Searching, Ordering, Pagination
```bash
curl "http://127.0.0.1:8000/api/documents/?category=1"
curl "http://127.0.0.1:8000/api/documents/?is_published=true"
curl "http://127.0.0.1:8000/api/documents/?min_views=100"
curl "http://127.0.0.1:8000/api/documents/?tag=python"
curl "http://127.0.0.1:8000/api/documents/?search=django"
curl "http://127.0.0.1:8000/api/documents/?ordering=title"
curl "http://127.0.0.1:8000/api/documents/?ordering=-views"
curl "http://127.0.0.1:8000/api/documents/?page=2"
curl "http://127.0.0.1:8000/api/documents/?page=1&page_size=20"
```

### Nonexistent ID (Expected 404 Not Found)
```bash
curl -i http://127.0.0.1:8000/api/documents/999999/
```

## Running Automated Tests
```bash
python manage.py test documents
```
