# Generic project engineering contract

Define the target user, supported platforms, primary task, data sensitivity,
source of truth and observable acceptance criteria before choosing a stack.
Inspect the active repository and its instructions before replacing working
architecture. A PWA, native app and backend are distinct delivery choices.

Use a consistent design system, readable labels, keyboard support, large enough
targets and predictable states. Validate narrow screens, empty states, failures
and recovery. Do not invent user research or accessibility certification.

Enforce authentication and tenant-scoped authorization on the server. Validate
inputs, keep secrets outside Git, sanitize logs and use fictional examples.
Record intent/outcome for external writes and reconcile ambiguous timeouts.
Honor revocation, uninstall, opt-out and deletion immediately. Avoid unnecessary
polling, duplicate API calls, idle jobs and databases added only for a diagram.

For sensitive sharing, define consent, retention, export and deletion first.
AI assistance is optional and bounded: validate its outputs, do not pass private
context without authorization, and do not represent generated text as verified
clinical, legal, financial or academic evidence.

Test boundaries appropriate to the change, inspect the diff and provide actual
verification evidence. Preserve current commercial terms and customer records.
Use isolated branches for risky changes and a tested rollback before deployment.
No local test alone certifies production OAuth or a marketplace submission.
