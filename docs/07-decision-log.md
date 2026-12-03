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

## D-010  2026-11-30  Timeline pulled forward to 31 March 2027; own EMG board moves to v1.1
Decision: v1.0 (full 4-axis arm, 2 MyoWare channels, all of R-01..R-13 and T-01..T-14, 3 test users) finished and filmed by 31 March 2027 instead of June. EMG gripper demo by 31 January instead of end of February. About 15 h/week Dec to Feb, about 8 h/week in March. The own 2-channel amplifier board moves out of v1.0 into v1.1 (April to June 2027). Parts are ordered earlier and in two stages to spread the cost: in the first week of December, channel 1 sensing, 2 ESP32s, and the gripper's actuator and power parts (1 servo, bus adapter, 6 V NiMH pack, charger, breaker, e-stop; D-012); in the first days of January, the second MyoWare channel and the remaining 3 servos. The original plan bought servos in February. Phase 1 starts on my Analog Discovery 2, so it doesn't wait for the ESP32. Supersedes D-009; changes the timing (not the intent) of D-003.
Options considered: (A) this; (B) 3-axis v1.0 by end of February at about 20 h/week, no schedule margin; (C) stay at 8 to 10 h/week, v1.0 = gripper plus 1 joint by 31 March.
Why: The June plan was about 270 hours. End of March leaves about 17 weeks, minus Christmas and the Geelong to Melbourne move. The custom board is the largest separable chunk (about 35 hours plus 2 to 3 weeks of fab and shipping, and I have no soldering setup yet), and the arm finishes on the MyoWare anyway. Dropping base rotation would save only about 6 to 10 hours. User testing is done 1 to 14 March, before the move.
Consequences / what would make me revisit it: No slack in Phase 1. If T-01/T-02 have not passed on channel 1 by 17 January, fall back to option C scope (gripper plus 1 joint for v1.0) and record a new entry. The servos for the arm must be ordered in early January; Core quoted a 1 to 2 week lead time on 30 Nov, so check stock on 2 January. The board is still the main differentiator: it lands by June, not in v1.0.
Links: D-003, D-009, README roadmap, purchasing/first-order.md, R-01, T-01, T-02.

## D-011  2026-11-30  E-stop and battery fuse wired before the first powered servo test
Decision: The hardware e-stop (R-09) and the battery fuse are wired into servo power before any servo is powered while electrodes are on a person. In the June plan this was Phase 4 (May); it is now Phase 2 (January), and T-10 is run on the gripper before the gripper demo.
Why: Compressing the schedule means the servos arrive before the EMG chain is proven. Wiring the e-stop first keeps the controls for H-07 (cannot stop) and H-06 (battery short) in place from the first powered test, instead of retrofitting them. No new hazard is added; this lowers risk.
Revisit if: never, for any version.
Links: R-09, R-11, H-06, H-07, T-10, D-006.

## D-012  2026-11-30  Servo power: 6 V NiMH pack, no buck converter
Decision: The servo rail runs from a 5-cell 6 V 2200 mAh NiMH pack (Pololu, from Core) through a 5 A resettable breaker and the latching e-stop, straight to the servo bus board. No buck converter. The ESP32 and EMG side run from laptop USB (laptop on battery) for now. Changes the "2S Li-ion pack + buck" in D-006 and the architecture; the battery-only rule (R-11) is unchanged.
Options considered: 2S Li-ion/LiPo (7.4 V nominal) plus a buck converter; 6 V NiMH direct.
Why: A full 2S Li-ion pack is 8.4 V, above the STS3215's 7.4 V maximum, so it needs a buck converter sized for stall current. A fresh 5-cell NiMH pack peaks around 7.2 V, inside the servo rating, so it connects directly: fewer parts, and a chemistry that is less likely to catch fire if shorted (H-06). Both chemistries need a hobby charger.
Consequences / what would make me revisit it: Servo torque is lower at 6 V (Core lists 6.5 kg·cm continuous at 6 V), so the Phase 3 torque calcs use 6 V figures. If a joint doesn't have enough torque, revisit with 2S + buck. A standalone demo (no laptop) would need a separate logic supply. The Waveshare bus board is rated 9 to 12.6 V on Core and its wiki; 6 V rests on Waveshare's "5 to 8.4 V can also be input" note and the SO-101 running 7.4 V STS3215s from a Waveshare board on 5 V. Before the first servo is connected, bench-check that the board powers up and talks over UART at 6 V (bench supply limited to 1 A, or the pack through the breaker), and measure its TX logic level with the AD2. If it fails, switch to a bus adapter rated for 6 V.
Links: D-006, R-09, R-11, H-04, H-06, IF-07, IF-08, T-10, T-14.

