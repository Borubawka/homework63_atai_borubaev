from django.urls import path
from .views import (
    HomeView,
    PostCreateView,
    PostDetailView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("posts/create/", PostCreateView.as_view(), name="post_create"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
]