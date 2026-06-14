# API de Produtos - P2

API REST para gerenciamento de produtos, desenvolvida com FastAPI e PostgreSQL em container Docker.

## Tecnologias

- **Python 3.12** + **FastAPI**
- **PostgreSQL 16** (via Docker)
- **SQLAlchemy** (ORM)
- **Pytest** (testes automatizados)
- **Docker** + **Docker Compose**

## Estrutura do Projeto

```
.
├── app/
│   ├── __init__.py
│   ├── main.py          # Ponto de entrada da aplicação
│   ├── database.py      # Configuração do banco de dados
│   ├── models.py        # Modelos SQLAlchemy
│   ├── schemas.py       # Schemas Pydantic
│   └── routers/
│       ├── __init__.py
│       └── products.py  # Rotas CRUD de produtos
├── tests/
│   ├── __init__.py
│   ├── conftest.py      # Fixtures do Pytest
│   └── test_products.py # Testes automatizados
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Endpoints da API

| Método | Rota                  | Descrição                  |
|--------|-----------------------|----------------------------|
| GET    | `/`                   | Status da API              |
| POST   | `/products/`          | Criar produto              |
| GET    | `/products/`          | Listar todos os produtos   |
| GET    | `/products/{id}`      | Buscar produto por ID      |
| PUT    | `/products/{id}`      | Atualizar produto          |
| DELETE | `/products/{id}`      | Remover produto            |

## Como Executar a Aplicação

### Pré-requisitos

- [Docker](https://www.docker.com/) instalado
- [Docker Compose](https://docs.docker.com/compose/) instalado

### 1. Subir os containers

```bash
docker-compose up --build
```

A API estará disponível em: `http://localhost:8000`

Documentação interativa (Swagger): `http://localhost:8000/docs`

### 2. Parar os containers

```bash
docker-compose down
```

Para remover também o volume do banco de dados:

```bash
docker-compose down -v
```

---

## Como Executar os Testes

> A aplicação utiliza **PostgreSQL** rodando em Docker (conforme configurado no `docker-compose.yml`).
> Para os testes automatizados, é utilizado um banco **SQLite em memória** isolado — isso é uma prática padrão de desenvolvimento que permite rodar os testes rapidamente sem depender da infraestrutura Docker. Toda a lógica CRUD é validada da mesma forma, pois ambos são bancos de dados relacionais.

### 1. Criar e ativar o ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Rodar os testes

```bash
pytest tests/ -v
```

Saída esperada: todos os testes passando com status **PASSED**.

---

## Exemplo de Uso

### Criar um produto

```bash
curl -X POST http://localhost:8000/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Notebook", "description": "Notebook gamer", "price": 3500.00, "stock": 10}'
```

### Listar produtos

```bash
curl http://localhost:8000/products/
```

### Atualizar produto

```bash
curl -X PUT http://localhost:8000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 3200.00}'
```

### Deletar produto

```bash
curl -X DELETE http://localhost:8000/products/1
```
