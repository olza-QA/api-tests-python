# CLAUDE.md

## SUT
Restful-booker: https://restful-booker.herokuapp.com
Tests are designed from the API documentation (no OpenAPI file): https://restful-booker.herokuapp.com/apidoc/index.html

## Stack
Python 3.14, pytest, httpx, Pydantic, ruff

## Setup
```bash
pip install -r requirements-dev.txt
cp .env.example .env   # Windows: copy .env.example .env
```
Required variables in `.env`: `BASE_URL`, `AUTH_USERNAME`, `AUTH_PASSWORD`.

## Commands
```bash
pytest
ruff check .
ruff format .
```

## Structure
- `src/config.py`: settings from environment variables
- `src/api_client/`: thin httpx client, one method per endpoint, returns `httpx.Response`
- `src/models/`: Pydantic models (`strict=True`)
- `tests/conftest.py`: fixtures (client, token, booking with cleanup)
- `tests/`: tests, named after case IDs from `docs/test-cases.md`
- `docs/`: test strategy, test cases, bug reports (`docs/bugs/`)

## Rules
- Tests call the client in `src/api_client/`, never `httpx` directly.
- The client does not parse responses and does not call `raise_for_status()`: tests need raw status codes.
- Models parse responses and valid requests. Negative tests send a plain `dict`.
- Every test creates its own data and deletes it afterwards. Seed bookings are never used.
- Known bugs: assert the expected behavior and mark with `xfail(strict=True)`, not `skip`.
- Secrets live only in `.env` (in `.gitignore`); `.env.example` has placeholders.
- Commits follow Conventional Commits.

## Definition of done
- Tests pass locally (and in CI once step 8 is done)
- `ruff check .` is clean
- README is up to date
- Changes go through a branch and a pull request with a description

## Phase 1
The author writes the code. AI explains and reviews; it does not generate code.
