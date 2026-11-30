# Team plan: Team DeadLock

**This is the single source of truth for who does what.** Shubham updates it at the start of each phase.

- **Shubham** and **Amarjeet** own the large tasks.
- **Guruveer**, **Himanshu** and **Deepak** own small, self-contained tasks that don't need paid AI tools.
- If you use a free AI chat for wording help, paste in [`AGENTS.md`](../AGENTS.md) first, and never paste real personal data.

**Project:** *OnboardCheck*, merchant onboarding checks for Payvora, a fictional payments provider.

## The 5 phases

The phases follow the hackathon checkpoints. **Each phase can contain several commits**: the build phase especially should be lots of small commits, not one big one.

| Phase | Stage | Time (adjust to the organisers' clock) | What gets committed | Ends with |
|---|---|---|---|---|
| **1** | Discover & Frame | 0:30–1:15 | Research notes, current-journey diagram, presentation outline, `docs/01-problem-framing.md` | Tag `stage1-complete` + commit link sent to organisers |
| **2** | Design | 1:15–1:45 | `docs/02-design.md`, `docs/spec.md`, `docs/ai-design.md`, diagrams, test plan, sample data | Tag `stage2-complete` + commit link sent to organisers |
| **3** | Build | 1:45–4:00 | Small commits: setup → rules → AI service → pipeline → UI. **First full working version by 3:15.** | First working version demoable |
| **4** | Test & Learn | 4:00–4:30 | Test results, AI evaluation results, `docs/test-summary.md` | Known limitations written |
| **5** | Present | 4:30–5:00 | Final README | Tag `hackathon-final` pushed before the cutoff |

---

## Phase 1: Discover & Frame (now → finish by 1:15)

**Goal:** agree on the problem, back it with real sources, and commit `docs/01-problem-framing.md` with the tag `stage1-complete`.

### Guruveer: find evidence (deadline 1:00)

Use Google. Prefer official sites: `gst.gov.in`, `cbic-gst.gov.in`, `incometax.gov.in`, `rbi.org.in`, `npci.org.in`. Find:

1. The **GSTIN structure** (15 characters, state code, PAN inside, check digit).
2. What the **4th character of a PAN** means (P, F, C, and so on).
3. The **IFSC format** (11 characters, 5th character is 0).
4. **Who must register for GST**, and the turnover limit below which it isn't required.
5. One or two sources on **bank-account or payout fraud, or "mule accounts"**, in India.
6. One source on **onboarding delays or application drop-off** (any industry report or article).

For each one, write down: the link, **the exact sentence copied from the page**, and which item number it supports. If you can't find one, write "not found". **Never write something the page doesn't actually say.**

**Commit:** on GitHub, **Add file → Create new file**, name it `docs/research-notes.md`, paste your notes, and use the commit message `Add Stage 1 research sources`.

### Himanshu: current journey diagram (deadline 1:00)

At [app.diagrams.net](https://app.diagrams.net), draw **today's manual process** (our assumption) in 3 lanes: **Merchant | Reviewer | Systems**.

1. Merchant fills in a form and emails PDFs.
2. Reviewer opens each PDF.
3. Reviewer compares fields by hand: GSTIN, PAN, bank account name.
4. Reviewer emails the merchant about missing or wrong items.
5. Merchant resends. Draw an arrow back to step 2 (the loop).
6. Reviewer approves.
7. Account set up and merchant told.

Mark in **red**: step 3 ("slow, error-prone"), the 4 → 5 loop ("days lost"), and a note saying "mismatch can slip through". Title it **"Current journey (assumed)"**.

**Commit:** export it as PNG, then on GitHub open `docs/diagrams` → **Add file → Upload files**. Upload both `01-current-journey.png` and the editable `01-current-journey.drawio` (File → Save as). Commit message: `Add current onboarding journey diagram`.

### Deepak: presentation outline (deadline 1:00)

Create `docs/presentation-outline.md` with one line per slide:

1. Problem we chose and why
2. Parked problems and next steps
3. What we knew, researched, assumed, and still need to check
4. Alternatives we considered
5. What we built and how it works
6. Tools we used
7. How we tested and what we learned
8. AI inside the product: what it decides vs recommends, checks, human review, results
9. How AI helped us build it
10. Limitations and next steps
11. How it would run in a real organisation
12. Demo script

For each slide, add **who presents it** (everyone presents their own part). Then create the matching Google Slides deck with these titles and share the link in the group.

**Commit message:** `Add presentation outline`.

### Amarjeet: AI setup and review (deadline 1:00)

1. Create a Groq account and an API key. **Keep the key secret**: never paste it in chat or in the repo.
2. In the Groq console, check that `openai/gpt-oss-120b` is available, and pick a vision-capable model for scanned PDFs. Send the **model IDs** (not the key) to Shubham.
3. Review the "Where AI may add value" section of the framing draft (Shubham will share it) and send comments.
4. Get ready for Phase 2: you own `docs/ai-design.md`.

### Shubham: lead and commit (deadline 1:15)

1. Check that all 4 teammates have accepted the collaborator invite.
2. Run a **10-minute team vote** on the candidate scores in the framing draft.
3. Once Guruveer's sources are in: `git pull`, move the confirmed claims to **[Researched]**, fill in the Sources table, then commit the framing doc and this plan.
4. Tag `stage1-complete`, push the tag, and **send the commit link to the organisers**.

---

## Phases 2–5 (details are added at the start of each phase)

| Who | Phase 2: Design | Phase 3: Build | Phase 4: Test | Phase 5: Present |
|---|---|---|---|---|
| **Shubham** | `02-design.md`, `spec.md`, architecture | Rules, API, pipeline, web app, CI/CD | Fix bugs | README final, `hackathon-final` tag |
| **Amarjeet** | `docs/ai-design.md` (AI design note) | AI service, prompts, hidden-text detector, sample generator, evaluation | Evaluation results, AI tests | Rehearse |
| **Guruveer** | `samples/merchants.csv` (fictional merchants) | `eval/datasets/name_pairs.csv` (~30 name pairs) | Run the manual tests, record the results | Rehearse |
| **Himanshu** | Target journey and architecture diagrams | UI wording review, phone and laptop checks (`docs/ui-review.md` with screenshots) | Retest the UI | Rehearse |
| **Deepak** | `docs/test-plan.md` | Fill in README sections | `docs/test-summary.md` | Final slides |

---

## How to contribute without installing git (Guruveer, Himanshu, Deepak)

1. Sign in to **your own** GitHub account. Each member's commits must show their own name.
2. Open the repo: https://github.com/shubham-alyan24/HCL_HACKATHON
3. **To edit a file:** open it → click ✏️ → make your changes → **Commit changes…** → write a clear message → **Commit directly to the `main` branch**.
4. **To add a new file:** **Add file → Create new file**, and type the full path, for example `docs/research-notes.md`.
5. **To add images:** open the folder → **Add file → Upload files**.
6. Only touch **your own files**, so nobody overwrites anyone else.

## Git rules (Shubham and Amarjeet)

- Run `git pull --rebase` before you start and before every push. Commit small, push often.
- Code goes on short branches (`feat/ai-extract`, `feat/pipeline`) → pull request → the other person reviews → merge.
- **Never** force-push to `main`.

### Tag commands

```bash
git tag -a stage1-complete -m "Stage 1 complete" && git push origin stage1-complete
git tag -a stage2-complete -m "Stage 2 complete" && git push origin stage2-complete
git tag -a hackathon-final -m "final submission" && git push origin hackathon-final
# Move the final tag later if needed:
git tag -a -f hackathon-final -m "final submission" && git push -f origin hackathon-final
```
