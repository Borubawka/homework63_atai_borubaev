from django.urls import path
from .views import (
    ProfileUpdateView,
    ProfileView,
    RegisterView,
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
    path("<int:pk>/", UserProfileView.as_view(), name="user_profile"),
]