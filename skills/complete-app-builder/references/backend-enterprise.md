# Backend Enterprise Rules

Use layered architecture when backend scope is nontrivial:

- Controllers/routes: HTTP boundary only.
- Services: business rules and orchestration.
- Repositories: database access.
- DTOs/schemas: request/response validation.
- Middlewares: auth, rate limits, request IDs, logging.
- Tests: unit tests for services and integration tests for API contracts.

FastAPI defaults:

- Pydantic schemas for every boundary.
- SQLAlchemy models and repositories.
- Alembic migrations for every schema change.
- JWT or managed auth through dependency injection.
- Pytest for service and route tests.

Database rules:

- Use migrations, foreign keys, constraints, and transactions.
- Add indexes for lookup/filter/join columns.
- Never build raw SQL from string-concatenated user input.
- Model retention/deletion rules for sensitive data.
- Use soft delete only when product/legal needs justify it.
