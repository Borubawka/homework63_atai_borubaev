from django import forms
from .models import Comment, Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = (
            "image",
            "description",
        )
        labels = {
            "image": "Изображение",
            "description": "Описание",
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = (
            "text",
        )
        labels = {
            "text": "Комментарий",
        }