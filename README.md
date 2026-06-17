# API de Soma e Fatorial com FastAPI, Celery e Redis
## Funcionamento da aplicação

A API recebe requisições HTTP e envia tarefas para o Celery, que as executa em segundo plano utilizando o Redis como broker e backend de resultados. Dessa forma, a API responde imediatamente ao usuário sem aguardar o término do processamento.

Fluxo de execução:

1. O cliente envia uma requisição para a API FastAPI;
2. A API envia a tarefa para o Celery;
3. O Redis armazena e distribui as tarefas;
4. O worker do Celery executa o processamento em background;
5. O resultado é armazenado no Redis.

---

## Estrutura do projeto

```text
.
├── images/
│   ├── celery.PNG
│   ├── estrutura.PNG
│   ├── fastapi.PNG
│   ├── fatorial_postman.PNG
│   ├── soma_postman.PNG
│   └── tasks.PNG
├── celery_app.py
├── main.py
├── README.md
└── requirements.txt
```

---

## Endpoints disponíveis

### Calcular soma

* Método: `POST`
* Endpoint:

```text
/calcular/soma
```

* Parâmetros:

  * `a`: primeiro número inteiro;
  * `b`: segundo número inteiro.

### Calcular fatorial

* Método: `POST`
* Endpoint:

```text
/calcular/fatorial
```

* Parâmetros:

  * `n`: número inteiro para cálculo do fatorial.

---

## Resultados obtidos

Os testes realizados no Postman demonstraram que as tarefas foram enviadas para o Celery e executadas com sucesso em background, sem bloquear a resposta da API. Os logs do worker confirmam a recepção e conclusão das tarefas de soma e fatorial.

## Descrição

Este projeto implementa uma API utilizando FastAPI integrada ao Celery e Redis para executar tarefas assíncronas em background.

As tarefas implementadas são:

* Cálculo da soma entre dois números;
* Cálculo do fatorial de um número.

O objetivo é demonstrar a execução de tarefas longas sem bloquear a resposta da API.

---

## Tecnologias utilizadas

- Python
- FastAPI
- Celery
- Redis
- Uvicorn

## Instalação das dependências

```bash
pip install -r requirements.txt
```

## Executando o Redis

Certifique-se de que o Redis esteja em execução na porta 6379.

## Executando o worker do Celery

```bash
py -m celery -A celery_app.celery_app worker --pool=solo -l info
```

## Executando a API

```bash
py -m uvicorn main:app --reload
```

## Testando a API no Postman

### Soma

**POST**

```text
http://127.0.0.1:8000/calcular/soma?a=10&b=20
```

### Fatorial

**POST**

```text
http://127.0.0.1:8000/calcular/fatorial?n=5
```

# Evidências de teste

## Estrutura do projeto

![Estrutura](images/estrutura.PNG)

## FastAPI em execução

![FastAPI](images/fastapi.PNG)

## Worker do Celery em execução

![Celery](images/celery.PNG)

## Teste da soma no Postman

![Soma](images/soma_postman.PNG)

## Teste do fatorial no Postman

![Fatorial](images/fatorial_postman.PNG)

## Execução das tarefas no Celery

![Tarefas](images/tasks.PNG)