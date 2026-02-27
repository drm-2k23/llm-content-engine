## LLM Magazine Backend

Backend API for idea and magazine generation with multi-LLM and image providers, built on Django and DRF.

### Prerequisites

- Python 3.11+
- PostgreSQL
- `uv` for dependency and environment management

### Setup with uv

```bash
cd llm-content-engine

# Create and activate virtualenv
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install -e ".[dev]"

# Create local .env from example
cp .env.example .env

# Run migrations
uv run python manage.py migrate

# Create a superuser (for admin access)
uv run python manage.py createsuperuser

# Run the development server
uv run python manage.py runserver 0.0.0.0:8000
```

### Running tests

```bash
uv run pytest
```

