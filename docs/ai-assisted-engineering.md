# How we used AI to build this

The brief assesses whether we directed AI deliberately. This log records what we delegated, the context and limits we gave, how we verified the result, and what went wrong. Add a row after any meaningful piece of AI-assisted work.

Shared rules given to every assistant: [`AGENTS.md`](../AGENTS.md).

| # | Time | Who | Tool | What we delegated | Context / limits given | How we verified | Outcome / what went wrong |
|---|---|---|---|---|---|---|---|
| 1 | Setup | Shubham | AI coding assistant | Scaffold the repo structure, README skeleton, doc templates, team task plan | Challenge brief and submission SOP pasted in full; team size and constraints | Shubham reviewed every file before pushing | Plan adopted. Commit attribution had to be corrected so only team members appear as contributors. |
| 2 | Stage 1 | Shubham | AI coding assistant | Monorepo skeleton (web, API, rules, AI service) and CI workflow | `docs/spec.md` §19–21 and §24; "no feature code yet"; mock AI only in CI; no secrets | Ran lint, typecheck, tests, web build and pytest locally; confirmed the lockfile contains the Linux binaries CI needs | All green. The assistant wanted to install an unfamiliar package that a deprecation warning recommended; **we refused**, because a dependency isn't trusted just because a warning names it. We kept the known package and accepted the warning. |
| 3 | Stage 1 | Shubham | AI coding assistant | `packages/rules`: format, check-digit and cross-field rules, name normalisation, decision policy, with unit tests | Spec §9 and §11; rules must be pure functions with no AI; every reason in plain English; mask sensitive values | 60 unit tests. The GSTIN check digit was **computed by hand** for the test fixture and cross-checked against a published example, so the test doesn't just trust the code. | All tests passed on the first run. Spelling variants are deliberately *not* resolved by rules; that goes to the AI judgment (scenario E1). |

| 4 | Stage 1 | Shubham | AI coding assistant with web search | Find sources for our assumed sector rules (SR1–SR6) and candidate problems | Official sources preferred (gov.in, rbi.org.in); exact quotes only; record "not found" rather than guess; label news and press releases as such | Every quote is copied word for word with its link, so anyone can check it. Claims were only upgraded to [Researched] where a quote directly supports them. | 10 sources found. **One source contradicted our assumption SR1** (GST registration is not universal), so we narrowed scope and recorded a limitation instead of hiding it. No official source was found for the GSTIN check-digit rule or SR5, so both stay [Assumption]. |

| 5 | Stage 2 | Shubham | AI coding assistant | Design document, target journey and architecture diagrams, full spec | The brief's Stage 2 checklist; spec §8–14; "rules decide, AI recommends, humans confirm" | Diagrams were rendered to PNG and **checked by eye**: four overlapping labels and a hidden arrow were found and fixed before committing. The design was cross-checked against the brief's required topics. | Two diagrams and a design doc covering every topic the brief requires. The first diagram drafts had layout errors that would have confused readers. |
| 6 | Stage 2 | Amarjeet | AI coding assistant | AI design note, 3 versioned prompts, a 31-pair name dataset for evaluation | `docs/spec.md` §10–13 sent with the task; an exact file list so the work couldn't clash with Shubham's | Checked by hand for fictional names and correct labels (by Amarjeet), then reviewed by Shubham against the spec: no secrets, prompts treat input as untrusted, the labels are balanced | **The review found a measurement flaw:** a look-alike-letter pair was counted against the AI's false-match target, although code (not AI) is the defence for that case. It was moved to its own `homoglyph` slice. |

## What we chose not to delegate

- Choosing the problem and deciding what counts as evidence. That is team judgement, and AI suggestions get validated against sources first.
- Adding dependencies the team hasn't vetted (see row 2).
- The decision policy (§11 of the spec): who can approve, when a human must confirm. The team agreed this; the code only implements it.
