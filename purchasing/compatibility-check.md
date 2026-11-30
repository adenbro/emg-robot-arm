# Compatibility check before buying (30 Nov 2026)

> Drafted by Claude on 30 Nov 2026 for Aden. Each interface was checked against the manufacturer's own documentation: SparkFun MyoWare 2.0 guides (ecosystem, Link Shield, Arduino Shield), the Espressif ESP32-S3-DevKitC-1 user guide (v1.1), the Waveshare Bus Servo Adapter (A) wiki and docs, and the Core Electronics product pages. Where a document doesn't say something, this file says "not stated" rather than guessing.

**Verdict:** the sensing order (MyoWare, Link Shield, TRS cable, Arduino Shield, electrodes, ESP32, breadboard, jumpers) is the right set of parts and works together. There are two things to handle, and neither is a wrong part: the 3.3 V setting on the Arduino Shield, and the USB cable type. The power and servo order (due ~10 Dec, not tomorrow) has real problems to fix first.

## Order 1: sensing (buying now)

| Interface | Result | Evidence / what to do |
| --- | --- | --- |
| Electrodes to MyoWare 2.0 | **Confirmed** | SparkFun's guide names the 24 mm SEN-12969 pads as the matching electrode, "at least three ... per muscle sensor". |
| MyoWare to Link Shield | **Confirmed** | The Link Shield snaps on and reads RAW through pogo pins. Its OUTPUT switch selects **ENV, RECT or RAW**, so we can get the raw signal for 1 kHz sampling. RAW sits at VIN/2 (1.65 V at 3.3 V supply). |
| Link Shield to TRS cable | **Confirmed** | Tip = selected signal, Ring = VIN, Sleeve = GND. SparkFun's recommended cable is "Audio Cable TRS - 1m" (CAB-18983), the one in the list. Must be TRS, not TS. |
| TRS cable to Arduino Shield | **Confirmed** | Six 3.5 mm TRS jacks. The shield powers the sensor through the cable; no other supply is needed. |
| Arduino Shield to ESP32-S3 (voltage) | **Action needed** | The shield powers sensors at **5 V by default**. Changing it to 3.3 V means cutting a trace on the back and adding a solder blob, so it needs the iron. At 5 V the ENV output can reach 5 V, which is above the ESP32's 3.6 V absolute maximum. **No-solder workaround until the iron arrives:** leave the jumper on 5 V, and wire the ESP32's **3V3** pin to the shield's **5V** header pin (nothing to the shield's own 3.3 V pin). The sensors then run at 3.3 V. Before plugging in a sensor, use the multimeter to check that the TRS jack's ring reads ~3.3 V, not 5 V. |
| Arduino Shield to ESP32-S3 (pins) | **Confirmed with a check** | SparkFun doesn't publish which jack goes to which of A0..A5. Find it with the multimeter (continuity from each jack's tip to the A-pins) and note it in the lab notebook. Wire A-pins to ADC1 pins GPIO1..10 with M-F jumpers. |
| ESP32-S3-DevKitC-1-**N32R16V** | **Works, with caveats** | Espressif's user guide does not list this exact variant (it lists N32R8V). Mouser sells it as genuine Espressif. Like other octal modules, GPIO35-37 are reserved. This doesn't affect us: ADC1 (GPIO1-10) and the RGB LED (GPIO38 on v1.1) are free. In Arduino, choose the octal-PSRAM / WROOM-2 settings. If Mouser has the **N16R8** at a similar price, it's the most widely used and documented variant and the safer pick; otherwise the N32R16V is fine. |
| ESP32 to MacBook (USB) | **Action needed** | The guide shows **Micro-USB** ports and asks for a "Standard-A to Micro-B" cable. The MacBook has only USB-C. Check the Mouser photo: if it shows Micro-USB, buy a **USB-C to Micro-B data cable** (not a USB-C to USB-C cable). It must carry data, not just charge. |
| Laptop isolation (R-11) | **Confirmed** | SparkFun's guidance matches ours: run on battery when electrodes are on a person. |
| Breadboard / jumpers | **Confirmed** | The shield and the DevKit both have male pins, so use M-F jumpers between them and M-M on the breadboard. |

Not covered by any SparkFun document: the RAW sampling rate (the sensor's band is 20-500 Hz, so 1 kHz+ is our own choice), the RECT output range, and any input buffering on the Arduino Shield.

## Order 2: power and servos (~10 Dec, NOT tomorrow) - problems found

| Interface | Result | Detail |
| --- | --- | --- |
| 6 V NiMH pack to Waveshare driver board (25514) | **Problem** | Core and the Waveshare wiki rate the input at **9-12.6 V**. Only one Waveshare docs page adds "actually 5 ~ 8.4 V can also be input" and says the input must match the servo voltage. 6 V is not a clearly rated input. |
| Battery connector | **Mismatch** | The pack has a JR 3-pin plug. The board takes a 5.5 x 2.1 mm DC jack or a screw terminal. You need an adapter or you'll have to re-terminate the lead. |
| Board UART to ESP32 3.3 V | **Not stated** | No page gives the logic level. Jumper must be on **A** for MCU UART (B = USB). Check it with the AD2 before wiring it to the ESP32. |
| STS3215 voltage | **Confirmed** | Core page: 6-7.4 V version. A full 5-cell NiMH charge can exceed 7 V; still within 7.4 V. |
| 4x STS3215 vs 5 A breaker | **Check** | Stall is 2 A each at 6 V, so 8 A if all four stall at once. One or two stalling is fine; a full jam would trip the breaker, which is the safe outcome. |
| E-stop SP0786 | **Check** | Rated 6 A AC; no DC rating given. DC is harder on contacts than AC. |
| SkyRC iMax B6 V2 | **Incomplete** | Needs an 11-18 V DC supply, **not included** (Core sells a 12 V 5 A one separately). The page doesn't state 5-cell NiMH, though NiMH is supported. |

These go to the timeline/power plan before the 10 Dec order. Options to weigh then: a 7.4 V setup within the board's "5-8.4 V" note, a different bus adapter rated for 6 V, or Waveshare's own buck adapter.

**Follow-up (30 Nov, timeline thread):** parts kept. D-012 now requires a bench check of the bus board at 6 V (power-up, UART, TX logic level on the AD2) before any servo is connected, with a 6 V-rated adapter as the fallback. Connector, breaker, e-stop and charger notes are in `first-order.md`.
