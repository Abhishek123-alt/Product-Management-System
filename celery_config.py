import os

from celery import Celery


celery_app = Celery(
    "celery app",
    broker=os.getenv('REDIS_ULR'),
    backend=os.getenv('REDIS_ULR'),
    include=['products.tasks']
)