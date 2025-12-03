# api hatalarını standart formatta döndürmek için custom exception handler
import logging
from rest_framework.views import exception_handler
from rest_framework.exceptions import ValidationError, NotFound, PermissionDenied
from django.core.exceptions import ObjectDoesNotExist
from django.http import Http404
from rest_framework import status
from rest_framework.response import Response

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    # önce rest frameworkun exception handler'ını çağır
    response = exception_handler(exc, context)
    
    view = context.get('view', None)
    request = context.get('request', None)
    
    logger.error(
        f"Exception in {view.__class__.__name__ if view else 'Unknown'}: {str(exc)}",
        exc_info=True,
        extra={'request': request}
    )
    
    if response is not None:
        # response varsa formatı düzenle
        custom_response_data = {
            'error': True,
            'message': _get_error_message(exc),
            'status_code': response.status_code,
        }
        
        if isinstance(exc, ValidationError):
            custom_response_data['errors'] = response.data
        elif isinstance(response.data, dict):
            custom_response_data['errors'] = response.data
        else:
            custom_response_data['errors'] = {'detail': str(response.data)}
        
        response.data = custom_response_data
    else:
        # response yoksa (500 gibi) kendimiz oluştur
        if isinstance(exc, Http404):
            custom_response_data = {
                'error': True,
                'message': 'Resource not found',
                'status_code': status.HTTP_404_NOT_FOUND,
                'errors': {'detail': str(exc)}
            }
            response = Response(custom_response_data, status=status.HTTP_404_NOT_FOUND)
        elif isinstance(exc, ObjectDoesNotExist):
            custom_response_data = {
                'error': True,
                'message': 'Object not found',
                'status_code': status.HTTP_404_NOT_FOUND,
                'errors': {'detail': str(exc)}
            }
            response = Response(custom_response_data, status=status.HTTP_404_NOT_FOUND)
        else:
            custom_response_data = {
                'error': True,
                'message': 'Internal server error',
                'status_code': status.HTTP_500_INTERNAL_SERVER_ERROR,
                'errors': {'detail': 'An unexpected error occurred'}
            }
            if hasattr(exc, '__class__'):
                logger.exception(f"Unhandled exception: {exc.__class__.__name__}: {str(exc)}")
            response = Response(custom_response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    return response


def _get_error_message(exc):
    # exception'dan kullanıcı dostu mesaj çıkar
    if isinstance(exc, ValidationError):
        return 'Validation error'
    elif isinstance(exc, NotFound):
        return 'Resource not found'
    elif isinstance(exc, PermissionDenied):
        return 'Permission denied'
    elif isinstance(exc, Http404):
        return 'Resource not found'
    elif isinstance(exc, ObjectDoesNotExist):
        return 'Object not found'
    elif hasattr(exc, 'detail'):
        return str(exc.detail)
    elif hasattr(exc, 'message'):
        return str(exc.message)
    else:
        return str(exc)

