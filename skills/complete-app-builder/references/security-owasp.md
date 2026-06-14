# Security Rules

Before finalizing any production-facing code, check the touched surface against OWASP Top 10.

Minimum audit:

- Injection: SQL, command, prompt, template, and HTML injection.
- XSS: escaped output, sanitized rich text, safe markdown/rendering.
- CSRF: state-changing browser requests protected when cookie auth exists.
- Auth: strong password handling or managed auth, secure reset flows, no token leaks.
- Authorization: every private object access checked server-side.
- Rate limiting: login, signup, comments, SOS, AI calls, uploads, and public forms.
- Input validation: schema validation at boundary, not only UI checks.
- Secrets: no keys in frontend, logs, repos, screenshots, or error messages.
- Headers: CSP, HSTS, X-Content-Type-Options, frame controls where relevant.
- Logs: no sensitive health, location, contact, token, or prompt data in logs.

For community features:

- Require reporting, blocking, moderation queue, abuse rate limits, and terms before public launch.
- Do not expose health/support records publicly.
- Default to pseudonymous display names.
- Add deletion/export paths for user-generated content.
