# EMG Robot Arm

> **Starting point, 30 Nov 2026.** Claude drafted this README. Aden edits and owns it.

A 3D-printed, 4-axis desk robot arm and gripper controlled by surface EMG from the operator's own forearm and upper-arm muscles. It is built and documented the way a medical device company documents a product: user needs, numbered requirements, an ISO 14971-style risk file, verification tests traced to requirements, and a design history.

## Goal (version 1.0, target June 2027)

- 4-axis printed arm (base rotation, shoulder, elbow, gripper) on a desk stand.
- Two surface EMG channels (MyoWare 2.0 to start, then my own 2-channel amplifier board).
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

## Status

Phase 0 (prep and research), started 30 Nov 2026. Gate: requirements v0.1 and the block diagram committed.

## Licence

To be decided (suggest MIT for code and CC BY 4.0 for docs and CAD).
