from celery import Celery
from .settings import settings

celery_app = Celery("turbo", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

def task(fn):
    return celery_app.task(fn)

def enqueue(fn, **kwargs):
    fn.delay(**kwargs)
