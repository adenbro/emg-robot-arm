# 08 Lab notebook

> **Starting point, drafted by Claude on 30 Nov 2026.** Aden edits and owns it. Write one short entry per session, including what failed. Keep it honest and dated; don't tidy old entries.

Template:

```
## YYYY-MM-DD  (hours)
Goal:
Did:
Result / data: (file paths, commit hash, photos)
What failed or surprised me:
Next:
```

---

## 2026-11-30  (planning)
Goal: Kick off Phase 0 (prep and research).
Did:
- Wrote the full project plan (scope, requirements R-01..R-13, hazards H-01..H-07, tests T-01..T-14, 6-phase build plan).
- Set up the repository scaffold: `/firmware`, `/analysis`, `/cad`, `/docs`, README with goal and "not a prosthesis" scope.
- Started requirements/traceability and risk spreadsheets (v0.1, targets copied from the plan, not yet made my own).
- Drafted architecture block diagram v0.1 in `03-architecture.md`.
- Recorded first decisions D-001..D-009 in the decision log.
Result / data: initial commit.
What failed or surprised me: (fill in)
Next:
- Read the Sorbonne hand and Winter Soldier repos properly and rewrite the prior-art drafts in my own words.
- Edit requirement targets so they're mine; record any changes in the decision log.
- Order MyoWare, electrodes, ESP32-S3 (see `purchasing/first-order.md`).
- Run `analysis/emg_starter.py` on the public dataset and note what the envelope looks like.

## 2026-11-30  (planning, timeline)
Goal: Decide whether v1.0 can finish earlier than June.
Did: Compared three compressed schedules and chose the one finishing 31 March 2027 (D-010). Moved the e-stop and fuse wiring to before the first powered servo test (D-011). Updated the README roadmap and the purchasing list.
Result / data: README roadmap, D-010, D-011.
What failed or surprised me: (fill in)
Next: Place both orders this week (sensors + ESP32, then servos + power + e-stop).
