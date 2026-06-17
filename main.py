from fastapi import FastAPI
from celery_app import calcular_soma, calcular_fatorial

app = FastAPI(
    title="Soma e Fatorial API",
    description="API para calcular soma e fatorial usando Celery e Redis",
    version="1.0.0"
)

@app.post("/calcular/soma")
def soma(a: int, b: int):
    tarefa = calcular_soma.delay(a, b)

    return {
        "task_id": tarefa.id,
        "message": "Tarefa de soma enviada para execução!"
    }

@app.post("/calcular/fatorial")
def fatorial(n: int):
    tarefa = calcular_fatorial.delay(n)

    return {
        "task_id": tarefa.id,
        "message": "Tarefa de fatorial enviada para execução!"
    }