from django.urls import path

from api_v2.views import (
    ArticleListView,
    ArticleDetailView,
    ArticleUpdateView,
    ArticleDeleteView,
    CommentListView,
    CommentDetailView,
    CommentUpdateView,
    CommentDeleteView,
)

urlpatterns = [
    path('articles/', ArticleListView.as_view(), name='api-article-list'),
    path('articles/<int:pk>/', ArticleDetailView.as_view(), name='api-article-detail'),
    path('articles/<int:pk>/update/', ArticleUpdateView.as_view(), name='api-article-update'),
    path('articles/<int:pk>/delete/', ArticleDeleteView.as_view(), name='api-article-delete'),

    path('articles/<int:pk>/comments/', CommentListView.as_view(), name='api-comment-list'),
    path('comments/<int:pk>/', CommentDetailView.as_view(), name='api-comment-detail'),
    path('comments/<int:pk>/update/', CommentUpdateView.as_view(), name='api-comment-update'),
    path('comments/<int:pk>/delete/', CommentDeleteView.as_view(), name='api-comment-delete'),
]