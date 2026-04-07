# AutoCar API

> **Prova de Backend** — Aluno: Thalles Cruz do Nascimento

API RESTful para gerenciamento de uma concessionária de veículos, construída com **FastAPI** e **MongoDB**.

## Tecnologias

- **Python 3.14**
- **FastAPI** — framework web
- **MongoDB** — banco de dados NoSQL
- **Pydantic** — validação de dados
- **Docker** — containerização

## Estrutura do Projeto

```
carapi/
├── main.py              # Entry point (FastAPI app)
├── database.py          # Conexão MongoDB via pymongo
├── requirements.txt     # Dependências Python
├── Dockerfile           # Imagem Python 3.14 slim
├── docker-compose.yml   # API + MongoDB
├── schemas/
│   └── car_schema.py    # Modelo Pydantic: Car
├── repositories/
│   └── car_repo.py      # CRUD direto no MongoDB
├── services/
│   └── car_service.py   # Regra de negócio
└── routers/
    └── car_router.py    # Rotas da API
```

## Como Rodar

### Pré-requisitos

- Docker
- Docker Compose

### Iniciando

```bash
docker compose up -d --build
```

O `docker compose` sobe dois containers:

- **mongodb** — MongoDB 7 na porta `27017`
- **api** — imagem construída a partir do `Dockerfile` base `python:3.14.3-slim`, instala as dependências e roda `uvicorn main:app --host 0.0.0.0 --port 8000`

Após o start:

- API: `http://localhost:8000`

### Parando

```bash
docker compose down
```

## Endpoints

| Método | Rota          | Descrição        | Body                                          |
|--------|---------------|------------------|-----------------------------------------------|
| GET    | `/`           | Home             | —                                             |
| GET    | `/cars`       | Listar carros    | —                                             |
| POST   | `/cars`       | Criar carro      | `{model, ano, fabricante, proprietario}`       |
| GET    | `/cars/{id}`  | Buscar por ID    | —                                             |
| PUT    | `/cars/{id}`  | Atualizar carro  | `{model, ano, fabricante, proprietario}`       |
| DELETE | `/cars/{id}`  | Deletar carro    | —                                             |