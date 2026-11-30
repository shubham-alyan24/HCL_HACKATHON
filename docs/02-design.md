# 02 — Design (Stage 2)

> When this is done, put the diagrams in `docs/diagrams/` (PNG or PDF), commit, tag the commit `stage2-complete`, push the tag and share the commit link with the organisers.

## 1. Response in one paragraph

## 2. Alternatives we considered

| Option | Pros | Cons | Decision |
|---|---|---|---|
| | | | |

## 3. User journey

_Diagram: `docs/diagrams/02-target-journey.png`. Mark who acts at each step (customer, employee, system, AI) and where humans review._

## 4. Architecture

_Diagram: `docs/diagrams/03-architecture.png`. Show UI → API → data store, the AI component, and which parts are mocked._

## 5. Technology choices

| Layer | Choice | Why | Alternative rejected |
|---|---|---|---|
| UI | | | |
| API | | | |
| Data | | | |
| AI | | | |
| Tests | | | |
| Delivery | GitHub Actions | | |

## 6. Data model

## 7. API

| Method | Path | Purpose | Who can call it |
|---|---|---|---|
| | | | |

## 8. AI design

- **Role:** what the AI does
- **Decides vs recommends:** what it only recommends, and what stays deterministic and why
- **Inputs and context:** what data it receives, and what it never receives
- **Output contract:** schema, and how the output is validated
- **Guardrails:** prompt injection, unsafe or unverified output, bias, privacy, explainability
- **Human-in-the-loop:** where a person reviews or overrides
- **Failure handling:** timeout, invalid output, provider down → fallback
- **Evaluation plan:** realistic cases plus failure cases, and how we score them

## 9. Security

Input validation, access (real or simulated), secrets handling, data minimisation.

## 10. Test approach

Core flow, at least one out-of-path case, AI-specific tests (incorrect or unsafe output, ambiguous input, prompt injection).

## 11. Key decisions log

| # | Decision | Reason | Date/time |
|---|---|---|---|
| | | | |
