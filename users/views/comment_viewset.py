import logging
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.core.exceptions import ObjectDoesNotExist
from users.models import Comment
from users.serializers import CommentSerializer

logger = logging.getLogger(__name__)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def destroy(self, request, *args, **kwargs):
        """Override destroy to add logging"""
        # gözden geçirilecek

        try:
            instance = self.get_object()
            self.perform_destroy(instance)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ObjectDoesNotExist:
            logger.warning(f"Comment with pk={kwargs.get('pk')} not found for deletion")
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(f"Error deleting comment: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An error occurred while deleting the comment'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

