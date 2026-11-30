# Team plan

**Single source of truth for who does what.** Shubham updates it at the start of each stage.

- **Shubham** and **Amarjeet** own the large tasks.
- **Members 3, 4 and 5** own small, self-contained tasks that don't need paid AI tools.
- Free ChatGPT or Gemini is fine for wording help. If you use one, paste in [`AGENTS.md`](../AGENTS.md) first and never paste in real personal data.

## Timeline

Times below follow the brief's stage lengths. **Confirm the real clock times with the organisers and write them here.**

| Stage | Length | Clock time | Must be done before it ends |
|---|---|---|---|
| Setup | first 30 min | _fill in_ | Form submitted, collaborators added, README pushed |
| 1. Discover & Frame | 90 min | _fill in_ | `docs/01-problem-framing.md` + tag `stage1-complete` + commit link sent to organisers |
| 2. Design | 60 min | _fill in_ | `docs/02-design.md` + diagrams + tag `stage2-complete` + commit link sent |
| 3. Build | ~4 h | _fill in_ | Working slice pushed in small commits |
| 4. Test & Learn | 45 min | _fill in_ | Test summary, including AI tests |
| 5. Present & Defend | 45 min | _fill in_ | Tag `hackathon-final` pushed **before the cutoff** |

---

## Setup (first 30 minutes) — URGENT

