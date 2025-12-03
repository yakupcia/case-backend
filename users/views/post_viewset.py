import logging
from rest_framework import viewsets
from users.models import Post
from users.serializers import PostSerializer

logger = logging.getLogger(__name__)


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

