from rest_framework import serializers

from articles.models import Article, Comment


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'status', 'author', 'created_at', 'updated_at']
        read_only_fields = ['author']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'article', 'text', 'author', 'created_at', 'updated_at']
        read_only_fields = ['article', 'author']