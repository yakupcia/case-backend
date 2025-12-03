# web sunucuları (gunicorn, uwsgi vs.) bu dosyayı kullanır ---- araştır
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

application = get_wsgi_application()

