# 07 Decision log

> **Starting point, drafted by Claude on 30 Nov 2026.** Aden edits and owns it. Entries below are taken from the project plan; reword them in your own voice and add the "why" where it is thin.

One entry per significant decision. Never edit an old entry to change the decision: add a new entry that supersedes it and link back. That history is the point.

Format:

```
## D-NNN  YYYY-MM-DD  Short title
Decision:
Options considered:
Why:
Consequences / what would make me revisit it:
Links: (requirements, hazards, commits, notebook entries)
```

---

## D-001  2026-11-30  Scope: desk demonstrator, not a prosthesis
Decision: v1.0 is a desk-mounted arm controlled by surface EMG. It is never worn and never presented as a prosthesis or medical device.
Options considered: wearable prosthetic hand; desk arm.
Why: A wearable device adds mechanical, comfort and safety problems I can't verify properly at home, and claiming clinical use would be dishonest. A desk arm lets me practise the full medtech process (requirements, risk, verification) on something I can actually finish by June 2027.
Revisit if: never for v1.0.
Links: README scope section, H-01..H-07.

## D-002  2026-11-30  v1.0 configuration: 4 axes, 2 EMG channels
Decision: Base rotation, shoulder, elbow, gripper. Channel 1 (forearm flexors) toggles the gripper; channel 2 drives the selected joint proportionally; co-contraction switches joint.
Options considered: 1 channel gripper only; 4+ channels with gesture classification (Winter Soldier style).
Why: Two channels plus a co-contraction mode switch is the simplest scheme that can control several joints, and it is the same trick many commercial myoelectric devices use. Classification is a stretch goal.
Revisit if: co-contraction detection fails T-06 on more than one user.
Links: R-01, R-03, R-04, R-05.

## D-003  2026-11-30  Sensor: MyoWare 2.0 first, own amplifier board later
Decision: Start with 1 to 2 MyoWare 2.0 sensors. Design a 2-channel EMG amplifier board in KiCad from March to May 2027 and compare it against the MyoWare using T-01 and T-02.
Why: MyoWare gets a clean signal quickly so the rest of the system isn't blocked. The own board is the main differentiator (biosignal acquisition is the core skill at neurotech companies), but if it slips the arm still finishes on the MyoWare.
Links: R-01, T-01, T-02.

## D-004  2026-11-30  Microcontroller: ESP32-S3
Decision: ESP32-S3 dev board as the only processor.
Why: Dual core, enough ADC channels, Bluetooth for a later phone dashboard, and both closest example projects use it so there's reference code.
Watch out for: ESP32 ADC non-linearity and noise; characterise it in Phase 1 (or plan an external ADC on the own board).

## D-005  2026-11-30  Actuators: serial bus servos with load feedback (Feetech STS3215)
Decision: STS3215 bus servos (as used by SO-101), not hobby PWM servos.
Options considered: MG996R + PCA9685 (about half the cost, no feedback, would need an FSR for grip force).
Why: Position and load feedback let me measure grip force and detect stalls, which directly supports R-08, R-13 and H-06.

## D-006  2026-11-30  Power: battery only, hardware e-stop on servo power
Decision: Everything is battery powered; the laptop is unplugged from its charger whenever electrodes are on. A latching e-stop cuts servo power in hardware, independent of the ESP32. Separate rails for logic/EMG and servos.
Why: Isolation from mains is the control for H-04 (shock). A hardware e-stop means a frozen program can't keep the arm moving (H-07). Separate rails keep servo noise out of the EMG (lesson from the Sorbonne project).
Links: R-09, R-11, H-04, H-07.

## D-007  2026-11-30  Documentation: ISO 14971-style design history file
Decision: Keep user needs UN-1..5, requirements R-01..R-13, hazards H-01..H-07 and tests T-01..T-14 in a traceability matrix, with the design history in `/docs`.
Why: This is the structure every medtech interviewer recognises, and almost no hobby EMG project has it.

## D-008  2026-11-30  Post-v1.0: vision vs EMG control comparison
Decision: After v1.0, add MediaPipe Hands camera control and run the same tests for both methods.
Why: A measured comparison reads like a small study rather than a hobby build. Not started until v1.0 passes its tests.

## D-009  2026-11-30  Timeline
Decision: EMG gripper demo by end of February 2027 (March checkpoint); v1.0 finished and filmed by June 2027. About 8 to 10 hours per week.
