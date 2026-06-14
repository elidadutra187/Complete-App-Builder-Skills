# Mobile App Rules

Choose Flutter for Play Store-first apps unless the user prefers React Native or the existing project is JS.

Flutter architecture:

- presentation
- domain
- data
- repository pattern
- state management
- dependency injection

React Native architecture:

- TypeScript required.
- Expo when possible for iteration speed.
- TanStack Query for server state.
- Zustand for local client state when needed.
- React Hook Form plus schema validation for forms.

Play Store rules:

- Keep permissions minimal and contextual.
- Location permission must be tied to a clear user action such as SOS.
- Prepare Data Safety, privacy policy, terms, screenshots, content rating, and Brazil-only distribution when requested.
- Test on at least one small phone viewport before release.
