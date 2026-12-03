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

## 2026-11-30  (end of day status, drafted by Claude)
Where things stand:
- Repo scaffold done: requirements/trace and risk spreadsheets, prior-art drafts (2 of 6), architecture, decision log D-001..D-012, `analysis/emg_starter.py`.
- Timeline merged (PR #1): v1.0 by 31 Mar 2027, gripper demo by 31 Jan, own EMG board in v1.1.
- Parts: compatibility checked against manufacturer docs (`purchasing/compatibility-check.md`). Sensing + soldering orders to be placed 1 Dec. Two things to remember: run the Arduino Shield's sensors at 3.3 V (ESP32 3V3 to the shield's 5V pin until the iron arrives, check the ring reads ~3.3 V), and get a USB-C to Micro-B data cable if the DevKit has Micro-USB. Arduino Shield backordered to ~16 Dec.
- Power/servo order due ~10 Dec (reminder set). Bench-check the Waveshare board at 6 V before any servo connects (D-012).
Next (no parts needed): run the starter script, draw the block diagram in draw.io, rewrite prior art in my own words, go through the spreadsheet review notes, start gripper CAD.

## 2026-12-02  AD2 bench check
Goal: confirm the Analog Discovery 2 works before buying parts.
Did: Installed WaveForms 3.25.1 (arm64) on the MacBook. Looped W1 to scope 1+ (and 1- to ground) with a male-to-male jumper, then repeated on channel 2 (2+/2-). Measured V+ and V- supplies with a multimeter.
Result / data: Both scope channels showed a clean 1 kHz, 1 V amplitude sine wave. Supplies read 3.31 V and -3.31 V at 3.3 V setting. AD2 runs on USB bus power only.
What failed or surprised me: Wavegen needs its Enable box ticked before Run, or the scope shows a flat line. Flywire colours on my set do not match Digilent's standard, so identify pins by position on the case labels.
Next: Place the sensing and soldering orders; run `analysis/emg_starter.py`; draw the block diagram.

## 2026-12-02  (planning: forearm and hand)
Goal: Decide what v1.0 and v2 are.
Did: Compared the 4-axis desk arm with a forearm and hand. Chose the forearm and hand (D-013): v1.0 = wrist rotation and a tendon hand with a servo per finger (6 STS3215) on a desk stand; v2 = the same hand with about 8 EMG channels and a finger model. Looked at MG996R for size: same size class as the STS3215, no feedback, so kept the STS3215. Benchmark for v1.0's control scheme: the PSYONIC Ability Hand (MKBHD review). Reworded requirements, tests and hazards for the hand; IDs unchanged.
Result / data: D-013, README goal and roadmap, architecture v0.2, plan doc "EMG Forearm and Hand: v1 to v2 Plan".
What failed or surprised me: I had pictured a forearm and hand all along; the written plan said desk arm. Check the picture in my head against the plan earlier next time.
Next: Phase 0.5 finger study on public data; forearm CAD with the servo STEP model; power order by 14 Dec.
