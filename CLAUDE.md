# CLAUDE.md

This file provides guidance to AI assistants (Claude and others) working on the Traveloffice codebase.

## Project Overview

**Traveloffice** is a growth product currently in its early stage. The repository is minimal and being set up for active development.

- **Repository**: pixdevil/Traveloffice
- **Primary branch**: `master`
- **Status**: Early-stage / bootstrap phase

## Repository Structure

```
Traveloffice/
└── README.md       # Project overview
```

As the project grows, this section should be updated to reflect the actual directory layout, e.g.:

```
Traveloffice/
├── src/            # Application source code
├── tests/          # Test suite
├── docs/           # Documentation
├── .github/        # CI/CD workflows
├── README.md
└── CLAUDE.md
```

## Development Workflow

### Branch Strategy

- `master` — stable, production-ready code
- `feature/<short-description>` — new features
- `fix/<short-description>` — bug fixes
- `claude/<session-id>` — AI-assisted development branches (auto-created)

Always branch from `master` for new work. Open a pull request and get review before merging.

### Git Commit Conventions

Use concise, imperative commit messages:

```
feat: add user authentication flow
fix: resolve date parsing bug in booking engine
docs: update API reference for search endpoint
refactor: extract payment service into separate module
test: add unit tests for pricing calculator
chore: upgrade dependencies
```

Prefixes: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`.

### Pull Requests

- Keep PRs focused and small when possible
- Write a clear description explaining *what* changed and *why*
- Link related issues
- Ensure all CI checks pass before requesting review

## Technology Stack

The stack has not been defined yet. Update this section once the project scaffolding is in place.

**Likely candidates to document here:**
- Language / runtime (Node.js, Python, Go, etc.)
- Framework (Next.js, FastAPI, Express, etc.)
- Database (PostgreSQL, MongoDB, etc.)
- Infrastructure / hosting (AWS, Vercel, etc.)
- Package manager (`npm`/`pnpm`/`yarn`, `pip`/`uv`, etc.)

## Getting Started

> Update this section once the project has an actual setup process.

Placeholder steps for a typical setup:

```bash
# 1. Clone the repository
git clone https://github.com/pixdevil/Traveloffice.git
cd Traveloffice

# 2. Install dependencies  (update command for your package manager)
# npm install  /  pip install -r requirements.txt  /  etc.

# 3. Copy environment config
# cp .env.example .env

# 4. Run the development server
# npm run dev  /  python main.py  /  etc.
```

## Running Tests

> Update once a test framework is configured.

```bash
# npm test  /  pytest  /  go test ./...  /  etc.
```

All tests must pass before merging to `master`.

## Linting and Formatting

> Update once linting tools are configured.

Enforce consistent style before committing:

```bash
# npm run lint  /  ruff check .  /  golangci-lint run  /  etc.
# npm run format  /  ruff format .  /  gofmt ./...  /  etc.
```

## Environment Variables

> Document all required environment variables here once `.env.example` is created.

| Variable | Description | Required |
|----------|-------------|----------|
| _(none yet)_ | — | — |

Store secrets in a secure secrets manager or CI environment variables. Never commit `.env` files or credentials.

## Key Conventions for AI Assistants

1. **Read before editing** — always read a file in full before making changes.
2. **Minimal changes** — only modify what is directly necessary; avoid scope creep.
3. **No secrets in code** — never hardcode API keys, passwords, or tokens.
4. **Update this file** — when new conventions, tools, or directories are introduced, update CLAUDE.md accordingly.
5. **Follow existing patterns** — match the style and structure already present in the codebase.
6. **Test coverage** — add or update tests for any logic you introduce.
7. **Branch discipline** — develop on the designated feature branch; never push directly to `master`.
8. **Commit granularity** — commit logically related changes together; avoid giant omnibus commits.

## CI/CD

> Update once GitHub Actions or another CI system is configured.

Planned checks on every pull request:
- Lint
- Unit tests
- Build / type-check

## Contact / Ownership

- **Maintainer**: pixdevil (tarun132.singh@gmail.com)
- **Created**: July 2025
