# EMG Forearm and Hand

> **Starting point, 30 Nov 2026.** Claude drafted this README. Aden edits and owns it.

A 3D-printed forearm and hand on a desk stand, controlled by surface EMG from the operator's own forearm muscles. Version 1.0 is a complete product in its own right and the first stage of the end goal: a dexterous tendon-driven hand with smooth, proportional control of individual fingers (v2). It is built and documented the way a medical device company documents a product: user needs, numbered requirements, an ISO 14971-style risk file, verification tests traced to requirements, and a design history.

## Goal (version 1.0, target 31 March 2027)

- Printed forearm on a desk stand with wrist rotation and a tendon-driven hand with a servo per finger: 6 bus servos with load feedback (5 fingers and the wrist). See D-013.
- Two surface EMG channels on MyoWare 2.0 sensors.
  - Forearm flexors close the hand and extensors open it, with speed proportional to effort.
  - A co-contraction (both channels at once) switches between grip and wrist modes and cycles grip presets that use individual fingers (at least full grip, pinch and point).
  - A vibration motor buzzes when the hand touches something (contact detected from servo load).
- Grips, turns and releases everyday objects: hold a cup, turn the wrist to pour, release on command.
- Safety behaviour that can be demonstrated: hardware emergency stop on servo power, lost-signal timeout, range and rate limits, and a force limit on every finger group.
- Runs from its own batteries, with a guided calibration, a sensor armband and a live view on the laptop.
- Every requirement verified by a written test, and a 2 to 3 minute demo video.

## End goal (v2, estimate second half of 2027)

The same per-finger hand, driven by about 8 EMG channels from my own biopotential board (v1.1), and a model that predicts finger positions rather than picking from fixed grips, with EMG-to-motion latency under 150 ms. Rule for every decision: v1 may not compromise v2 (D-013).

## Scope: what this is NOT

**This is a desk demonstrator. The hand sits on a desk stand. It is not a prosthesis, it is not a medical device, and it is never worn or used as one (D-001).**
The medical-device-style documentation is here to practise the engineering process (requirements, risk management, verification), not to claim clinical use. Nobody should rely on it to assist a person with a disability or for any therapeutic purpose.

For safety, everything connected to the person runs from batteries only (or a laptop unplugged from its charger). It is never connected to mains. See `docs/04-risk-management.xlsx`, hazard H-04.

## Repository layout

| Folder | Contents |
| --- | --- |
| `firmware/` | ESP32-S3 code (EMG sampling, calibration, control state machine, servo bus, safety logic) |
| `analysis/` | Python scripts and notebooks for EMG data: filtering, envelopes, test analysis |
| `cad/` | SolidWorks / Fusion 360 source files and STL exports |
| `docs/` | Design history file (see below) |
| `purchasing/` | Parts lists and order records |

## Design history file (`docs/`)

| File | What it holds | Status |
| --- | --- | --- |
| `01-user-needs-and-requirements.xlsx` | User needs, requirements R-01..R-13, traceability matrix | v0.1 draft |
| `02-prior-art.md` | Notes on six example projects | Started |
| `03-architecture.md` | Block diagram and interface list | v0.1 draft |
| `04-risk-management.xlsx` | Hazard table H-01..H-07 | v0.1 draft |
| `05-design/` | CAD exports, drawings, wiring, calculations | Empty |
| `06-verification/` | One folder per test: procedure, raw data, script, report | Empty |
| `07-decision-log.md` | Dated design decisions and why | Started |
| `08-lab-notebook.md` | One entry per work session, including what failed | Started |

## Roadmap (revised 2 Dec 2026, see D-010 and D-013)

v1.0 by 31 March 2027 at about 15 h/week Dec to Feb and about 8 h/week in March. Each phase ends with a gate; the R/H/T IDs are unchanged (their wording now refers to the hand and wrist).

| Dates | Work | Gate |
| --- | --- | --- |
| 30 Nov to 6 Dec | Phase 0: prior art, requirements v0.1, block diagram. Order channel 1 sensing parts, the ESP32 and servo 1 this week (ordered 2 Dec; servo 1 as its own Core order so its lead time holds nothing else up). Order the power parts (bus adapter, 6 V NiMH pack, charger, breaker, e-stop; D-012) by about 14 Dec, before the 21 Dec Australia Post interstate cut-off | Requirements v0.1 and block diagram committed |
| 7 to 20 Dec | Phase 0.5 (new, beside Phase 1): run public multi-channel finger EMG datasets through Python to see how accuracy grows with channel count | v2 channel count chosen |
| 7 Dec to 10 Jan | Phase 1: clean EMG signal on channel 1 (on the Analog Discovery 2 before the ESP32 arrives), calibration. Forearm, tendon and hand CAD in parallel, checked with Feetech's servo model. First: a servo-layout sketch (do 6 STS3215 fit?) and a printed finger-joint test (print-in-place trimmed double cone at 2 to 3 clearances vs a separate filament or steel pin, pulled with a tendon until it fails; result in the lab notebook). Christmas week is light | T-01, T-02 on channel 1 |
| 11 to 31 Jan | Phase 2: EMG hand open and close. E-stop and battery fuse wired **before the first powered servo test with electrodes on** (D-011). Second channel and the other 5 servos added | T-04, T-09, T-10 (grip demo, first public post); T-01, T-02 on channel 2 |
| 1 to 28 Feb | Phases 3 and 4: wrist rotation, grip cycling, haptic buzz, lost-signal, watchdog, stall, range limits; stand, enclosure, armband, own battery | T-05, T-06, T-07, T-11, T-13, T-14 |
| 1 to 14 Mar | Phase 5a: full test plan on 3 users, before the move to Melbourne | T-03, T-08, T-12, traceability matrix complete |
| 15 to 31 Mar | Phase 5b: move; live view, demo video, write-up, risk file closed | v1.0 done: every requirement has a passing test or written justification |
| Apr to Jun | v1.1: own 8-channel biopotential board (the v2 front end), compared with MyoWare on T-01 and T-02. Record EMG with camera finger labels for v2 training | Board isolation review before it touches a person |
| Jul to Dec (estimate) | v2: same hand, 8 EMG channels, finger-position model on the ESP32 | Finger accuracy and latency targets set in Phase 0.5 |

**Safety note:** the Analog Discovery 2 counts as equipment connected to the person. While electrodes are on, the laptop it plugs into runs on battery, unplugged from its charger (R-11, H-04).

**Fallback:** if T-01/T-02 have not passed on channel 1 by 17 January, v1.0 drops to hand open and close only (wrist rotation and grip presets move to v1.1), and that gets its own decision-log entry.

## Status

Phase 0 (prep and research), started 30 Nov 2026. Gate: requirements v0.1 and the block diagram committed. Nothing is built or tested yet.

## Licence

To be decided (suggest MIT for code and CC BY 4.0 for docs and CAD).
