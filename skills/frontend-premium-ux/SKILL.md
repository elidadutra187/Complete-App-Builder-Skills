---
name: frontend-premium-ux
description: Build modern, professional frontend experiences with strong UX, responsive layouts, accessible states, and product-grade interaction quality. Use when designing screens, flows, dashboards, forms, tables, mobile-first web UI, or when the user wants a more polished frontend.
---

# Frontend Premium UX

Use this skill when the user needs frontend quality, not just working markup.

## Core Rules

- Build the real product surface first, not a decorative landing page.
- Work mobile first, then validate tablet and desktop.
- Keep visual hierarchy obvious through spacing, size, weight, and contrast.
- Use familiar controls: tabs, segmented controls, dialogs, drawers, toasts, dropdowns, switches, tables.
- Add immediate feedback for actions, saves, validation, and failures.
- Every meaningful flow needs loading, empty, error, and success states.
- Use skeletons for content-heavy loads when appropriate.
- Keep interaction density calm and intentional.

## Source Principles

- Refactoring UI: improve clarity with hierarchy and spacing before adding more styling.
- shadcn/ui: use accessible app primitives and data-heavy components where appropriate.
- Awesome React: prefer mature libraries for forms, server state, charts, and grids.
- React Bits: use motion for focus and affordance, not spectacle.
- Material Design 3: use strong mobile navigation and sheet patterns when relevant.

## Form And Flow Rules

- Validate in real time when it reduces user error.
- Keep primary actions limited and obvious.
- Do not hide critical actions behind ambiguous icons.
- Keep destructive actions explicit and confirmable.
- Use empty states that tell the user what to do next.

## Anti-Patterns

- generic AI dashboard look
- decorative gradients without product purpose
- giant hero blocks inside app surfaces
- noisy animation
- weak contrast
- placeholder lorem-style product copy
