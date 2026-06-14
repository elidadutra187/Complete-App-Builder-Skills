# Supportly Engineering Rules

Supportly must be built as a production-minded support product, not a generic demo.

## Product Direction

- Initial release: Brazil only.
- Language: Brazilian Portuguese.
- Name: Supportly.
- Initial audience: autistic adults.
- Expansion audience: neurodivergent people and anyone with emotional, sensory, cognitive, communication, or support needs.
- Core value: personal support, non-verbal communication, SOS, support network, crisis plan, energy-aware organization, AI assistance, and pattern reports.

## Default Architecture Path

Current phase: mobile-first PWA prototype.

Next production path:

- Mobile: Flutter for Android Play Store.
- Backend: FastAPI.
- Database: PostgreSQL.
- Auth: JWT or managed auth.
- AI: backend-mediated OpenAI/Gemini integration.
- Analytics: Firebase/GA4 only with consent.
- Deploy: Docker and VPS/Nginx or managed cloud.

## UX Rules

- Build usable screens first.
- Keep flows short and calm.
- Use large touch targets.
- Avoid noisy animation, visual clutter, and surprise audio.
- Every support-critical action must be understandable under stress.
- SOS must stay visible and simple.

## Accessibility Rules

- Use clear labels and readable contrast.
- Do not rely on color alone.
- Support low-verbal and non-verbal use.
- Keep text concise.
- Avoid time pressure.
- Provide privacy and sharing control.

## Security And Privacy Rules

Before public launch:

- Complete an OWASP Top 10 pass.
- Add rate limits to auth, comments, SOS, AI, and public forms.
- Validate inputs on backend and frontend.
- Keep secrets out of frontend code.
- Avoid logging health, emotional, location, contact, or AI prompt data.
- Add user data export and deletion paths.
- Add privacy policy, terms, and Play Store Data Safety content.

## Community Rules

The forum can exist in prototype mode locally, but public community release requires:

- Accounts or pseudonymous identities.
- Reporting.
- Blocking.
- Moderation queue.
- Abuse rate limits.
- Content deletion.
- Clear community guidelines.
- Crisis and emergency disclaimer.

## AI Rules

- AI is auxiliary, not clinical.
- Never present AI as diagnosis, therapy, or emergency service.
- AI suggestions must prefer the user's own profile, crisis plan, and saved strategies.
- AI must not share sensitive data with support network without explicit user action.

## Release Rules

Before Play Store Brazil production:

- Closed test with Brazilian users.
- Content rating.
- Privacy policy URL.
- Terms URL.
- Data Safety form.
- Screenshots in Portuguese.
- Location permission only when SOS location sharing is implemented and explained.
