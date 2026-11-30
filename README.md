# EMG Robot Arm

> **Starting point, 30 Nov 2026.** Claude drafted this README. Aden edits and owns it.

A 3D-printed, 4-axis desk robot arm and gripper controlled by surface EMG from the operator's own forearm and upper-arm muscles. It is built and documented the way a medical device company documents a product: user needs, numbered requirements, an ISO 14971-style risk file, verification tests traced to requirements, and a design history.

## Goal (version 1.0, target 31 March 2027)

- 4-axis printed arm (base rotation, shoulder, elbow, gripper) on a desk stand.
- Two surface EMG channels on MyoWare 2.0 sensors. My own 2-channel amplifier board is v1.1 (April to June 2027), see D-010.
  - Forearm flexors open and close the gripper.
  - A second muscle group drives the selected joint, with speed proportional to effort.
  - A co-contraction (both channels at once) switches which joint is selected.
- Safety behaviour that can be demonstrated: hardware emergency stop on servo power, lost-signal timeout, joint limits, rate limits, and a grip force limit.
- Every requirement verified by a written test, and a 2 to 3 minute demo video.

## Scope: what this is NOT

**This is a desk demonstrator. It is not a prosthesis, it is not a medical device, and it is never worn or used as one.**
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

## Roadmap (revised 30 Nov 2026, see D-010)

Pulled forward from June to 31 March 2027 at about 15 h/week Dec to Feb and about 8 h/week in March. The custom EMG board moved to v1.1. Each phase still ends with a gate, and the R/H/T IDs are unchanged.

| Dates | Work | Gate |
| --- | --- | --- |
| 30 Nov to 6 Dec | Phase 0: prior art, requirements v0.1, block diagram. Order channel 1 sensing parts, 2 ESP32s, and 1 servo this week. Order the gripper's power parts (bus adapter, 6 V NiMH pack, charger, breaker, e-stop; D-012) by 10 Dec, before the 21 Dec Australia Post interstate cut-off. Order the second channel and remaining 3 servos in the first days of January | Requirements v0.1 and block diagram committed |
| 7 Dec to 10 Jan | Phase 1: clean EMG signal on channel 1 (start on the Analog Discovery 2 before the ESP32 arrives), calibration. Gripper and arm CAD (geometry, torque calcs) run in parallel. Christmas week is light | T-01, T-02 on channel 1 |
| 11 to 31 Jan | Phase 2: EMG gripper. E-stop and battery fuse wired **before the first powered servo test with electrodes on** (D-011). Second channel added and checked | T-04, T-09, T-10 (gripper demo, first public post); T-01, T-02 on channel 2 |
| 1 to 28 Feb | Phases 3 and 4 merged: arm assembly, proportional control, mode switch, lost-signal, watchdog, stall, joint limits | T-05, T-06, T-07, T-11, T-13, T-14 |
| 1 to 14 Mar | Phase 5a: full test plan on 3 users, before the move to Melbourne | T-03, T-08, T-12, traceability matrix complete |
| 15 to 31 Mar | Phase 5b: move; demo video, write-up, risk file closed (laptop-only work) | v1.0 done: every requirement has a passing test or written justification |
| Apr to Jun | v1.1: own 2-channel EMG amplifier board (KiCad, fab, assembly), compared with MyoWare on T-01 and T-02 | Board isolation review before it touches a person |

**Safety note:** the Analog Discovery 2 counts as equipment connected to the person. While electrodes are on, the laptop it plugs into runs on battery, unplugged from its charger (R-11, H-04).

**Fallback:** if T-01/T-02 have not passed on channel 1 by 17 January, v1.0 drops to gripper plus one joint (the full arm moves to v1.1), and that gets its own decision-log entry.

## Status

Phase 0 (prep and research), started 30 Nov 2026. Gate: requirements v0.1 and the block diagram committed. Nothing is built or tested yet.

## Licence

To be decided (suggest MIT for code and CC BY 4.0 for docs and CAD).
