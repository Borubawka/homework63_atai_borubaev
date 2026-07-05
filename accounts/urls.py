from django.urls import path
from .views import (
    FollowView,
    ProfileUpdateView,
    ProfileView,
    RegisterView,
    UnfollowView,
    UserLoginView,
    UserLogoutView,
    UserProfileView,
    UserSearchView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("profile/edit/", ProfileUpdateView.as_view(), name="profile_edit"),
    path("search/", UserSearchView.as_view(), name="user_search"),
    path("<int:pk>/follow/", FollowView.as_view(), name="follow"),
    path("<int:pk>/unfollow/", UnfollowView.as_view(), name="unfollow"),
    path("<int:pk>/", UserProfileView.as_view(), name="user_profile"),
]