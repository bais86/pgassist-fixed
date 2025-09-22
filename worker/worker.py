from celery import Celery
from api.config import settings
celery_app = Celery('pgassist', broker=settings.REDIS_URL, backend=settings.REDIS_URL)
celery_app.autodiscover_tasks(['worker.tasks'])
