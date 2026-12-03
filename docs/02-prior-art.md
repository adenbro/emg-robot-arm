# 02 Prior art

> **Starting point, drafted by Claude on 30 Nov 2026** from each project's README (read 30 Nov 2026). Aden: read the repos yourself and rewrite these in your own words. Anything marked *(check)* I couldn't confirm. The "idea I'll use" lines are suggestions; replace them with yours.

For each project: signal chain, control method, what broke for them, one idea to use. About half a page each.

---

## 1. EMG Myoelectric Prosthetic Hand (Sorbonne Paris Nord, 2026)

Source: <https://github.com/Josephulrich/emg-myoelectric-prosthetic-hand>. Final-year biomedical instrumentation project at Sup Galilée. No licence file, so no reuse rights are granted; learn from it, don't copy files.

**Signal chain.** One MyoWare module (differential amplifier and analogue filtering on the board) into an ESP32-S3 ADC. The README describes a textbook chain (electrodes, differential amp, high-pass for drift, low-pass for HF noise, 50 Hz rejection, envelope, ADC) and states the useful EMG band as about 20 to 450 Hz, but doesn't say which stages are on the MyoWare and which are in firmware, and gives no sample rate or cut-offs. Extra inputs: an FSR (RP-S40-ST) on a voltage divider for contact, a BMP280 and a potentiometer.

**Control method.** Single channel, threshold based: "the EMG level is sampled by the ADC, compared against thresholds or states, then translated into servo commands through the PCA9685." No proportional or multi-gesture control yet (both listed as future work). Feedback is a strong point: vibration motor for contact/grip, WS2812B LED strip for state and intensity, buzzer for alerts.

**Mechanics and power.** Tendon-driven printed hand (PLA structure, TPU flexible parts, 1 mm nylon tendons), about 470 g, servos driven by a PCA9685. Two separate rails, about 5 V logic and about 5.5 V actuators, because "servo current peaks [would otherwise] inject noise into the EMG acquisition." Bench only; they note mains-powered equipment on a person needs IEC 60601-1 isolation, which constrained testing.

**What broke / limitations they report.** "Electrode placement proved to be one of the main factors of signal quality," and EMG stayed sensitive to noise and placement. Electronics still on a prototyping board. The FSR is non-linear with hysteresis, so grip is only estimated qualitatively. Latency, grip force and repeatability were **not measured**.

**Idea I'll use.** Separate logic/EMG and servo rails from day one (already in D-006), and treat electrode placement as a variable I log and photograph (Phase 1 week 2). Their unmeasured latency and grip force are exactly where my T-03 and T-09 make my project stronger.

---

## 2. EMG Winter Soldier Arm (Surya Balaji, 2026)

Source: <https://github.com/SuryaUT/EMG-Winter-Soldier-Arm>. MIT licence (code). The InMoov hand it uses is CC BY-NC.

**Signal chain.** Four MyoWare 2.0 sensors (3 forearm: flexor carpi radialis belly, extensors, outer flexors; 1 bicep) with Cable Shields and 3-lead snap cables, disposable Ag/AgCl electrodes. ESP32-S3-DevKitC-1 (N16R16) samples all four on ADC1 at 1 kHz per channel using DMA. On-chip IIR band-pass 20 to 450 Hz, then 69 features per window: time domain (RMS, MAV, waveform length, zero crossings, slope sign changes, Hjorth, AR coefficients), frequency domain via esp-dsp FFT (mean/median/peak frequency, band powers) and cross-channel correlation. Servos via PCA9685 on I2C, powered by a 6 V, 5 A UBEC from a 7.4 V LiPo, not from the ESP32.

**Control method.** Gesture classification of 5 classes (rest, fist, open, "hook 'em", thumbs up) by three models averaged: an LDA on all features, a 3-specialist LDA ensemble with a meta-LDA, and an int8 MLP in TFLite Micro. Output is smoothed with an EMA (alpha 0.70) and a hysteresis gate (0.70 confidence to switch, 0.25 to hold). Per-user z-score calibration stored in NVS. The bicep is **proportional**: two-point calibration (rest RMS and max RMS, stored in NVS) mapped linearly to servo angle. That is essentially my channel-2 scheme.

