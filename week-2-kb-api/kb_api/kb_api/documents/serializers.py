from django.contrib.auth import get_user_model
from django.utils.text import slugify
from rest_framework import serializers

from .models import Category, Document, Tag

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    document_count = serializers.IntegerField(source="documents.count", read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "description", "created_at", "document_count"]
        read_only_fields = ["id", "created_at", "document_count"]


class TagSerializer(serializers.ModelSerializer):
    document_count = serializers.IntegerField(source="documents.count", read_only=True)

    class Meta:
        model = Tag
        fields = ["id", "name", "document_count"]
        read_only_fields = ["id", "document_count"]


class DocumentSerializer(serializers.ModelSerializer):
    title = serializers.CharField(
        max_length=200,
        allow_blank=False,
        error_messages={
            "blank": "Document title cannot be empty.",
            "required": "Document title is required.",
        },
    )
    body = serializers.CharField(
        allow_blank=True,
        required=False,
        default="",
    )
    slug = serializers.SlugField(
        max_length=220,
        required=False,
        allow_blank=True,
    )
    author = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
        error_messages={
            "does_not_exist": "Selected author does not exist.",
            "incorrect_type": "Author must be a valid user ID.",
        },
    )
    author_username = serializers.CharField(source="author.username", read_only=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        allow_null=True,
        required=False,
        error_messages={
            "does_not_exist": "Selected category does not exist.",
            "incorrect_type": "Category must be a valid category ID.",
        },
    )
    category_name = serializers.CharField(
        source="category.name",
        read_only=True,
        default=None,
    )
    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False,
        error_messages={
            "does_not_exist": "One or more selected tags do not exist.",
            "incorrect_type": "Each tag must be a valid tag ID.",
        },
    )
    tag_names = serializers.StringRelatedField(source="tags", many=True, read_only=True)

    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "slug",
            "body",
            "author",
            "author_username",
            "category",
            "category_name",
            "tags",
            "tag_names",
            "is_published",
            "views",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "author_username",
            "category_name",
            "tag_names",
            "created_at",
            "updated_at",
        ]

    def validate_title(self, value):
        cleaned = value.strip()
        if not cleaned:
            raise serializers.ValidationError("Document title cannot be empty.")
        if len(cleaned) < 5:
            raise serializers.ValidationError(
                "Document title must be at least 5 characters long."
            )
        return cleaned

    def validate(self, attrs):
        is_published = attrs.get(
            "is_published",
            self.instance.is_published if self.instance else False,
        )
        body = attrs.get(
            "body",
            self.instance.body if self.instance else "",
        )
        if is_published and not str(body).strip():
            raise serializers.ValidationError(
                {"body": "Document body is required when publishing."}
            )
        return attrs

    def _generate_unique_slug(self, base_text, instance=None):
        base_slug = slugify(base_text) or "document"
        slug = base_slug[:220]
        counter = 1
        qs = Document.objects.all()
        if instance is not None:
            qs = qs.exclude(pk=instance.pk)
        while qs.filter(slug=slug).exists():
            suffix = f"-{counter}"
            slug = f"{base_slug[:220 - len(suffix)]}{suffix}"
            counter += 1
        return slug

    def create(self, validated_data):
        tags = validated_data.pop("tags", [])
        request = self.context.get("request")
        if "author" not in validated_data:
            if request and request.user and request.user.is_authenticated:
                validated_data["author"] = request.user
            else:
                raise serializers.ValidationError(
                    {"author": "Author is required for unauthenticated requests."}
                )
        slug = validated_data.get("slug", "")
        if not slug:
            validated_data["slug"] = self._generate_unique_slug(validated_data["title"])
        document = Document.objects.create(**validated_data)
        if tags:
            document.tags.set(tags)
        return document

    def update(self, instance, validated_data):
        tags = validated_data.pop("tags", None)
        if "slug" in validated_data and not validated_data["slug"]:
            validated_data["slug"] = self._generate_unique_slug(
                validated_data.get("title", instance.title),
                instance=instance,
            )
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags is not None:
            instance.tags.set(tags)
        return instance
