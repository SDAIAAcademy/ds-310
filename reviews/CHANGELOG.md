# Changes

## 2027.5.0 (2026-12-22)

The time limits for data sharing are corrected, and the capstone review promises only what the course holds.

- Data sharing: the national policy allows up to 10 working days to decide, 5 after approval to complete the agreement or the controls, and 10 more to share the data: 25 in all, not 15. Changed in Lab 1.4 and its data, the slides `inventory-days` and `sharing-timeframe` (day 1) and the plan table (day 2), the capstone inventory, and practice questions `q-feasible-01` and `q-feasible-04`. The causal answer promised on `phase-two` (day 1) moves from about a month to about six weeks. No decision changes: the road-works data still arrive too late, and the correct options are the same.
- The notes of `sharing-timeframe` follow the policy on longer periods: the office may set them when a request needs unusual effort, and it tells the requester and gives the reason. They also say that a refusal has a written reason and that a completed request is decided again within five days.
- Capstone review: everyone reviews the same supplied analysis, and it is public. No version of one's own is promised. The marks go to the evidence, the ranking and the defence, not to the bare list of flaws. The points are unchanged. Changed in the README, the capstone README, `own-variant` (day 3 and capstone day) and Lab 3.2.
- Repository: the published lab outputs in `labs/out/` and one file in `labs/solutions/` that no lab reads are removed. `labs/out/` is now ignored, and the data script writes only the data.
- No slide id, checkpoint key or outcome changed.

## 2027.4.0 (2026-12-20)

The course now promises only what it holds.

- Assessment: the supervised framing check is no longer promised, because the course holds no requests for it. Its 20% is shared between the other two parts: the framing card, plan and review notes count for 60% and the live defence for 40%. Passing stays at 70% overall and at least 60% on the live defence. Changed in the README, the capstone brief, `agenda` and `weights` (capstone day).
- Capstone day: the slide `framing-check` is removed. Its 40 minutes go to finishing the repositories.
- Pre-work: the README and the format line promised guided pre-work that the course does not hold. They now give a short revision list before Day 1.
- AI policy: AI stays off in Lab 1.1 and in the live defence.
- No other slide id, checkpoint key, outcome, practice question, data file or lab code changed.

## 2027.3.1 (2026-12-20)

- Fixed: `rank-rule` (day 3) ranks the dropped join above the chart axis, as `ranked-notes` and the check of Lab 3.4 do.
- Fixed: the notes of `consequence-defined` (day 3) no longer say that no flaw changes the printed number; the dropped join does (3.4 times, 3.6 without it).
- Fixed: "the renewal order reverses" now says that cast iron moves from last to first: `selection-note`, `ranking-reverses`, `ranked-notes`, `check-notes` (day 3), Labs 3.3 and 3.4.
- Fixed: `estimated-bills` (day 2), the billing briefing, the engineer's answer and Labs 1.1 and 2.1 say that the case data leave out the catch-up at the next actual read.
- Fixed: `capstone-brief` (day 3) and `the-brief` (capstone) give the doubled backlog as the municipality's claim.
- Fixed: the notes of `plan-rubric` (day 2) give the capstone plan 20 of the rubric's 100 points, not a fifth of the grade.
- Fixed: Lab 2.4 says nine months, not a year, for months 1 to 9; Lab 3.1 no longer says that districts differ in their number of accounts.
- Fixed: the notes of `own-variant` (day 3), the labs' README and `prepare_data.py` say where the key of the practice variants is.
- Checkpoint `check-checklist` (day 3) and practice questions `q-threats-03`, `q-checklist-01` and `q-plan-02`: clearer wording; the answers are unchanged.

## 2027.3.0 (2026-12-20)

- Pacing: content slides now reveal in presses, and the speaker notes follow the presses. Each new term is marked where it is introduced.
- Added: `course-map` and `course-assumes` (day 1), the course map and one opening recap.
- Moved: `clean-answer` (day 3) comes straight after `seven-kinds`, before the consequences are measured.
- Changed: wording tightened on most content slides of days 1 to 3; headings are a mix of questions and statements.
- Fixed: the heading of `inventory-days` (day 1) said two datasets arrive in time; three are ready by day 6, and billing reads are left out because the question does not need them.
- Fixed: the notes of `ranked-notes` (day 3) now match the key of Lab 3.4: three critical, three major, two minor.
- Fixed: `outcome-arrives-late` (day 2) shows the contract decision (day 28) before the day the outcome is known (day 30).
- Fixed: `sharing-timeframe` (day 1) says that the 10 and 5 business days are upper limits; `variant-zero` (day 3) says that 3.4 times is the figure the notebook prints.
- Fixed: `ask-the-engineer` (day 2) states the three-day repair target before using it; `check-data-made` (day 2) says that recorded leaks more than triple.
- Fixed: the notes of `check-consequence` (day 3) name variant 36, which holds the four flaws of the question.
- Practice question `q-framing-01`: option A uses plain words; the answer is unchanged.
- Capstone: the closing slide names DS-307 and DS-407 as the next courses.

