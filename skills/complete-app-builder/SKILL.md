---
name: complete-app-builder
description: Build complete production-minded applications from idea to launch. Use when creating or evolving full apps, SaaS products, mobile apps, marketplaces, CRMs, automations, support apps, AI features, backend APIs, databases, deploy pipelines, Play Store launches, or when the user asks Codex to improve itself for complete app creation with full stack, modern frontend UX, accessibility, design systems, scalable architecture, security, mobile, and release discipline.
---

# Complete App Builder

Use this skill to build apps as products, not demos. It is the orchestrator skill for full app delivery.

## Operating Contract

1. Start from the user's business goal and launch target.
2. Keep a written roadmap in the repo.
3. Build in small verified increments.
4. Commit meaningful checkpoints when the project is a Git repo.
5. Prefer production-shaped architecture even for prototypes.
6. Validate UX, accessibility, SEO, security, and data privacy before calling work done.
7. For sensitive apps, avoid backend sharing until consent, moderation, retention, and deletion rules exist.
8. Never ship visually amateur UI: define tokens, layout rhythm, states, and accessible interactions.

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
- UI system: Tailwind CSS plus accessible component primitives such as shadcn/ui when React is used

For early validation, a PWA prototype is acceptable, but mark it as prototype and keep a migration path to mobile/backend.

## Reference Routing

- For visual/product UI decisions, first use `$frontend-premium-ux`.
- For design systems, tokens, component consistency, theming, and dark mode, use `$design-system-foundation`.
- For accessibility, calm UX, autistic/neurodivergent audiences, and low-sensory design, use `$calm-accessible-ui`.
- For backend/database/auth/service boundaries, use `$scalable-app-architecture`.
- Also read local references when needed:
  `references/frontend-premium.md`
  `references/backend-enterprise.md`
  `references/security-owasp.md`
  `references/mobile-apps.md`
  `references/accessibility-support.md`

## Frontend Baseline

Always build frontend work with these defaults unless the existing codebase already dictates another pattern:

- Mobile first responsive layout
- Design tokens for color, spacing, radius, shadows, and typography
- 8px spacing rhythm
- Dark mode support
- Loading, empty, error, success, and skeleton states
- Clear visual hierarchy and restrained palette
- Real forms with inline validation and useful feedback
- No cluttered dashboards, decorative noise, or generic landing-page filler
- WCAG AA contrast and keyboard basics
- Maximum of 3 primary actions per screen unless the workflow truly demands more

## Source Principles

When the user asks for polished app generation, fold these source principles into the work:

- Awesome Design Systems: tokens, reusable components, consistency
- Refactoring UI: hierarchy, spacing, contrast, visual restraint
- shadcn/ui: accessible app primitives, dialogs, drawers, toasts, data-heavy surfaces
- Awesome React: choose mature libraries for forms, state, charts, and grids
- React Bits: use modern motion sparingly for meaningful microinteractions
- Material Design 3: navigation, sheets, snackbars, mobile ergonomics
- Fluent Design: enterprise clarity for dashboards, CRMs, ERPs, and ops tools

## Special Domain Override

For products aimed at autistic adults, neurodivergent users, or support-heavy use cases:

- Keep sensory load low
- Avoid noisy motion and surprise audio
- Use large targets and predictable flows
- Support non-verbal communication paths
- Offer optional high contrast
- Keep emergency actions one tap away when relevant

## Completion Checklist

Before finalizing app work:

- Run available syntax/build/tests.
- Check keyboard/mobile layout basics.
- Check SEO basics for public web pages.
- Check every touched flow for loading, empty, and error states.
- Check data safety, permissions, and privacy implications.
- Check OWASP-relevant risks for the touched surface.
- Summarize what changed, what was verified, and the next concrete step.
