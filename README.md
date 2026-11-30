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
| User interface | _TBD_ | |
| Service / API | _TBD_ | |
| Data store | _TBD_ | |
| AI component | _TBD_ | |
| Tests | _TBD_ | |
| Delivery | GitHub Actions (CI + deploy) | |

## Setup and run

_TBD when the first working slice is ready._

1. Copy `.env.example` to `.env`. The app runs with `AI_PROVIDER=mock`, so no key is needed.
2. _Install and run commands go here._

## Tests

_TBD._ This section will give the command that runs all tests, list which tests cover the core flow and which cover out-of-path cases, and link the latest results.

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
