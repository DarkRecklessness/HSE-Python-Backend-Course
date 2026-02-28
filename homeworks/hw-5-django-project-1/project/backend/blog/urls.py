from django.urls import path
from .views import UserViewSet, PostViewSet, CommentViewSet

urlpatterns = [
    path('posts/lightweight/', PostViewSet.as_view({'get': 'lightweight'}), name='post-lightweight'),
    path('posts/', PostViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='post-list'),
    path('posts/<int:pk>/', PostViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='post-detail'),


    path('users/lightweight/', UserViewSet.as_view({'get': 'lightweight'}), name='user-lightweight'),
    path('users/', UserViewSet.as_view({
        'get': 'list', 
        'post': 'create'
    }), name='user-list'),
    path('users/<int:pk>/', UserViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='user-detail'),


    path('comments/', CommentViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='comment-list'),
    path('comments/<int:pk>/', CommentViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='comment-detail'),
]