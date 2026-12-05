# Contributing

1. **Fork** this repository and **clone** your fork.
2. Add the original repo as `upstream` and keep `main` in sync.
3. Create a branch named `feature/<short-name>` (for example `feature/calc`).
4. Use **Conventional Commits** for every commit message:
   - `feat: ...` new feature
   - `fix: ...` bug fix
   - `test: ...` tests only
   - `docs: ...` documentation only
   - `refactor: ...` code change that is not a feature or fix
5. Add or update unit tests and make sure `python -m unittest` passes.
6. Open a Pull Request to `main` using the PR template. Keep one topic per PR.
7. At least one approving review is required. PRs are merged with **squash merge**.

## Review etiquette
- Be kind and specific; review the code, not the person.
- Explain *why* a change is needed and suggest a fix where possible.
- Mark small style points as `nit:` so they are not blocking.
