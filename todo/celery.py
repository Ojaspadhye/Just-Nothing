import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "todo.settings")

app = Celery("todo")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()


app.conf.beat_schedule = {
    "todo-things-not-completed": {
        "task": "actions.tasks.get_unfinished_tasks",
        "schedule": crontab(hour=23, minute=0)
    }
}
