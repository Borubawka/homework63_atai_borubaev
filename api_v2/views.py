from rest_framework import permissions, status, viewsets
from rest_framework.authentication import (
    SessionAuthentication,
    TokenAuthentication,
)
from rest_framework.decorators import action
from rest_framework.response import Response

from posts.models import Like, Post

from .permissions import IsAuthorOrReadOnly
from .serializers import PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    authentication_classes = [
        SessionAuthentication,
        TokenAuthentication,
    ]

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]

        if self.action == "create":
            return [permissions.IsAuthenticated()]

        if self.action in ("update", "partial_update", "destroy"):
            return [
                permissions.IsAuthenticated(),
                IsAuthorOrReadOnly(),
            ]

        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(
        detail=True,
        methods=["post"],
        permission_classes=[permissions.IsAuthenticated],
    )
    def like(self, request, pk=None):
        post = self.get_object()

        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post,
        )

        if created:
            post.likes_count += 1
            post.save(update_fields=["likes_count"])

        return Response(
            {
                "liked": True,
                "likes_count": post.likes_count,
            },
            status=status.HTTP_200_OK,
        )

    @action(
        detail=True,
        methods=["post"],
        permission_classes=[permissions.IsAuthenticated],
    )
    def unlike(self, request, pk=None):
        post = self.get_object()

        deleted, _ = Like.objects.filter(
            user=request.user,
            post=post,
        ).delete()

        if deleted:
            post.likes_count -= 1
            post.save(update_fields=["likes_count"])

        return Response(
            {
                "liked": False,
                "likes_count": post.likes_count,
            },
            status=status.HTTP_200_OK,
        )