## 2027.2.1 (2026-12-15)

- Notes: `outcome-or-proxy` (day 2, session 2) recalls DS-207, which checks a proxy label by group at equal need, and says what this session asks instead.

## 2027.2.0 (2026-12-14)

- Prerequisites: AE-201 Machine Learning Foundations and Model Evaluation replaces DS-204; DS-205 stays; DS-303 added, whose difference in differences the plans and Labs 1.1 and 2.3 use (recapped on `plan-method`).
- Changed: day 2, session 2 is now "Proxies and the outcome that matters". A proxy earns its place by tracking the
  outcome in past data, the link breaks under a target, the outcome arrives late, and the card names the proxy, its
  check and a guardrail: `outcome-or-proxy`, `proxy-earns-place`, `outcome-arrives-late`, `card-names-proxy`, a new
  `check-proxies`; `repair-time-gamed`, `fcr-gamed` and `guardrails` use the 30-day outcome. The metric-tree slides
  were removed (metric trees are DS-307's).
- Changed: Lab 2.2 is now "Does the proxy track the outcome?" (`D2_2_proxy_and_outcome.ipynb`), on the contact and
  repair records, with the draft card `labs/data/card_2_2.json` and the reference `labs/data/reference/proxy.json`.
- Changed: day 2, session 3 is titled "Analysis plans for observational questions"; `fixed-before` is the one recall
  of DS-205 pre-registration.
- Changed: day 2, session 4 names survivorship under selection and points to day 3.
- Replaced: day 3, session 3 is now "Survivorship and selection traps": `received-claim`,
  `who-is-missing`, `rebuild-cohort`, `ranking-reverses`, `selection-family`, `questions-to-ask`, `selection-note`,
  `check-selection`. Lab 3.3 is now "The mains that left the register" (`D3_3_selection_traps.ipynb`), with the mains
  register, the replacement log and four received claims in `labs/data/review/`. The session on assistant-generated
  analysis, its lab and its data were removed (that topic is DS-206's).
- Changed: Lab 3.4's notes N3, N6 and N7 are about the mains analysis; N7 is critical, so three notes come first.
- Outcomes: LO2 and LO5 re-worded for the proxy check and the selection trap.
- Removed: the names of the capstone's sponsor and section head; both are roles now. The capstone's analysis is a
  colleague's.
- Day 1: on-slide text shortened (detail moved to the notes); the recall cites AE-201 and DS-308 by topic.
- Practice questions: 16 exam-style questions added (`q-framing-05`, `q-types-04`, `q-interview-04`, `q-feasible-04`,
  `q-datamade-04`, `q-proxy-06`, `q-proxy-07`, `q-plan-04`, `q-threats-04`, `q-checklist-04`, `q-flaws-04`,
  `q-select-01` to `q-select-03`, `q-notes-04`, `q-notes-05`); `q-assistant-01` to `q-assistant-03` removed;
  `q-proxy-04` moved to the water balance; `q-notes-02` re-worded.
- Sources: Fleming and DeMets (1996), Hernán, Hernández-Díaz and Robins (2004), Mangel and Samaniego (1984).
- Changed: the case organisations are described, not named: "a fictional water utility (the case organisation)", then
  "the utility"; the capstone's "a municipality", then "the municipality"; the roads office in lower case. The six
  districts are coded District D1 to District D6, and the repairs export's second spelling is `District-D2`. The
  helper module is `labs/water.py` (`WATER_QUICK`, `WATER_PARTICIPANT`); the case slide of day 1 is `utility-case`.
  The data were regenerated with seed 310: only these strings changed.
- Review fixes: `plan-method` is labelled a recap of DS-303 (difference in differences), `regression-to-mean`
  a recall of DS-205 and `classification-levels` a recall of FN-106. Day 3 table and code slides gain a one-line
  reading each, for second-language readers (1,939 words on slides without tables and code, was 1,738).
  `q-proxy-04` says why each wrong option is a real loss. `good-guardrail` points to the guardrail of DS-307's
  metric trees.
