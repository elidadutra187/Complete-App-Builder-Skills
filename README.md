![Complete App Builder Skills](profile-cover.svg)

# Complete App Builder Skills

[![Skill documentation](https://github.com/elidadutra187/Complete-App-Builder-Skills/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/elidadutra187/Complete-App-Builder-Skills/actions/workflows/docs.yml)


Reusable Codex skills for building complete apps with modern UX, accessible frontend, scalable architecture, and production-minded delivery.

This repository is for people who want AI agents to generate apps that feel closer to real products than to generic demos.

## Product example

Start with the [Growth dashboard brief](examples/growth-dashboard-brief.md) and compare it with [the public Growth Metrics Toolkit](https://github.com/elidadutra187/growth-metrics-toolkit). The brief illustrates how the skill set separates product scope, design, accessibility and implementation verification. See also [engineering notes on bounded AI workflows](https://github.com/elidadutra187/elidadutra187/blob/main/engineering-notes.md).

**Verification evidence** (18 December 2026): [Skill documentation — passed in verified run](https://github.com/elidadutra187/Complete-App-Builder-Skills/actions/runs/46428302207). This links a completed historical check, not a promise of current or production test coverage. [Current workflow runs](https://github.com/elidadutra187/Complete-App-Builder-Skills/actions).

## What This Solves

- weak or amateur-looking UI
- missing design-system discipline
- inaccessible or noisy interfaces
- prototype-only architecture
- under-specified mobile and release workflows
- fragile AI-generated full stack projects

## Included Skills

| Skill | Purpose |
| --- | --- |
| `complete-app-builder` | Orchestrates full app delivery from idea to release |
| `design-system-foundation` | Defines tokens, themes, dark mode, and component consistency |
| `frontend-premium-ux` | Improves responsive UX, states, forms, and interaction quality |
| `calm-accessible-ui` | Guides low-sensory, accessible, neurodivergent-friendly interfaces |
| `scalable-app-architecture` | Shapes backend, auth, persistence, and growth-ready architecture |

## Best For

- SaaS products
- CRMs and internal tools
- marketplaces
- mobile apps
- AI-backed apps
- support and accessibility products
- polished frontend rebuilds
- architecture upgrades beyond prototype stage

## Design And Product Principles

These skills intentionally fold in practical guidance inspired by:

- Awesome Design Systems
- Refactoring UI
- shadcn/ui
- Awesome React
- React Bits
- Material Design 3
- Fluent Design

## Default Stack Bias

Unless the existing repo or user request dictates otherwise, the skills lean toward:

- frontend web: Next.js + TypeScript
- mobile: Flutter, or Expo React Native when iteration speed matters more
- backend: FastAPI
- database: PostgreSQL
- auth: JWT or managed auth
- cache and queues: Redis when justified
- storage: S3-compatible object storage
- AI: OpenAI or Gemini through a backend boundary
- deploy: Docker plus VPS/Nginx or managed cloud
- analytics: Firebase or GA4 with consent

## Repository Layout

- `skills/complete-app-builder`
- `skills/design-system-foundation`
- `skills/frontend-premium-ux`
- `skills/calm-accessible-ui`
- `skills/scalable-app-architecture`
- `engineering-rules.md`

The main `complete-app-builder` skill also includes focused references for frontend, backend, mobile, accessibility, and security concerns.

## Installation

Copy the desired skill folders into your Codex skills directory:

`$CODEX_HOME/skills` (the skills directory configured for your Codex environment)

Example layout:

```text
~/.codex/skills/
  complete-app-builder/
  design-system-foundation/
  frontend-premium-ux/
  calm-accessible-ui/
  scalable-app-architecture/
```

Restart Codex after installing or updating skills.

## Example Usage

```text
Use $complete-app-builder to turn this idea into a production-minded app roadmap and implementation plan.
```

```text
Use $frontend-premium-ux to redesign this dashboard with better hierarchy, states, and responsive behavior.
```

```text
Use $design-system-foundation to create tokens, dark mode, and reusable UI primitives for this app.
```

```text
Use $calm-accessible-ui to adapt this app for autistic and neurodivergent adults with low sensory load.
```

```text
Use $scalable-app-architecture to define backend boundaries, auth, persistence, and deploy shape for this product.
```

## Accessibility And Support Focus

This repository is especially useful for support-oriented products, including apps for autistic adults and other neurodivergent users, where sensory load, consent-first sharing, predictable flows, and calm UX matter as much as visual polish.

## Evidence-based example

The [Growth dashboard brief](examples/growth-dashboard-brief.md) applies the five
skills to a real public analytics project using fictional data. It links actual
implementation and verification evidence while clearly separating that reference
from the suggested skill exercise. No claim that a prompt alone guarantees a
production-ready application is made.

## Authorship and scope

Maintained and curated by Élida Dutra. [Attribution](ATTRIBUTION.md) records
design references and distinguishes this original instruction text from external
frameworks, trademarks and publications. [MIT](LICENSE) applies to this
repository's original curation, not to the referenced books or third-party code.

`engineering-rules.md` is a generic project contract. Historical versions had a
high-level Supportly prototype brief; they contain no production implementation
or participant records and must not be treated as current product specifications.
The commercial Supportly repository remains separate and private.
