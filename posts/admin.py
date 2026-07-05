from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "author",
        "created_at",
        "likes_count",
        "comments_count",
    )
    list_filter = (
        "created_at",
    )
    search_fields = (
        "author__username",
        "description",
    )