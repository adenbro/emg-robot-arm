# First order: sensors and microcontroller (Phase 0)

> **Starting point, drafted by Claude on 30 Nov 2026.** Prices and stock were read from the shop pages on 30 Nov 2026 and will change. Nothing has been ordered: Aden orders himself. Prices are AUD inc GST, before shipping.

## What to buy, and why each piece

The MyoWare 2.0 is modular: the sensor snaps onto the electrodes, and **shields** snap onto the sensor to get the signal out. For an ESP32 build with no soldering, the path is:

```
electrodes -> MyoWare 2.0 sensor -> Link Shield -> 3.5 mm TRS cable -> Arduino Shield -> jumper wires -> ESP32-S3
```

- **Link Shield** (one per sensor) sends power in and the signal out over an ordinary 3.5 mm TRS audio cable. It has an output switch for RAW, RECT or ENV, which matters because Phase 1 week 3 needs the raw signal at 1 kHz.
- **Arduino Shield** (one total, takes up to 6 sensors) is the receiving end. It's built for the Arduino Uno footprint, which the ESP32-S3 DevKit is not, but it ships with headers soldered, so you run jumper wires from its A0..A5 / 3.3 V / GND pins to the ESP32. **Set its power jumper to 3.3 V** (default is 5 V) so the sensor output can't exceed the ESP32 ADC's input range.
- The **Cable Shield** in the original plan does something different: it lets the electrodes sit away from the sensor on a 3-lead cable. You don't need it to start. Skip it unless the sensor is uncomfortable on your arm.

## Staged plan (31 Mar 2027 schedule, chosen 30 Nov 2026)

Aden already owns a **Digilent Analog Discovery 2** (14-bit 2-ch scope, waveform generator, ±5 V supplies, logic analyser), so no scope is needed and Phase 1 can start on the AD2 before the ESP32 arrives. Keep the laptop on battery whenever the AD2 or ESP32 is connected to electrodes (R-11).

| When | What | Where | Approx. |
| --- | --- | --- | --- |
| This week | Channel 1: MyoWare + Link Shield + TRS cable + Arduino Shield (items 1-4, x1) | Little Bird | $145 |
| This week | 3 packs 24 mm electrodes + BB830 breadboard (items 5, 7) | Core (same order as the soldering kit) | $62 |
| By ~15 Dec | 2x ESP32-S3-DevKitC-1 (item 6) | Mouser AU | ~$51 + shipping if under $60 |
| Christmas | Soldering kit, see `tools-soldering.md` | Core | ~$170 |
| Early Jan | Channel 2: MyoWare + Link Shield + TRS cable | Little Bird | $120 |

