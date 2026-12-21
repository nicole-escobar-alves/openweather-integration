# OpenWeather Integration

API REST desenvolvida com **Python, FastAPI e PostgreSQL**, integrada à API pública [Open-Meteo](https://open-meteo.com/) para consulta de dados meteorológicos e geolocalização.

A aplicação utiliza Docker e Docker Compose para facilitar a configuração e execução do ambiente.

## Tecnologias

- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL 17
- HTTPX
- Pydantic
- Docker
- Docker Compose
- Pytest

## Arquitetura

O projeto utiliza uma arquitetura em camadas, separando as responsabilidades da aplicação:

```text
app/
├── api/
│   ├── controllers/
│   └── schemas/
├── domain/
│   ├── mapper/
│   └── model/
├── infra/
│   ├── database/
│   │   ├── entity/
│   │   └── repository/
│   └── external/
│      └── model/
└── service/

tests/
├── unit/
│   ├── api/
│   ├── external/
│   ├── mapper/
│   └── service/

Dockerfile
docker-compose.yml
requirements.txt
.env
```

**Responsabilidades das camadas:**

- **API:** disponibilização dos endpoints e validação das requisições.
- **Domain:** modelos de domínio e conversão de dados.
- **Service:** regras de negócio e orquestração dos processos.
- **Infrastructure:** integração com a API Open-Meteo e persistência no PostgreSQL.
- **Tests:** testes automatizados das funcionalidades.

## Pré-requisitos

É necessário ter instalado:

- Docker Desktop ou Docker Engine.
- Docker Compose v2.

Não é necessário instalar Python, pip ou PostgreSQL localmente.

## Configuração

Clone o repositório:

```bash
git clone <REPOSITORY_URL>
```

Acesse a pasta do projeto:

```bash
cd openweather-integration
```

Crie o arquivo `.env` na raiz do projeto, utilizando as variáveis de ambiente esperadas pelo `docker-compose.yml`.

Exemplo de configuração:

```env
POSTGRES_DB=weather_db
POSTGRES_USER=weather_user
POSTGRES_PASSWORD=weather_password

DATABASE_URL=postgresql+psycopg://weather_user:weather_password@db:5432/weather_db
```

Ajuste os valores conforme a configuração do Docker Compose.

## Executando a aplicação

Na raiz do projeto, execute:

```bash
docker compose up --build -d
```

Esse comando:

1. Constrói a imagem da aplicação.
2. Cria os containers necessários.
3. Inicializa o banco de dados PostgreSQL.
4. Inicia os serviços definidos no Docker Compose.

Para verificar os containers em execução:

```bash
docker compose ps
```

## Acessando a API

Com a aplicação em execução, acesse:

| Recurso | Endereço |
|---|---|
| API | http://localhost:8080 |
| Swagger UI | http://localhost:8080/docs |
| ReDoc | http://localhost:8080/redoc |

## Testes automatizados

Os testes unitários utilizam Pytest e Pytest-Asyncio.

Para executar os testes dentro do container da aplicação:

```bash
docker compose exec <nome-do-servico-da-api> python -m pytest tests/unit -v
```

Para executar os testes com relatório de cobertura:

```bash
docker compose exec <nome-do-servico-da-api> python -m pytest tests/unit --cov=app -v
```

As dependências de desenvolvimento devem estar instaladas