from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views import View

from articles.models import Article, Comment


class ArticleLikeView(LoginRequiredMixin, View):
    raise_exception = True

    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs["pk"])
        user = request.user

        if article.likes.filter(pk=user.pk).exists():
            article.likes.remove(user)
            liked = False
        else:
            article.likes.add(user)
            liked = True

        return JsonResponse({"liked": liked, "likes_count": article.likes.count()})


class CommentLikeView(LoginRequiredMixin, View):
    raise_exception = True

    def get(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=kwargs["pk"])
        user = request.user

        if comment.likes.filter(pk=user.pk).exists():
            comment.likes.remove(user)
            liked = False
        else:
            comment.likes.add(user)
            liked = True

        return JsonResponse({"liked": liked, "likes_count": comment.likes.count()})