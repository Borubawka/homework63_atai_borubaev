from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "phone",
        "gender",
        "publications_count",
        "followers_count",
        "following_count",
    )
    search_fields = (
        "user__username",
        "user__first_name",
        "phone",
    )