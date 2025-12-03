import logging
from django.core.cache import cache
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from users.models import User
from users.serializers import UserSerializer, PostSerializer, AlbumSerializer, TodoSerializer
from users.models import Post, Album, Todo

logger = logging.getLogger(__name__)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def list(self, request, *args, **kwargs):
        """list users with redis cache support"""
        # pagination için page numarasını al (default 1)
        page = request.query_params.get('page', '1')
        cache_key = f"users:list:page:{page}"
        
        # cache'den kontrol et
        cached_data = cache.get(cache_key)
        if cached_data is not None:
            logger.info(f"Cache hit for {cache_key}")
            return Response(cached_data)
        
        # Cache miss - normal response al
        logger.info(f"Cache miss for {cache_key}")
        response = super().list(request, *args, **kwargs)
        
        cache.set(cache_key, response.data, timeout=600)
        
        return response

    def create(self, request, *args, **kwargs):
        """create user and invalidate list cache"""
        response = super().create(request, *args, **kwargs)
        
        # not: django-redis pattern delete için cache.delete_pattern kullanılabilir (ilerde daha iyi bir yaklaşım olabilir)
        # şimdilik ilk birkaç sayfayı manuel silelim
        for page in range(1, 11):
            cache_key = f"users:list:page:{page}"
            cache.delete(cache_key)
        
        logger.info("User created - list cache invalidated")
        return response

    @action(detail=True, methods=["get"])
    def posts(self, request, pk=None):
        user = self.get_object()
        posts = Post.objects.filter(user=user).order_by('-id')  # en yeni ilk göster
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def albums(self, request, pk=None):
        user = self.get_object()
        albums = Album.objects.filter(user=user)
        serializer = AlbumSerializer(albums, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def todos(self, request, pk=None):
        user = self.get_object()
        todos = Todo.objects.filter(user=user)
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)

