from django.urls import path
from .views import (
    HomeView,
    LikeView,
    PostCreateView,
    PostDetailView,
    UnlikeView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("posts/create/", PostCreateView.as_view(), name="post_create"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path("posts/<int:pk>/like/", LikeView.as_view(), name="like",),
    path("posts/<int:pk>/unlike/", UnlikeView.as_view(),name="unlike",),
]