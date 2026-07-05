from django.contrib import admin
from .models import Comment, Follow, Post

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

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "author",
        "post",
        "created_at",
    )
    list_filter = (
        "created_at",
    )
    search_fields = (
        "author__username",
        "text",
    )

@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = (
        "follower",
        "following",
        "created_at",
    )
    list_filter = (
        "created_at",
    )
    search_fields = (
        "follower__username",
        "following__username",
    )