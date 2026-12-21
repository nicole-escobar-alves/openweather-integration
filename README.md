# OpenWeather Integration

API REST desenvolvida com **Python, FastAPI e PostgreSQL**, integrada à API pública [Open-Meteo](https://open-meteo.com/) para consulta de previsões meteorológicas e dados de geolocalização.

A aplicação utiliza Docker e Docker Compose para facilitar a configuração e execução do ambiente, dispensando a instalação local das dependências.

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
- Pytest-Asyncio

## Repositório

[GitHub – openweather-integration](https://github.com/nicole-escobar-alves/openweather-integration)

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
│       └── model/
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
.env.example
```

**Responsabilidades das camadas:**

- **API:** disponibilização dos endpoints e validação das requisições.
- **Domain:** definição dos modelos de domínio e conversão de dados.
- **Service:** implementação das regras de negócio e orquestração dos processos.
- **Infrastructure:** integração com a API Open-Meteo e persistência dos dados no PostgreSQL.
- **Tests:** testes automatizados para validar o comportamento da aplicação.



## Arquitetura do Banco de Dados

O projeto utiliza **PostgreSQL** para armazenar informações de localização geográfica e previsões meteorológicas obtidas por meio da API Open-Meteo.

O banco de dados segue um modelo relacional composto por duas entidades principais:

- **locations:** Armazena informações geográficas obtidas por meio do serviço de geocodificação.
- **weather_forecasts:** Armazena previsões meteorológicas associadas a uma localização.

### Tabelas

#### `locations`

Armazena informações geográficas das localidades obtidas por meio do serviço de geocodificação.

| Coluna | Tipo | Restrições |
|---|---|---|
| external_id | INTEGER | Chave primária |
| name | VARCHAR(100) | NOT NULL |
| latitude | FLOAT | NOT NULL |
| longitude | FLOAT | NOT NULL |
| elevation | FLOAT | NULL |
| country_id | INTEGER | NULL |
| country | VARCHAR(100) | NULL |
| created_at | TIMESTAMPTZ | NOT NULL |

#### `weather_forecasts`

Armazena as informações meteorológicas associadas a uma localização.

| Coluna | Tipo | Restrições |
|---|---|---|
| id | INTEGER | Chave primária, autoincremento |
| location_id | INTEGER | Chave estrangeira, NOT NULL |
| forecast_time | TIMESTAMPTZ | NOT NULL |
| temperature_2m | FLOAT | NULL |
| relative_humidity_2m | INTEGER | NULL |
| precipitation | FLOAT | NULL |
| wind_speed_10m | FLOAT | NULL |
| created_at | TIMESTAMPTZ | NOT NULL |

## Pré-requisitos

É necessário ter instalado:

- Docker Desktop ou Docker Engine.
- Docker Compose v2.

Não é necessário instalar Python, pip ou PostgreSQL localmente.

## Configuração

Clone o repositório:

```bash
git clone git@github.com:nicole-escobar-alves/openweather-integration.git
```

Alternativamente, utilize HTTPS:

```bash
git clone https://github.com/nicole-escobar-alves/openweather-integration.git
```

Acesse a pasta do projeto:

```bash
cd openweather-integration
```

Crie o arquivo de variáveis de ambiente a partir do modelo disponibilizado:

```bash
cp .env.example .env
```

Verifique as variáveis de ambiente e ajuste os valores, caso necessário.

## Executando a aplicação

Na raiz do projeto, execute:

```bash
docker compose up --build -d
```

Esse comando:

1. Constrói a imagem Docker da aplicação.
2. Cria os containers necessários.
3. Inicializa o banco de dados PostgreSQL.
4. Aguarda a inicialização do banco de dados por meio do health check.
5. Inicia os serviços definidos no Docker Compose.

Para verificar os containers em execução:

```bash
docker compose ps
```

Para acompanhar os logs da aplicação:

```bash
docker compose logs -f open-weather-integration
```

## Acessando a API

Com a aplicação em execução, os seguintes recursos estarão disponíveis:

| Recurso | Endereço |
|---|---|
| API | http://localhost:8080 |
| Swagger UI | http://localhost:8080/swagger#/ |
| ReDoc | http://localhost:8080/redoc |
| OpenAPI JSON | http://localhost:8080/openapi.json |

A documentação interativa permite consultar os endpoints disponíveis e executar requisições diretamente pelo navegador.

## Testes automatizados

Os testes unitários utilizam Pytest e Pytest-Asyncio.

Para executar os testes dentro do container da aplicação, execute na raiz do projeto:

```bash
docker compose exec open-weather-integration python -m pytest tests/unit -v
```

Para executar os testes com relatório de cobertura:

```bash
docker compose exec open-weather-integration python -m pytest tests/unit --cov=app -v
```

**Observação:** as dependências de desenvolvimento, incluindo Pytest, Pytest-Asyncio e Pytest-Cov, precisam estar instaladas no container para executar esses comandos.

## Encerrando a aplicação

Para interromper e remover os containers:

```bash
docker compose down
```

Para remover também o volume do PostgreSQL e todos os dados persistidos:

```bash
docker compose down -v
```

**Atenção:** o segundo comando apaga permanentemente os dados armazenados no volume do banco de dados.

## API externa

As informações meteorológicas e de geolocalização são obtidas por meio da [Open-Meteo API](https://open-meteo.com/).

Os endpoints públicos utilizados pelo projeto não exigem chave de autenticação.

---

Desenvolvido como parte de um desafio técnico para uma oportunidade na área de Desenvolvimento de Software.