from django.http import JsonResponse
from django.db import connections
from django.db.utils import OperationalError
from django.core.cache import cache


def health_check(request):
    """
    Health check endpoint'i.
    - Uygulamanın ayakta olduğunu
    - Veritabanı bağlantısının çalıştığını
    - Redis cache bağlantısının çalıştığını
    kontrol eder.
    """
    db_ok = True
    try:
        connection = connections["default"]
        connection.cursor()
    except OperationalError:
        db_ok = False

    redis_ok = True
    try:
        # redis testi
        cache.set('health_check_test', 'ok', 10)
        test_value = cache.get('health_check_test')
        if test_value != 'ok':
            redis_ok = False
        cache.delete('health_check_test')
    except Exception:
        redis_ok = False

    # iki servis de çalışıyorsa ok, değilse degraded (degraded: çalışmayan bir servis var)
    all_ok = db_ok and redis_ok
    status_code = 200 if all_ok else 503

    return JsonResponse(
        {
            "status": "ok" if all_ok else "degraded",
            "database": db_ok,
            "redis": redis_ok,
        },
        status=status_code,
    )