## D-013  2026-12-02  Forearm and hand instead of a desk arm; v1.0 is the first stage of a dexterous v2 hand
Decision: The project builds an EMG-controlled forearm and hand on a desk stand, not a 4-axis desk arm. v1.0 (31 March 2027): wrist rotation and a tendon hand with a servo per finger (6 STS3215 servos in the forearm: 5 fingers and the wrist; updated the same day, Aden wants per-finger control from v1.0), 2 MyoWare channels, proportional open and close, co-contraction switches between grip and wrist modes and cycles grip presets that use individual fingers (at least full grip, pinch and point), haptic contact buzz from servo load. v2 (estimate: second half of 2027): the same hand, about 8 EMG channels from the v1.1 board, and a model that predicts finger positions. Rule for every later decision: v1 may not compromise v2. Supersedes D-002 (configuration); D-001 (desk stand, never worn, not a prosthesis) is unchanged and applies to the hand.
Options considered: (A) forearm and hand (chosen); (B) desk arm sized to carry the v2 hand (12 V servos and a heavier power system, risk to 31 March); (C) desk arm for v1, separate hand for v2 (doubles the mechanical work, arm not reused).
Why: The forearm muscles are the ones that move the wrist and fingers, so control maps directly instead of cycling through arm joints; that is what makes it feel natural and fast. It puts the effort on fingers and EMG decoding, which v2 needs, and it fits the prosthetics and neurotech roles I am aiming for. It needs fewer and smaller parts, and the 6 V servo and NiMH plan (D-012) stays valid. Reference for the v1.0 control scheme: the PSYONIC Ability Hand (2 EMG sensors, proportional open/close, grip cycling, haptic feedback).
Consequences: Requirement, test and hazard IDs are unchanged; their wording now refers to the hand and wrist (Review notes #8 in 01-requirements). The v1.1 board becomes an 8-channel biopotential board (the v2 front end) instead of 2 channels; D-003's comparison against MyoWare on T-01/T-02 still applies. Firmware is written as an N-channel pipeline from the start, and every session is recorded in one format so v1 data can train v2. New Phase 0.5 (7 to 20 Dec): run public multi-channel finger datasets through Python to choose v2's channel count before spending on it. Servos for v1.0: servo 1 ordered 2 Dec as a separate Core order (Core ships an order only when every item is in stock, and the servo had a 10 to 16 day lead time), 5 more in early January (about A$168). MG996R hobby servos were considered for fit and rejected: about the same size as the STS3215 and no position or load feedback. Six servos can stall at about 2 A each, so the 5 A breaker and battery are rechecked before the power order.
Revisit if: the Phase 0.5 study shows finger decoding needs more channels than one board can give, or the servos don't fit a forearm in Phase 1 CAD.
Links: D-001, D-002, D-003, D-005, D-010, D-012, R-03..R-08, R-13, H-01, H-02, T-04..T-09, plan doc "EMG Forearm and Hand: v1 to v2 Plan".

## D-014  2026-12-03  Power path rechecked for 6 servos: keep the 5 A breaker, verify by measurement
Decision: With 6 STS3215s (D-013), the D-012 power path stays as it is: 6 V 2200 mAh NiMH pack, 5 A resettable breaker, SP0786 e-stop. If a held multi-finger grasp trips the breaker, lower the servo torque limits; do not fit a bigger breaker. Add a measurement: log total servo current (or pack voltage sag if no current sense) during the first 5-finger grasp, as part of T-07/T-09 in February.
Options considered: keep 5 A and measure; step up to the 10 A breaker (Core AS5510).
Why: All 6 stalling at once is about 12 A (about 2 A each at 6 V), but R-08 caps grip force under 10 N through each servo's torque limit, so a held grasp draws well below stall, and moving fingers draw a fraction of an amp each. A jam that trips the breaker is the safe outcome (H-06). A 10 A breaker would make the e-stop (6 A AC, no DC rating) the weakest part of the power path; going above 5 A would need the e-stop to switch a DC-rated relay or contactor, a new design under D-011/R-09. Battery: at an average of 1 to 2 A, 2200 mAh lasts 1 to 2 hours against sessions under 30 minutes (H-05), and AA NiMH handles about 5 A peaks.
Revisit if: the logged grasp current exceeds about 4 A sustained, or the pack sags enough to brown out the servo bus.
Links: D-011, D-012, D-013, R-08, R-09, H-05, H-06, T-07, T-09, T-10, T-14.
