from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, View
from .forms import CommentForm, PostForm
from .models import Follow, Like, Post

class HomeView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "posts/home.html"
    context_object_name = "posts"

    def get_queryset(self):
        following = Follow.objects.filter(
            follower=self.request.user
        ).values_list(
            "following_id",
            flat=True,
        )

        return Post.objects.filter(
            Q(author=self.request.user)
            | Q(author__in=following)
        ).order_by("-created_at")

class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = self.object.comments.all()
        context["form"] = CommentForm()

        context["is_liked"] = Like.objects.filter(
            user=self.request.user,
            post=self.object,
        ).exists()

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if not request.user.is_authenticated:
            return redirect("login")

        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = self.object
            comment.save()

            self.object.comments_count += 1
            self.object.save()

        return redirect(
            "post_detail",
            pk=self.object.pk,
        )

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "posts/post_form.html"
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class LikeView(LoginRequiredMixin, View):

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)

        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post,
        )

        if created:
            post.likes_count += 1
            post.save()

        return redirect(
            "post_detail",
            pk=pk,
        )

class UnlikeView(LoginRequiredMixin, View):

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)

        like = Like.objects.filter(
            user=request.user,
            post=post,
        )

        if like.exists():
            like.delete()

            post.likes_count -= 1
            post.save()

        return redirect(
            "post_detail",
            pk=pk,
        )