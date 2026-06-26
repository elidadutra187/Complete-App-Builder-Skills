---
name: scalable-app-architecture
description: Design scalable application architecture for production apps. Use when defining backend layers, service boundaries, auth, persistence, queues, deployment shape, API contracts, observability, or when the user wants architecture that can grow beyond a prototype.
---

# Scalable App Architecture

Use this skill when the risk is architectural drift, weak backend boundaries, or prototype-only decisions.

## Default Architecture Rules

- Separate delivery layers: UI, API boundary, services, persistence, infra.
- Keep routes/controllers thin.
- Put business rules in services.
- Put data access behind repositories or equivalent persistence boundaries.
- Use schema validation at every boundary.
- Keep migrations explicit and versioned.
- Prefer async/background jobs only when user value justifies the operational complexity.

## Default Stack Bias

- Web frontend: Next.js plus TypeScript
- Backend APIs: FastAPI
- Database: PostgreSQL
- Cache/queue: Redis when justified
- Object storage: S3-compatible
- Auth: managed auth or JWT with refresh rotation
- Deploy: Docker plus managed platform or VPS/Nginx

## Source Principles

- Awesome React: choose stable libraries for forms, state, and data-heavy UI.
- Fluent Design and enterprise app patterns: architecture should support dashboards, CRM, ERP, and ops workflows cleanly.
- Production-first engineering: observability, migrations, auth boundaries, and rollback paths matter.

## Validation Rules

- Add tests proportionate to blast radius.
- Check auth, authorization, rate limits, and data retention implications.
- Define failure behavior for external APIs and AI calls.
- Keep secrets out of frontend and logs.
