# Contributing Guidelines

## Branch Naming
- Use `feature/<short-description>` for new features.
- Use `fix/<short-description>` for bug fixes.
- Use `docs/<short-description>` for documentation updates.

## Commit Message Format
- Use imperative mood and concise messages.
- Prefix with type: `feat:`, `fix:`, `docs:`, `tests:`, `chore:`.
- Example: `feat: add signup route with validation`

## Pull Request Workflow
- Fork the repository and create your branch from `main`.
- Ensure your changes pass tests locally: `pytest -vv`.
- Update documentation if applicable.
- Open a PR with:
  - Clear description of changes
  - Linked issue (if any)
  - Screenshots or logs (when helpful)
- Participate in code review and address feedback promptly.

## Code Style & Standards
- Follow existing patterns and conventions in the codebase.
- Avoid introducing breaking changes without discussion.
- Do not commit secrets; use `.env` for local development.

