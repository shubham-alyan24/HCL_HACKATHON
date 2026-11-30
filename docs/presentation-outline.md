# Presentation outline — OnboardCheck (Team DeadLock)

> Project: **OnboardCheck** — merchant onboarding checks for Payvora (fictional payments provider).  
> Each slide is presented by the team member(s) who own that part of the work.  
> Google Slides deck: _TBD — add link once created and shared in the group._

1. **Problem we chose and why** — **Presenter: Shubham** (Lead; covers the selected merchant onboarding problem and Stage 1 framing)
2. **Parked problems and next steps** — **Presenter: Shubham** (Covers candidate problems we parked during Stage 1 voting and what comes next)
3. **What we knew, researched, assumed, and still need to check** — **Presenter: Guruveer** (Covers Stage 1 official sources on GSTIN/PAN/IFSC/GST/fraud/drop-off, assumptions, and open checks)
4. **Alternatives we considered** — **Presenter: Shubham** (Covers design alternatives and trade-offs from `docs/02-design.md`)
5. **What we built and how it works** — **Presenters: Himanshu & Shubham** (Himanshu walks through the target journey and architecture diagrams; Shubham covers the rules engine, API, pipeline, and data store)
6. **Tools we used** — **Presenter: Deepak** (Covers the technology stack, diagramming, testing, and CI/CD tools)
7. **How we tested and what we learned** — **Presenters: Deepak & Guruveer** (Deepak covers the test plan and test summary; Guruveer covers manual tests and name-pair dataset results)
8. **AI inside the product: what it decides vs recommends, checks, human review, results** — **Presenter: Amarjeet** (Covers advisory AI vs deterministic rules, schema validation, prompt-injection checks, human override, and evaluation results)
9. **How AI helped us build it** — **Presenters: Shubham & Amarjeet** (Covers `AGENTS.md` guardrails, `docs/ai-assisted-engineering.md` log, verification steps, and what went wrong)
10. **Limitations and next steps** — **Presenter: Deepak** (Covers known limitations from Stage 4 testing, mocked components, and next steps)
11. **How it would run in a real organisation** — **Presenter: Guruveer** (Covers real-world Payvora compliance workflow, live verification APIs, and operational governance)
12. **Demo script** — **Presenter: Himanshu** (Live end-to-end UI walkthrough covering happy path, mismatch/human review, and fallback handling)
