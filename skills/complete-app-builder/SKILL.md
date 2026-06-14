---
name: complete-app-builder
description: Build complete production-minded applications from idea to launch. Use when creating or evolving full apps, SaaS products, mobile apps, marketplaces, CRMs, automations, support apps, AI features, backend APIs, databases, deploy pipelines, Play Store launches, or when the user asks Codex to improve itself for complete app creation with full stack, UX, security, backend, mobile, and release discipline.
---

# Complete App Builder

Use this skill to build apps as products, not demos.

## Operating Contract

1. Start from the user's business goal and launch target.
2. Keep a written roadmap in the repo.
3. Build in small verified increments.
4. Commit meaningful checkpoints when the project is a Git repo.
5. Prefer production-shaped architecture even for prototypes.
6. Validate UX, accessibility, security, and data privacy before calling work done.
7. For sensitive apps, avoid backend sharing until consent, moderation, retention, and deletion rules exist.

## Default Stack

Use this stack unless the project already has a different stack or the user requests another:

- Frontend web: Next.js, TypeScript
- Mobile: Flutter for Play Store-first apps; Expo React Native when faster iteration matters
- Backend: FastAPI
- Database: PostgreSQL
- Auth: JWT with refresh-token rotation or managed auth
- Cache/queues: Redis when justified
- Storage: S3-compatible object storage
- AI: OpenAI or Gemini through a backend boundary
- Deploy: Docker, VPS/Nginx or managed platforms
- Analytics: Firebase/GA4 with consent

For early validation, a PWA prototype is acceptable, but mark it as prototype and keep a migration path to mobile/backend.

## Reference Routing

- For visual/product UI decisions, read `references/frontend-premium.md`.
- Before backend/database/auth changes, read `references/backend-enterprise.md`.
- Before security-sensitive or release work, read `references/security-owasp.md`.
- Before mobile packaging or Play Store work, read `references/mobile-apps.md`.
- For accessibility and support/community products, read `references/accessibility-support.md`.

## Completion Checklist

Before finalizing app work:

- Run available syntax/build/tests.
- Check keyboard/mobile layout basics.
- Check data safety, permissions, and privacy implications.
- Check OWASP-relevant risks for the touched surface.
- Summarize what changed, what was verified, and the next concrete step.
