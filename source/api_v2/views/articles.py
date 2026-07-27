from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from api_v2.serializers import ArticleSerializer
from articles.models import Article


class ArticleListView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)
        author = request.user if request.user.is_authenticated else None
        serializer.save(author=author)
        return Response(serializer.data, status=201)


class ArticleDetailView(APIView):
    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs.get('pk'))
        serializer = ArticleSerializer(article)
        return Response(serializer.data)


class ArticleUpdateView(APIView):
    def put(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs.get('pk'))
        serializer = ArticleSerializer(instance=article, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=404)
        serializer.save()
        return Response(serializer.data)


class ArticleDeleteView(APIView):
    def delete(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs.get('pk'))
        pk = article.pk
        article.delete()
        return Response({'pk': pk}, status=204)