**What broke / lessons they report.**
- A missing 16-byte alignment on the FFT buffer made esp-dsp's SIMD path return a scrambled spectrum, so 24 of 69 features were silently garbage on the device only. Accuracy looked "mediocre but plausible" for weeks. Found by feature-by-feature parity testing between Python and firmware.
- Random train/test window splits leak (windows overlap 125 of 150 samples); split by session or by day.
- Confusable gestures sit at about 54 to 58 % per-window accuracy; about 87 % after smoothing on full-session replay.
- Electrode placement and skin prep mattered more than model changes.
- Servos driven past their mechanical endpoints buzz, stall and overheat. A UBEC blew up from back-EMF.

**Build guide structure.** Phases 0 to 8, about 6 to 10 weeks at hobby pace: 0 public data, 1 order hardware, 2 print arm, 3 sensor driver + own data, 4 train, 5 validate on laptop, 6 deploy to ESP32, 7 arm control stack, 8 close the loop. Phase 0 points to Meta's open wrist sEMG dataset, with the warning that a model trained on it won't transfer to a different electrode layout.

**Idea I'll use.** Parity testing: run the same recorded data through my Python envelope and my firmware envelope and compare sample by sample, so a firmware bug can't hide behind "plausible" output. Also their hysteresis numbers are a ready-made starting point for R-03, and their servo-endpoint and back-EMF failures go straight into my risk file (H-06).

---

## 3. Backyard Brains: Control a Claw *(to write)*
<https://backyardbrains.com/experiments/control-a-claw-neuroprosthetic>

## 4. SO-100 / SO-101 arm *(to write)*
<https://github.com/TheRobotStudio/SO-ARM100>

## 5. OpenBionics affordable prosthetic hands *(to write)*
<https://hackaday.io/project/4745-openbionics-affordable-prosthetic-hands>

## 6. Bionicohand *(to write)*
<https://pmc.ncbi.nlm.nih.gov/articles/PMC13262461/>

## 7. "This is how I built my first robotic arm" (pathofseb, YouTube) *(to write)*
<https://www.youtube.com/watch?v=nvjS9Gn239g>

Noted 2 Dec 2026. Tendon hand: fishing line closes each finger, elastic bands open it. SG90 servos on the fingers and an MG996R for the wrist, external supply, and MediaPipe hand tracking mirrors the user's hand. The same mechanism as mine, but camera-controlled and with no servo feedback.

**Ideas to check when writing this up.** Elastic return and line routing. MediaPipe landmarks as the label source for v2. The SG90's small size shows the fit problem with 6 STS3215s. If they don't fit, the fallback is a micro servo with feedback (e.g. Feetech SCS0009, not yet verified), not SG90s.

## 8. "Stopping my robotic hand from falling apart" (Will Cogley, YouTube) *(to write)*
<https://www.youtube.com/watch?v=UZS-Y5pxxi8>

Noted 2 Dec 2026. Print-in-place finger pivots with single cones pop out under load. Double cones lock but need supports, so he trims the overhanging part of the double cone, which prints without supports and still locks.

**Idea I'll use.** The trimmed double-cone pivot as one option in the Phase 1 finger-joint test (see README roadmap), against a plain hole with a separate pin. The finger CAD is my own design; this is credited as an influence.

---

## Summary: how my project differs *(fill in after all six)*

| | Sorbonne hand | Winter Soldier | Mine (v1.0) |
| --- | --- | --- | --- |
| Channels | 1 | 4 | 2 |
| Control | Threshold | Classification + proportional bicep | Threshold + proportional + co-contraction mode switch |
| Actuators | PWM servos, PCA9685 | PWM servos, PCA9685 | Bus servos with load feedback |
| Measured latency / force | No | Accuracy only | T-03, T-09 |
| Risk file / traceability | No | No | Yes |
| Own EMG front end | No | No | Planned (Mar to May 2027) |
