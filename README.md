# Customer Onboarding — HCL Hackathon

> **Status:** 🟡 Stage 1 (Discover & Frame) in progress. This README is updated at every checkpoint.
> Sections marked _TBD_ get filled in as the stages finish. No placeholder may remain at `hackathon-final`.

## Team

**Team name:** DeadLock

| Member | GitHub account | Main responsibility |
|---|---|---|
| Shubham Alyan | [shubham-alyan24](https://github.com/shubham-alyan24) | Lead: API, data store, CI/CD |
| Amarjeet | [Amarjeet0538](https://github.com/Amarjeet0538) | AI component and evaluation |
| Guruveer Singh | [GuruveerSingh85](https://github.com/GuruveerSingh85) | Research, evidence and synthetic data |
| Himanshu | [himanshuthukran4170-oss](https://github.com/himanshuthukran4170-oss) | Journey and architecture diagrams, UI checks |
| Deepak Kumar | [deepakbedwal35](https://github.com/deepakbedwal35) | Test plan, presentation, README |

Who does what at each stage: [docs/team-plan.md](docs/team-plan.md).

## Selected problem

_TBD after Stage 1._ Full framing: [docs/01-problem-framing.md](docs/01-problem-framing.md).

## Parked candidate problems

_TBD after Stage 1._ For each one: what it is, why we parked it, and what we would do next.

## Solution summary

_TBD after Stage 2._ Design: [docs/02-design.md](docs/02-design.md).

## Technology stack

| Layer | Choice | Why |
|---|---|---|
| User interface | React + TypeScript + Vite, Tailwind CSS | Fast to build, works on phones and laptops |
| Service / API | Node.js + Express (TypeScript) | Runs the processing pipeline and holds all decision logic |
| Business rules | `packages/rules`: pure TypeScript functions | Deterministic, unit-tested; shared by the API and the browser |
| Data store | SQLite through Drizzle ORM | No setup needed for a prototype; _added in the build stage_ |
| AI component | Python FastAPI service calling Groq (with a mock mode) | Isolated: no database access, holds the only AI key |
| Tests | Vitest, Supertest, pytest | |
| Delivery | GitHub Actions (CI on every push) | |

## Setup and run

Requires Node.js 22+, Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env                      # AI_PROVIDER=mock works with no API key
npm install                               # installs web, API and rules packages
npm run dev                               # API on :4000 + web app on :5173
cd services/ai && uv sync && uv run uvicorn app.main:app --reload --port 8000
```

## Tests

```bash
npm test                                  # rules + API (Vitest)
npm run lint && npm run typecheck
cd services/ai && uv run pytest           # AI service (mock provider, no key needed)
```

CI runs all of these on every push (`.github/workflows/ci.yml`). Coverage of the core flow and out-of-path cases is listed in `docs/test-plan.md` _(Stage 2)_.

## Implemented vs simulated

| Component | Implemented / Simulated / Mocked | Notes |
|---|---|---|
| _TBD_ | | |

## Assumptions

_TBD._ Every assumption here is also labelled in [docs/01-problem-framing.md](docs/01-problem-framing.md).

## Known limitations

_TBD after Stage 4._

## AI design note

_TBD._ This will cover the model or service used, prompts and context, guardrails, evaluation results and known failure modes.

## How we used AI to build this

We work with AI coding assistants deliberately:

- [AGENTS.md](AGENTS.md) holds the shared rules and context we give any AI assistant working in this repo.
- [docs/ai-assisted-engineering.md](docs/ai-assisted-engineering.md) logs what we delegated, what context and limits we gave, how we checked the result, and what went wrong.

## Data and secrets

- Every person, document and record in this repo is **synthetic**.
- No secrets are committed. Configuration goes through `.env`, which is ignored by git. See `.env.example` for the variable names.