Channel 2 can wait because the 31 Jan gripper demo only uses channel 1. Servos, battery, e-stop and fuse are planned in the timeline thread (PR #1).

## Order list

| # | Part | Qty | Price each | Link | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | MyoWare 2.0 Muscle Sensor (SparkFun DEV-27924) | 1 or 2 | $84.50 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-muscle-sensor) | Page shows "available with lead time", 3 to 7 business days |
| 2 | MyoWare 2.0 Link Shield (DEV-18425) | 1 per sensor | $29.65 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-0-link-shield) | TRS cable not included. Lead time 3 to 7 days |
| 3 | 3.5 mm TRS-TRS audio cable, 1 m | 1 per sensor | $5.55 | [Little Bird](https://littlebirdelectronics.com.au/products/audio-cable-trs-1m) | Must be **TRS** (3-contact), not TS |
| 4 | MyoWare 2.0 Arduino Shield (DEV-18426) | 1 | $25.10 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-0-arduino-shield) | Headers pre-soldered. Set jumper to 3.3 V |
| 5 | Snap gel electrodes, **24 mm** (SparkFun SEN-12969) | 3 packs (30) | $16.70 / 10 | [Core Electronics](https://core-electronics.com.au/biomedical-sensor-pad-10-pack.html) | Size matters: the MyoWare snaps directly onto its electrodes, so they must be small enough to sit side by side at its fixed snap spacing. 24 mm is the size made for it. Large 40 x 35 mm hospital electrodes (3M Red Dot 2560, Ambu BlueSensor) only fit if you add a Cable Shield + 3-lead cable. Those are also mostly sold trade-only in AU; [Ambu Blue Sensor L 25-pack at Livingstone](https://www.livingstone.com.au/products/blusenelecl25-ambu-blue-sensor-l-ecg-electrodes-offset-connector-25-pack) (~$14.25) is a retail option for later. Skip the unbranded DFRobot pack |
| 6 | ESP32-S3-DevKitC-1 (genuine Espressif), **N32R16V** | 1 (2 recommended) | $23.04 ex GST (~$25.35 inc) | [Mouser AU](https://au.mouser.com/en/ProductDetail/Espressif-Systems/ESP32-S3-DevKitC-1-N32R16V?qs=sGAEpiMZZMuqBwn8WqcFUjg%252BG1hlSMIPUGewkPJHszNyq9bx1LC3fw%3D%3D) | 619 in stock on 30 Nov; Core and Little Bird were all out of stock. Real Espressif board, cheaper than the Adafruit/DFRobot-branded resellers ($36 to $56). Free shipping over $60, so 2 boards (one spare / test rig) plus anything else gets you there. Note: this variant uses the WROOM-2 module, so GPIO35-37 are reserved for its memory; irrelevant for us (EMG uses ADC1 on GPIO1-10) |
| 7 | [BusBoard BB830 breadboard](https://core-electronics.com.au/catalog/product/view/sku/CE07065) (metal backing) + mixed jumper wires (M-M, M-F, F-F), USB-C data cable | 1 lot | $11.64 + ~$10 | Core / Jaycar | Quality breadboard is worth it: loose contacts in cheap boards show up as spikes in EMG. Jumpers: shield and DevKit both have male pins. Check the USB cable carries data |

### Totals (approx., before shipping)

- **1 channel now** (items 1-4 x1, 30 electrodes, 1 ESP32, BB830 + jumpers + cable): about **$250**, plus Mouser shipping if the Mouser order is under $60 (buy 2 ESP32s and it's ~$50, so add a small item or accept the fee).
- **2 channels now**: about **$370**.

Updated 30 Nov 2026 (evening): ESP32 source moved to Mouser (genuine Espressif, in stock), BB830 breadboard added, electrode size constraint added.

**Update 30 Nov 2026 (D-010): buy channel 1 now, channel 2 in the first days of January.** The gripper demo only needs channel 1, and the second channel is checked in Phase 2 (January). Ordering it in early January spreads the cost, but the shops are slow over the new year, so order on the first working day.

Original note: the plan's "cheaper start, about A$130" figure didn't include the Link Shield, Arduino Shield and cable, which you need to get the signal to an ESP32 without soldering. The recommendation was to **buy 1 channel now** and the second MyoWare + Link Shield + cable in January (Phase 1 weeks 5 to 6), once you've confirmed the signal chain works. Both shops are in Sydney, so one order from each (or everything from Little Bird if the ESP32 is in stock there) keeps shipping down.

## Things to check before you pay

- ESP32 board stock. One Core listing (an Adafruit-sourced page) says "no Arduino support, only ESP-IDF". That's out of date: the Espressif DevKitC-1 boards are supported by the Arduino-ESP32 core and PlatformIO. Any genuine ESP32-S3-DevKitC-1 variant is fine.
- Whether the DevKit ships with headers soldered (not stated on the page). If not, you'll need a soldering iron or a board with headers already fitted. The plan says no soldering in week 1, so prefer one with headers.
- Electrodes are not medical devices (the Core page says so). Fine for a desk demonstrator; it's another reason the README says "not a prosthesis".

## Second order: actuators and power (staged, D-010)

The original plan bought these in February. Under the 31 March plan they are split so the spend is spread out:

- **This week (first days of December):** what the 31 January gripper needs. That's 1 servo, the bus adapter, battery, buck converter, fuse and e-stop. They need to arrive before the Australia Post interstate Parcel Post cut-off on 21 December ([SBS, 8 Oct 2026](https://www.sbs.com.au/news/article/australia-post-christmas-cut-off-dates-2026/54hwr4304)), so the e-stop and fuse can be wired and tested before the first powered servo test (D-011).
- **First days of January:** the remaining 3 servos, for arm assembly starting 1 February. Core showed a lead time (dispatch 10 to 16 Dec when ordered 30 Nov), so check stock on 2 January. If it's not in stock by then, order immediately and print the arm parts while waiting.

All 4 servos don't need to be ordered now. CAD can use Feetech's published STEP model for fit, and the only risk of waiting is a stock-out in January.

| Part | Qty | Price each | Link | Notes |
| --- | --- | --- | --- | --- |
| Feetech STS3215 smart servo (6 to 7.4 V version) | 1 now, 3 in January | $33.55 | [Core Electronics](https://core-electronics.com.au/feetech-sts3215-smart-servo.html) | Read 30 Nov: "available with a lead time, dispatch Dec 10 to 16". 1 now = $33.55, the other 3 = about $101. Optional spare later. |
| Serial bus servo adapter board | 1 | not yet checked | | Core's servo page doesn't name one. Confirm it suits STS (TTL) servos and 3.3 V logic. |
| 2S battery pack (fused output), buck converter for the servo rail, inline fuse | 1 lot | not yet checked | Jaycar / Core | **2S Li-ion is 8.4 V when full, above the STS3215's 7.4 V max.** The servo rail must go through the buck (set about 6.5 to 7 V) and be rated for 4 servos stalling at once (check the STS3215 stall current on the datasheet). |
| Latching e-stop, rated for servo current | 1 | not yet checked | Jaycar | Wired first (D-011). |
| LEDs, buzzer, connectors, heat-shrink | 1 lot | ~$20 to $30 | any | |

Cheaper option (unchanged from D-005): MG996R + PCA9685 at about half the servo cost, but no load feedback, so grip force (T-09) would need an FSR.

You will need a soldering iron or crimp tool for the battery, fuse and e-stop wiring by January.
