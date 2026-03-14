from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import User, Post, Comment
from .serializers import UserSerializer, PostSerializer, CommentSerializer, PostLightSerializer, UserLightSerializer
from rest_framework.response import Response
from .permissions import IsAuthorOrReader, IsCreatorOrReader
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        
        return [IsCreatorOrReader()]
    
    def lightweight(self, request):
        users = User.objects.all()
        serializer = UserLightSerializer(users, many=True)
        return Response(serializer.data)  
    

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReader]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    def lightweight(self, request):
        posts = Post.objects.all()
        serializer = PostLightSerializer(posts, many=True)
        return Response(serializer.data)
    

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReader]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
