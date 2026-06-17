from celery import Celery
import time

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"

celery_app = Celery(
    "Contas",
    broker=REDIS_URL,
    backend=REDIS_URL
)

@celery_app.task(name="contas.somar")
def calcular_soma(a, b):
    time.sleep(5)  # Simula uma tarefa demorada
    return a + b

@celery_app.task(name="contas.fatorial")
def calcular_fatorial(n):
    time.sleep(5)  # Simula uma tarefa demorada

    resultado = 1
    for i in range(2, n + 1):
        resultado *= i

    return resultado

celery_app.conf.update(
    task_track_started=True,
    result_expires=3600,
    result_persistent=True,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"]
)