# Apple Tree API

FastAPI backend project implementing apple tree management with DDD and SOLID principles.

## Features

- 🌳 Plant trees with automatic apple generation (3-10 apples)
- 🍎 Pick apples with business invariant validation
- 🏗️ Clean architecture with layer separation
- 📦 Imperative SQLAlchemy mapping (no declarative_base)
- 🐘 PostgreSQL database
- 🔄 Alembic migrations
- 🐳 Docker support

## Architecture

The project follows Domain-Driven Design (DDD) and SOLID principles with clear layer separation:

```
┌─────────────────────────────────────────────────┐
│          PRESENTATION (API)                     │
└──────────────────┬──────────────────────────────┘
                   ↓
┌──────────────────▼──────────────────────────────┐
│          APPLICATION (Services)                 │
└──────────────────┬──────────────────────────────┘
                   ↓
┌──────────────────▼──────────────────────────────┐
│          DOMAIN (Business Logic)                │
└──────────────────▲──────────────────────────────┘
                   ↑
┌──────────────────┴──────────────────────────────┐
│          INFRASTRUCTURE (Technical)             │
└─────────────────────────────────────────────────┘
```

### Layers:

- **Domain**: Business entities (Tree, Apple), value objects, exceptions, repository interfaces
- **Application**: Services with business logic, DTO schemas
- **Infrastructure**: Database connection, persistence models, repository implementations
- **Presentation**: FastAPI routers, error handlers, dependencies

## Business Rules (Invariants)

1. ❌ Cannot pick the last red apple on the tree
2. ❌ Cannot pick a green apple if there are fewer than 2 greens on the tree
3. ❌ Cannot pick an already picked apple
4. ❌ There must always remain at least one apple of any color on the tree

## Requirements

- Python 3.12+
- PostgreSQL
- Docker (optional)

## Installation

### Using uv (recommended)

```bash
# Install uv
pip install uv

# Install dependencies
uv pip install -e .

# Install dev dependencies
uv pip install -e ".[dev]"
```

### Using Docker

```bash
# Build and run
docker-compose up --build

# Access API at http://localhost:8000
# API docs at http://localhost:8000/docs
```

## Database Setup

### Local Development

```bash
# Create .env file
cp .env.example .env

# Update DATABASE_URL in .env if needed
# DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/apple_tree

# Run migrations
alembic upgrade head
```

### Docker

Migrations run automatically on container startup.

## Running the Application

### Local

```bash
# Run server
uvicorn src.main:app --reload

# Or using Python
python -m src.main
```

### Docker

```bash
docker-compose up
```

## API Endpoints

### 1. Plant a Tree
```http
POST /trees
```

Creates a tree with 3-10 apples (at least 1 red and 1 green).

**Response:**
```json
{
  "id": "uuid",
  "created_at": "datetime",
  "apples": [
    {
      "id": "uuid",
      "tree_id": "uuid",
      "color": "red",
      "is_picked": false,
      "created_at": "datetime"
    }
  ]
}
```

### 2. Get a Tree
```http
GET /trees/{tree_id}
```

Returns tree with all apples.

### 3. Pick an Apple
```http
POST /apples/{apple_id}/pick
```

Marks apple as picked. Returns 400 if invariant violated.

**Error Response:**
```json
{
  "code": "CANNOT_PICK_LAST_RED_APPLE",
  "message": "Cannot pick the last red apple on the tree"
}
```

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src tests/
```

## Project Structure

```
apple_tree_project/
├── src/
│   ├── domain/              # Business logic
│   ├── application/         # Use cases
│   ├── infrastructure/      # Technical details
│   └── presentation/        # API
├── alembic/                 # Database migrations
├── tests/                   # Tests
├── pyproject.toml           # Dependencies
├── Dockerfile               # Docker configuration
└── docker-compose.yml       # Docker Compose
```

## Development

### Creating Migrations

```bash
# Auto-generate migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Code Quality

The project follows:
- ✅ SOLID principles
- ✅ Clean architecture
- ✅ Type hints everywhere
- ✅ No business logic in routers
- ✅ Repository pattern
- ✅ Dependency injection

## Technology Stack

- **FastAPI** - Web framework
- **SQLAlchemy 2.0** - ORM with imperative mapping
- **Alembic** - Database migrations
- **Pydantic V2** - Data validation
- **PostgreSQL** - Database
- **asyncpg** - Async PostgreSQL driver
- **pytest** - Testing framework
- **Docker** - Containerization

## License

MIT