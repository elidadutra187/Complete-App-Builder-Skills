# Real-project exercise: a fictional-data growth dashboard

## Reference evidence

[Growth Metrics Toolkit](https://github.com/elidadutra187/growth-metrics-toolkit)
contains a local interactive dashboard and metric validation. Its
[reviewed implementation](https://github.com/elidadutra187/growth-metrics-toolkit/pull/2)
separates revenue/contribution, undefined ratios, observation periods and funnel
assumptions. That change passed 15 local tests and public CI during the audit.
This is evidence from that project, not proof that this skill collection was
used to produce it or that every future generated application is validated.

## Suggested task

Use $complete-app-builder to extend a fictional-data analytics dashboard.
Preserve the existing metric implementation and tests. Add one useful comparison
without a database, model API, analytics beacon or paid service. Do not present
universal benchmarks or simulated revenue as a commercial result.

## Apply the five skills

1. complete-app-builder: define the user decision, constraints and acceptance.
2. design-system-foundation: reuse typography, spacing, contrast and focus tokens.
3. frontend-premium-ux: implement default, invalid, empty and narrow-screen states.
4. calm-accessible-ui: keep text clear, motion optional and errors understandable.
5. scalable-app-architecture: keep metric logic separate from presentation and
   use the existing local fixture rather than adding a service.

## Acceptance evidence

Run relevant existing tests; verify undefined denominators, invalid inputs and
reset. Inspect the desktop and narrow-screen UI in a real browser, record the
observed viewport and interactions and disclose untested paths. Review the diff.
Do not claim a hosted dashboard, provider API integration or user study exists
unless it was actually produced. Retain original source attribution.
