# from celery import Celery

# celery = Celery(
#     # "app",
#     # broker="memory://",
#     # backend="rpc://"
#     "file_tasks",
#      broker="amqp://guest:guest@localhost:5672",
#      backend="redis://localhost:6379/0"
# )

# celery.conf.task_routes = {
#     "app.tasks.*": {"queue": "files"}
# }
from celery import Celery

celery = Celery(
    "file_tasks",
    broker="amqp://guest:guest@localhost:5672//",
    backend="redis://localhost:6379/0"
)

# Optional: route all tasks in app.tasks to the "files" queue
celery.conf.task_routes = {
    "app.tasks.*": {"queue": "files"}
}

# Optional: expire results after 1 hour
celery.conf.result_expires = 3600
