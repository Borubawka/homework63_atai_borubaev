from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, View
from posts.models import Follow
from .forms import (
    ProfileForm,
    ProfileRegisterForm,
    RegisterForm,
    UserForm,
)

User = get_user_model()

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("home")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if "profile_form" not in context:
            context["profile_form"] = ProfileRegisterForm()

        return context

    def post(self, request, *args, **kwargs):
        self.object = None

        form = RegisterForm(request.POST)
        profile_form = ProfileRegisterForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid() and profile_form.is_valid():
            return self.forms_valid(form, profile_form)

        return self.forms_invalid(form, profile_form)

    def forms_valid(self, form, profile_form):
        user = form.save()

        profile = user.profile
        profile.avatar = profile_form.cleaned_data["avatar"]
        profile.about = profile_form.cleaned_data["about"]
        profile.phone = profile_form.cleaned_data["phone"]
        profile.gender = profile_form.cleaned_data["gender"]
        profile.save()

        login(self.request, user)

        return redirect(self.success_url)

    def forms_invalid(self, form, profile_form):
        return self.render_to_response(
            self.get_context_data(
                form=form,
                profile_form=profile_form,
            )
        )

class UserLoginView(LoginView):
    template_name = "accounts/login.html"

class UserLogoutView(LogoutView):
    next_page = reverse_lazy("home")

class ProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "accounts/profile.html"
    context_object_name = "profile_user"

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_following"] = False
        return context

class UserProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "accounts/profile.html"
    context_object_name = "profile_user"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["is_following"] = Follow.objects.filter(
            follower=self.request.user,
            following=self.object,
        ).exists()

        return context

class FollowView(LoginRequiredMixin, View):

    def post(self, request, pk):
        following = get_object_or_404(User, pk=pk)

        if following != request.user:

            follow, created = Follow.objects.get_or_create(
                follower=request.user,
                following=following,
            )

            if created:
                request.user.profile.following_count += 1
                request.user.profile.save()

                following.profile.followers_count += 1
                following.profile.save()

        return redirect("user_profile", pk=pk)

class UnfollowView(LoginRequiredMixin, View):

    def post(self, request, pk):
        following = get_object_or_404(User, pk=pk)

        follow = Follow.objects.filter(
            follower=request.user,
            following=following,
        )

        if follow.exists():
            follow.delete()

            request.user.profile.following_count -= 1
            request.user.profile.save()

            following.profile.followers_count -= 1
            following.profile.save()

        return redirect("user_profile", pk=pk)

class UserSearchView(LoginRequiredMixin, ListView):
    model = User
    template_name = "accounts/user_search.html"
    context_object_name = "users"

    def get_queryset(self):
        query = self.request.GET.get("q")

        if not query:
            return User.objects.none()

        return User.objects.filter(
            Q(username__icontains=query)
            | Q(first_name__icontains=query)
        )

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserForm
    template_name = "accounts/profile_edit.html"
    success_url = reverse_lazy("profile")

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if "profile_form" not in context:
            context["profile_form"] = ProfileForm(
                instance=self.request.user.profile
            )

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        form = self.get_form()
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=request.user.profile,
        )

        if form.is_valid() and profile_form.is_valid():
            form.save()
            profile_form.save()
            return redirect(self.success_url)

        return self.render_to_response(
            self.get_context_data(
                form=form,
                profile_form=profile_form,
            )
        )