| Who | Task | Done |
|---|---|---|
| Shubham | Agree on a team name. Rename the repo if you want to (Settings → General → name). | ☐ |
| Shubham | Add all 4 teammates as collaborators (Settings → Collaborators → Add people). | ☐ |
| Members 3–5, Amarjeet | Accept the collaborator invite (check email or github.com/notifications). | ☐ |
| Shubham | Submit the [Microsoft Form](https://forms.cloud.microsoft/r/vJWLiXKXUp): team name, everyone's **full** names, repo URL, AI-review consent. Screenshot the confirmation page. | ☐ |
| Shubham | Push this starter repo (README, docs templates). | ☐ |
| Everyone | Send Shubham your full name and GitHub username for the README. | ☐ |
| Everyone | Test the Teams meeting link (laptop browser, or the app on your phone). | ☐ |

---

## Stage 1 — Discover & Frame (90 min)

| Who | Task | Output file |
|---|---|---|
| **Shubham** | Lead the problem discussion and make the final call on the problem. In parallel, set up the code skeleton and CI once the stack is chosen. | `docs/01-problem-framing.md` (final edit) |
| **Amarjeet** | Use AI to explore the onboarding domain and draft three candidate problems in the template. Label every claim. **Check each source link yourself** before it goes in. | `docs/01-problem-framing.md` |
| **Member 3** | **Find evidence (Google, no AI needed).** Find 3–5 public sources about onboarding problems: application drop-off, slow document checks, repeated requests for missing documents, KYC delays. For each, copy the link and an **exact quote or figure**. Never summarise from memory. | `docs/research-notes.md` |
| **Member 4** | **Draw the current journey.** Use the free tool [app.diagrams.net](https://app.diagrams.net) to draw the 7 steps from section 2 of the brief, with who acts at each step. Mark likely pain points in red. Export as PNG. | `docs/diagrams/01-current-journey.png` |
| **Member 5** | **Build the presentation skeleton.** Make Google Slides or PowerPoint with one slide per point in section 9 of the brief (problem, parked problems, evidence vs assumptions, alternatives, what we built, tools, testing, AI in solution, AI in building, limitations). Titles only for now. | Shared slides link (put it in the team chat) |

### Discussion starters for candidate problems

These were suggested by AI and are **unverified**. The team must validate them or replace them.

1. **Incomplete or inconsistent applications cause rework loops.** Customers submit missing documents or details that don't match. Reviewers catch this by hand and send requests back, and each loop adds delay. *AI idea:* check the application and the (synthetic) document text before submission, list exactly what's missing or mismatched in plain language, and draft the request message. Deterministic rules decide eligibility, and a reviewer approves. **[Hypothesis]**
2. **Customers abandon long application forms** because they don't know what's needed or why. *AI idea:* a guided assistant that answers "what do I need?" based only on the organisation's (fictional) policy. **[Hypothesis]**
3. **Reviewers spend too long reading unstructured cases.** *AI idea:* a summary for the reviewer with flagged risks and cited fields, where the human makes the decision. **[Hypothesis]**

Our current lean is **#1**. It's a focused slice, it has a clear split between what AI recommends and what rules decide, it has natural out-of-path tests (missing document, name mismatch, a prompt injection hidden in document text), and it serves both customers and reviewers.

---

## Stage 2 — Design (60 min) — tentative, finalised after Stage 1

| Who | Task | Output |
|---|---|---|
| **Shubham** | Architecture, data model, API, tech stack decision. | `docs/02-design.md` sections 4–7, 9 |
| **Amarjeet** | AI design: role, decides vs recommends, inputs, guardrails, human review, evaluation plan. | `docs/02-design.md` section 8 |
| **Member 3** | **Synthetic test data.** Create 8–10 fake applicants in a spreadsheet: 4 normal, plus edge cases (missing document, name mismatch, expired ID, under-age, weird characters, text that tries to instruct the AI). Export as CSV. | `data/synthetic/applicants.csv` |
| **Member 4** | Target journey and architecture diagrams, based on Shubham's and Amarjeet's sketches. | `docs/diagrams/02-target-journey.png`, `03-architecture.png` |
| **Member 5** | **Manual test plan:** a table with columns test ID, scenario, input, expected result, actual result, pass/fail. Include normal path, at least 2 out-of-path cases, and AI tests (prompt injection, ambiguous input, wrong output). | `docs/test-plan.md` |

## Stage 3 — Build (~4 h) — tentative

| Who | Task |
|---|---|
| **Shubham** | API, data store, deterministic rules, automated tests, GitHub Actions CI and deploy. |
| **Amarjeet** | AI component: prompt, output schema, validation, mock mode, guardrails, evaluation script plus results. |
| **Member 3** | Load the synthetic data into the seed file. Run the manual test plan against each build and record the results. |
| **Member 4** | UI wording (labels, error messages, outcome messages in plain language). Check the UI on a phone and a laptop and report layout bugs. |
| **Member 5** | Fill in the README sections as features land. Grow the slides with screenshots. |

## Stage 4 — Test & Learn (45 min)

Everyone runs the test plan. Member 5 compiles `docs/test-summary.md` covering what worked, what failed, limitations and lessons, plus the AI test results.

## Stage 5 — Present & Defend

Each person presents and explains **their own** part. Assessors will question individuals, so know your files.

---

## How to contribute without installing git (Members 3–5)

1. Sign in to **your own** GitHub account. Never use someone else's, because each member's commits must show their own name.
2. Open the repo: https://github.com/shubham-alyan24/HCL_HACKATHON
3. **To edit a file:** open it → click the ✏️ pencil → make your changes → **Commit changes…** → write a clear message (for example `Add 4 sources on onboarding drop-off`) → **Commit directly to the main branch**.
4. **To add a new file:** **Add file → Create new file**, and type the path, for example `docs/research-notes.md`.
5. **To add an image:** open the target folder (for example `docs/diagrams`) → **Add file → Upload files**.
6. Only edit **your own files** (see the tables above). That way we never overwrite each other.

## Git rules (Shubham and Amarjeet)

- Pull before you start: `git pull --rebase`. Commit small, push often.
- Code goes on short branches (`feat/ai-check`, `feat/api`) → pull request → the other person reviews → merge. PRs are evidence of review.
- **Never** run `git push --force` on `main`.

### Tag commands

```bash
# end of Stage 1 / Stage 2
git tag -a stage1-complete -m "Stage 1 complete" && git push origin stage1-complete
git tag -a stage2-complete -m "Stage 2 complete" && git push origin stage2-complete

# final submission (move it later with -f if needed)
git tag -a hackathon-final -m "final submission" && git push origin hackathon-final
git tag -a -f hackathon-final -m "final submission" && git push -f origin hackathon-final
```
