---
name: design-system-foundation
description: Create or improve design systems for apps and products. Use when defining tokens, typography, spacing, reusable UI components, theme structure, dark mode, visual consistency, or when the user wants interfaces to look more professional and systematic.
---

# Design System Foundation

Use this skill when the problem is consistency, polish, or scalability of UI.

## Default Rules

- Start with tokens for color, spacing, radius, border, shadow, and typography.
- Use an 8px spacing rhythm unless the existing system already uses another grid.
- Create semantic color tokens, not raw one-off hex values in components.
- Define component states: default, hover, focus, active, disabled, loading, error.
- Add dark mode from the start when the product benefits from it.
- Use accessible primitives and shared layout shells.
- Do not let feature screens invent new card styles, paddings, radii, or button treatments ad hoc.

## Source Principles

- Awesome Design Systems: centralize tokens and component contracts.
- Refactoring UI: use visual hierarchy, spacing, subtle contrast, and restraint.
- shadcn/ui: prefer accessible component composition when in React/Tailwind apps.
- Fluent Design: keep enterprise tools clear, stable, and scan-friendly.

## Output Requirements

When building or refactoring a UI system, produce:

- token definitions
- component inventory or shared primitives
- theme guidance
- responsive rules
- notes on where local one-off styling should be removed

## Guardrails

- Avoid one-off colors in component files.
- Avoid nested decorative cards.
- Avoid inconsistent radii and spacing jumps.
- Avoid theme logic that is scattered across pages.
