from django.contrib import admin
from .models import Document, Category, Tag

#list_display -- to display columns
#list_filter --filter necessary infos..with specific/categories 
#search_fields --searching what we want .. 

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name", "description")
    ordering = ("name",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "is_published", "created_at", "views")
    list_filter = ("is_published", "category", "created_at", "tags")
    search_fields = ("title", "body", "category__name", "author__username")
    ordering = ("-created_at",)
    
    


