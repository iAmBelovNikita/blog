from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from api_v2.serializers import CommentSerializer
from articles.models import Article, Comment


class CommentListView(APIView):
    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs.get('pk'))
        serializer = CommentSerializer(article.comments.all(), many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs.get('pk'))
        serializer = CommentSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)
        author = request.user if request.user.is_authenticated else None
        serializer.save(article=article, author=author)
        return Response(serializer.data, status=201)


class CommentDetailView(APIView):
    def get(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=kwargs.get('pk'))
        serializer = CommentSerializer(comment)
        return Response(serializer.data)


class CommentUpdateView(APIView):
    def put(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=kwargs.get('pk'))
        serializer = CommentSerializer(instance=comment, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=404)
        serializer.save()
        return Response(serializer.data)


class CommentDeleteView(APIView):
    def delete(self, request, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=kwargs.get('pk'))
        pk = comment.pk
        comment.delete()
        return Response({'pk': pk}, status=204)