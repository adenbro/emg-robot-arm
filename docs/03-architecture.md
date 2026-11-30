# 03 Architecture (v0.1)

> **Starting point, drafted by Claude on 30 Nov 2026** from the project plan. Aden edits and owns it. The plan's week-1 task is to draw this by hand or in draw.io; use the diagram below as a checklist of blocks, then commit your own drawing as `03-architecture-block-diagram.drawio` (+ PNG export).

## Block diagram

GitHub renders the Mermaid block below as a diagram.

```mermaid
flowchart LR
    subgraph PERSON["Operator (battery-isolated side)"]
        E1["Electrodes ch1<br/>forearm flexors"]
        E2["Electrodes ch2<br/>bicep or extensors"]
    end

    subgraph SENSE["EMG front end"]
        M1["MyoWare 2.0 #1<br/>(later: own amp board)"]
        M2["MyoWare 2.0 #2"]
    end

    subgraph MCU["ESP32-S3"]
        ADC["ADC1<br/>raw 1 kHz + ENV"]
        DSP["Filter / rectify / envelope<br/>calibration (rest, max)"]
        SM["Control state machine<br/>grip toggle w/ hysteresis<br/>proportional speed<br/>co-contraction mode switch"]
        SAFE["Safety logic<br/>lost-signal, saturation,<br/>rate + joint limits,<br/>stall, watchdog"]
        BUS["Servo bus driver"]
    end

    subgraph ACT["Arm"]
        S1["STS3215 base"]
        S2["STS3215 shoulder"]
        S3["STS3215 elbow"]
        S4["STS3215 gripper"]
    end

    UI["Status LEDs (selected joint)<br/>buzzer"]
    PC["Laptop on battery<br/>USB serial logging / plots"]

    E1 --> M1 --> ADC
    E2 --> M2 --> ADC
    ADC --> DSP --> SM --> SAFE --> BUS
    BUS -- "commands" --> S1 & S2 & S3 & S4
    S1 & S2 & S3 & S4 -- "position + load feedback" --> SAFE
    SM --> UI
    DSP -. "stream" .-> PC

    subgraph PWR["Power (battery only, R-11)"]
        BAT["6 V NiMH servo pack (5 cell)"]
        FUSE["Fuse"]
        ESTOP["Latching e-stop<br/>(hardware, cuts servo power)"]
                BUCKL["Logic / EMG rail<br/>(ESP32 regulator, separate from servo pack)"]
    end

    BAT --> FUSE --> ESTOP -. "servo power, 6 to 7.2 V" .-> ACT
    LAP["Laptop USB (on battery)"] --> BUCKL -. "3.3 V" .-> MCU
    BUCKL -. "3.3 V" .-> SENSE
```

Key points the diagram has to make obvious (an interviewer will look for these):

1. **The e-stop is in the power path, not the software path.** It cuts servo power directly, so a hung ESP32 can't keep the arm moving (H-07, R-09).
2. **Two rails.** Servo current spikes stay off the EMG/logic rail (Sorbonne lesson). Route servo wiring physically away from EMG cables.
3. **Nothing connected to the person touches mains** (H-04, R-11).
4. **Feedback loop.** Servo position and load come back into safety logic (grip force R-08, stall H-06, joint limits R-13).

## Interface list (draft)

| ID | From | To | Signal | Type / level | Rate | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| IF-01 | Electrodes | MyoWare | Differential EMG | µV to mV | analog | Ag/AgCl snap gel, reference on bone |
| IF-02 | MyoWare (via Link Shield/TRS) | ESP32 ADC1 | RAW or ENV (switch) | 0 to 3.3 V analog | sample 1 kHz | Power sensor at 3.3 V so output stays in ADC range. ADC1 only (ADC2 conflicts with Wi-Fi) |
| IF-03 | ESP32 | Servo bus adapter | Position/speed commands | half-duplex UART, 1 Mbps *(check STS3215 default)* | 50 to 100 Hz | |
| IF-04 | Servos | ESP32 | Position, load, temperature | same bus | polled | Used for R-08, R-13, H-06 |
| IF-05 | ESP32 | LEDs / buzzer | Selected joint, state | GPIO | event | R-05 |
| IF-06 | ESP32 | Laptop | Logged EMG + commands | USB serial | 1 kHz raw | Laptop on battery whenever electrodes are on |
| IF-07 | 6 V NiMH pack | Servo rail | Power | 6 to about 7.2 V (STS3215 rated 6 to 7.4 V), no converter (D-012) | | Through 5 A breaker and e-stop |
| IF-08 | Laptop USB (laptop on battery) | Logic/EMG rail | Power | 5 V in, 3.3 V from the ESP32 regulator | | Separate from the servo pack (D-012). Revisit for a standalone demo |

## Latency budget (to fill in; drives R-02 < 250 ms)

| Stage | Estimate | How to measure |
| --- | --- | --- |
| EMG onset to envelope crossing threshold (filter lag) | ? (5 Hz causal low-pass: tens of ms) | `analysis/emg_starter.py` causal vs zero-phase |
| Control loop period | ? | firmware timestamp |
| Servo bus command + servo response | ? | position feedback timestamp |
| Mechanical start of motion | ? | 240 fps video |
| **Total** | **< 250 ms target** | T-03 |

## Open questions

- MyoWare ENV vs own envelope from RAW: which feeds the controller in v1.0?
- ~~Servo voltage~~ Resolved by D-012: 6 to 7.4 V STS3215 on a 6 V NiMH pack.
- Where does the e-stop sit relative to the fuse, and is it rated for the stall current of 4 servos? (Jaycar SP0786 lists 6 A AC only, no DC rating: check by test, T-10.)
