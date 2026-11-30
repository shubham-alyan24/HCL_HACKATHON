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

**Sector (our assumption):** Payvora, a fictional payments provider whose customers are small merchants, mostly sole proprietors.

> Payvora's onboarding reviewers find incomplete or inconsistent merchant applications by hand, and late. This delays activation for genuine merchants, and lets subtle mismatches slip through, such as payouts to an account the merchant doesn't own.

Payment aggregators in India must do due diligence on the merchants they onboard (RBI, source S5). Full framing, evidence and assumptions: [docs/01-problem-framing.md](docs/01-problem-framing.md).

## Parked candidate problems

| Candidate | Why we parked it | What we would do next |
|---|---|---|
| Merchants don't know what they need before they start | Drop-off can't be measured credibly with synthetic data, and an AI help assistant risks confident but wrong policy answers | Measure where merchants drop out, then build an assistant that answers only from the policy text, with its quotes checked by code |
| Chasing merchants by hand, with unclear requests | Mostly a consequence of the selected problem; its core is folded into our solution (an instant checklist plus a verified message) | Automatic reminders and response-time tracking |

## Solution summary

**OnboardCheck** checks a merchant's application (form, GST certificate and bank proof) in seconds and returns **APPROVED**, **PENDING** or **REJECTED**, with every check visible.

- **Rules make every decision.**
- **AI only recommends:** it reads the documents, judges names that are written differently, and drafts the message to the merchant.
- **A human confirms** every rejection and every approval that relied on AI.
- **Merchants with fixable mistakes get an instant checklist** instead of an email loop.
- **Fraud signals are never shown to merchants.**

Design: [docs/02-design.md](docs/02-design.md) · Full specification: [docs/spec.md](docs/spec.md)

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

Each assumption is labelled with its evidence in [docs/01-problem-framing.md](docs/01-problem-framing.md) and [docs/02-design.md](docs/02-design.md) §12.

- **Sector:** Payvora is a fictional payments provider; its customers are small merchants, mostly sole proprietors.
- **In scope:** GST-registered merchants only. Our research showed registration is only mandatory above a turnover threshold, so this is a scoping choice.
- **Checks:** GSTIN, PAN and IFSC structure rules are researched from official sources. The GSTIN check-digit algorithm and "payouts must go to the merchant's own account" are assumptions.
- **Simulated:** real GST registry and bank-account verification are simulated with format, check-digit and cross-field rules.
- **Documents:** PDFs with selectable text in P0; scanned PDFs in P1.
- **Messaging and login:** messages are delivered in the app, not by email. Login is demo-grade.

## Known limitations

_TBD after Stage 4._

## AI design note

The full note is [docs/ai-design.md](docs/ai-design.md).

| Topic | Summary |
|---|---|
| **Model / service** | Groq, `openai/gpt-oss-120b`, temperature 0, JSON-schema output. A mock provider is used for tests and CI. |
| **What AI does** | Reads fields from documents, judges ambiguous name pairs, drafts merchant messages. **It never sets a status.** |
| **Prompts and context** | Versioned prompt files in [`services/ai/app/prompts/`](services/ai/app/prompts/). Each task gets only the fields it needs; the extractor never sees the form values. |
| **Guardrails** | Document text is treated as untrusted data. Hidden text is detected by code. Schema checks with 1 retry. Confidence thresholds (0.7 / 0.8). A code verifier checks drafted messages. A human confirms AI-assisted approvals and all rejections. |
| **Evaluation** | Field accuracy, name-judgment false-match rate (target 0) and per-slice fairness, injection resistance: [`eval/`](eval/). _Results are added in Stage 4._ |
| **Known failure modes** | Transliterated names, initials, trade vs legal names, similar-but-different businesses (see the note, §9) |

## How we used AI to build this

We work with AI coding assistants deliberately:

- [AGENTS.md](AGENTS.md) holds the shared rules and context we give any AI assistant working in this repo.
- [docs/ai-assisted-engineering.md](docs/ai-assisted-engineering.md) logs what we delegated, what context and limits we gave, how we checked the result, and what went wrong.

## Data and secrets

- Every person, document and record in this repo is **synthetic**.
- No secrets are committed. Configuration goes through `.env`, which is ignored by git. See `.env.example` for the variable names.
