# First order: sensors and microcontroller (Phase 0)

> **Starting point, drafted by Claude on 30 Nov 2026.** Prices and stock were read from the shop pages on 30 Nov 2026 and will change. Nothing has been ordered: Aden orders himself. Prices are AUD inc GST, before shipping.

## What to buy, and why each piece

The MyoWare 2.0 is modular: the sensor snaps onto the electrodes, and **shields** snap onto the sensor to get the signal out. For an ESP32 build with no soldering, the path is:

```
electrodes -> MyoWare 2.0 sensor -> Link Shield -> 3.5 mm TRS cable -> Arduino Shield -> jumper wires -> ESP32-S3
```

- **Link Shield** (one per sensor) sends power in and the signal out over an ordinary 3.5 mm TRS audio cable. It has an output switch for RAW, RECT or ENV, which matters because Phase 1 week 3 needs the raw signal at 1 kHz.
- **Arduino Shield** (one total, takes up to 6 sensors) is the receiving end. It's built for the Arduino Uno footprint, which the ESP32-S3 DevKit is not, but it ships with headers soldered, so you run jumper wires from its A0..A5 / 3.3 V / GND pins to the ESP32. The sensors must run at 3.3 V so their output can't exceed the ESP32 ADC's range. The shield defaults to 5 V, and switching it to 3.3 V is a trace cut plus a solder blob, not a plug-on jumper. **Until the iron arrives:** leave it on 5 V, wire the ESP32 **3V3** pin to the shield's **5V** header pin, and check with the multimeter that a TRS jack's ring reads about 3.3 V before plugging in a sensor (see `compatibility-check.md`).
- The **Cable Shield** in the original plan does something different: it lets the electrodes sit away from the sensor on a 3-lead cable. You don't need it to start. Skip it unless the sensor is uncomfortable on your arm.

## Staged plan (31 Mar 2027 schedule, chosen 30 Nov 2026)

Aden already owns a **Digilent Analog Discovery 2** (14-bit 2-ch scope, waveform generator, ±5 V supplies, logic analyser), so no scope is needed and Phase 1 can start on the AD2 before the ESP32 arrives. Keep the laptop on battery whenever the AD2 or ESP32 is connected to electrodes (R-11).

| When | What | Where | Approx. |
| --- | --- | --- | --- |
| This week | Channel 1: MyoWare + Link Shield + Arduino Shield (items 1, 2, 4, x1) plus 2x ESP32 (item 6), one order | Mouser AU | ~$157 inc GST, free shipping. Arduino Shield is backordered to about 16 Dec; Phase 1 starts on the AD2 meanwhile |
| This week | 3 packs 24 mm electrodes + BB830 breadboard (items 5, 7) + TRS cable (item 3) if you don't own one | Core (same order as the soldering kit) / Jaycar | $62 + cable |
| (in Mouser order above) | 2x ESP32-S3-DevKitC-1 (item 6) | Mouser AU | included above |
| Christmas | Soldering kit, see `tools-soldering.md` | Core | ~$170 |
| Early Jan | Channel 2: MyoWare + Link Shield (+ TRS cable) | Mouser AU | ~$90 |

Channel 2 can wait because the 31 Jan gripper demo only uses channel 1. Servos, battery, e-stop and fuse are planned in the timeline thread (PR #1).

## Order list

| # | Part | Qty | Price each | Link | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | MyoWare 2.0 Muscle Sensor (SparkFun DEV-27924) | 1 now, 1 in Jan | $62.28 ex GST (~$68.51 inc) | Mouser AU | 30 in stock, ships now (read 30 Nov, 22:35 AEDT). Was $84.50 at Little Bird |
| 2 | MyoWare 2.0 Link Shield (DEV-18425) | 1 per sensor | $19.58 ex GST (~$21.54 inc) | Mouser AU | 140 in stock. TRS cable not included |
| 3 | 3.5 mm stereo (TRS) aux cable, about 1 m | 1 per sensor | ~$5 to $10 | Jaycar, or one you already own | Must be **TRS** (3-contact, stereo), not TS (mono) |
| 4 | MyoWare 2.0 Arduino Shield (DEV-18426) | 1 | $14.86 ex GST (~$16.35 inc) | Mouser AU | **0 in stock, backorder, 17 expected 16 Dec 2026.** Headers pre-soldered. Run sensors at 3.3 V (see note above) |
| 5 | Snap gel electrodes, **24 mm** (SparkFun SEN-12969) | 3 packs (30) | $16.70 / 10 | [Core Electronics](https://core-electronics.com.au/biomedical-sensor-pad-10-pack.html) | Size matters: the MyoWare snaps directly onto its electrodes, so they must be small enough to sit side by side at its fixed snap spacing. 24 mm is the size made for it. Large 40 x 35 mm hospital electrodes (3M Red Dot 2560, Ambu BlueSensor) only fit if you add a Cable Shield + 3-lead cable. Those are also mostly sold trade-only in AU; [Ambu Blue Sensor L 25-pack at Livingstone](https://www.livingstone.com.au/products/blusenelecl25-ambu-blue-sensor-l-ecg-electrodes-offset-connector-25-pack) (~$14.25) is a retail option for later. Skip the unbranded DFRobot pack |
| 6 | ESP32-S3-DevKitC-1 (genuine Espressif), **N32R16V** | 1 (2 recommended) | $23.04 ex GST (~$25.35 inc) | [Mouser AU](https://au.mouser.com/en/ProductDetail/Espressif-Systems/ESP32-S3-DevKitC-1-N32R16V?qs=sGAEpiMZZMuqBwn8WqcFUjg%252BG1hlSMIPUGewkPJHszNyq9bx1LC3fw%3D%3D) | 619 in stock on 30 Nov; Core and Little Bird were all out of stock. Real Espressif board, cheaper than the Adafruit/DFRobot-branded resellers ($36 to $56). Free shipping over $60, so 2 boards (one spare / test rig) plus anything else gets you there. Note: this variant uses the WROOM-2 module, so GPIO35-37 are reserved for its memory; irrelevant for us (EMG uses ADC1 on GPIO1-10) |
| 7 | [BusBoard BB830 breadboard](https://core-electronics.com.au/catalog/product/view/sku/CE07065) (metal backing) + mixed jumper wires (M-M, M-F, F-F), USB data cable to suit the DevKit's port (Espressif's guide shows Micro-USB, so for a USB-C laptop a **USB-C to Micro-B data** cable; check the Mouser photo) | 1 lot | $11.64 + ~$10 | Core / Jaycar | Quality breadboard is worth it: loose contacts in cheap boards show up as spikes in EMG. Jumpers: shield and DevKit both have male pins. Check the USB cable carries data |

### Totals (approx., before shipping)

- **1 channel now** (items 1-4 x1, 30 electrodes, 1 ESP32, BB830 + jumpers + cable): about **$250**, plus Mouser shipping if the Mouser order is under $60 (buy 2 ESP32s and it's ~$50, so add a small item or accept the fee).
- **2 channels now**: about **$370**.

Updated 30 Nov 2026 (evening): ESP32 source moved to Mouser (genuine Espressif, in stock), BB830 breadboard added, electrode size constraint added.

**Update 30 Nov 2026 (D-010): buy channel 1 now, channel 2 in the first days of January.** The gripper demo only needs channel 1, and the second channel is checked in Phase 2 (January). Ordering it in early January spreads the cost, but the shops are slow over the new year, so order on the first working day.

Original note: the plan's "cheaper start, about A$130" figure didn't include the Link Shield, Arduino Shield and cable, which you need to get the signal to an ESP32 without soldering. The recommendation was to **buy 1 channel now** and the second MyoWare + Link Shield + cable in January (Phase 1 weeks 5 to 6), once you've confirmed the signal chain works. (Sensing parts later moved from Little Bird to Mouser AU on 30 Nov: cheaper, and one order with free shipping.)

## Things to check before you pay

- ESP32 board stock. One Core listing (an Adafruit-sourced page) says "no Arduino support, only ESP-IDF". That's out of date: the Espressif DevKitC-1 boards are supported by the Arduino-ESP32 core and PlatformIO. Any genuine ESP32-S3-DevKitC-1 variant is fine.
- Whether the DevKit ships with headers soldered (not stated on the page). If not, you'll need a soldering iron or a board with headers already fitted. The plan says no soldering in week 1, so prefer one with headers.
- Electrodes are not medical devices (the Core page says so). Fine for a desk demonstrator; it's another reason the README says "not a prosthesis".

## Second order: actuators and power (staged, D-010)

The original plan bought these in February. Under the 31 March plan they are split so the spend is spread out:

- **Update 2 Dec: servo 1 bought as its own Core order, because Core holds a whole order until a back-ordered item arrives. Power parts by about 14 December, with no back-ordered items in that cart:** what the 31 January grip test needs (the servo is a separate order). That's the bus adapter, 6 V NiMH pack, charger, breaker and e-stop (D-012). They need to arrive before the Australia Post interstate Parcel Post cut-off on 21 December ([SBS, 8 Oct 2026](https://www.sbs.com.au/news/article/australia-post-christmas-cut-off-dates-2026/54hwr4304)), so the e-stop and fuse can be wired and tested before the first powered servo test (D-011).
- **First days of January:** the remaining 5 servos (D-013: a forearm and hand with a servo per finger plus the wrist, 6 in total), about $168. Core showed a lead time (dispatch 10 to 16 Dec when ordered 30 Nov), so check stock on 2 January. If it's not in stock by then, order immediately and print the forearm parts while waiting.

All 6 servos don't need to be ordered now. CAD can use Feetech's published STEP model for fit, and the only risk of waiting is a stock-out in January.

Checked on Core and Jaycar pages on 30 Nov 2026 (evening). AUD inc GST.

| Part | Qty | Price | Link | Notes |
| --- | --- | --- | --- | --- |
| Feetech STS3215 smart servo (6 to 7.4 V) | 1 now (separate order), 5 in January | $33.55 each | [Core](https://core-electronics.com.au/feetech-sts3215-smart-servo.html) | Lead time: dispatch 10 to 16 Dec when read on 30 Nov |
| Waveshare Serial Bus Servo Driver Board (WS-25514) | 1 | $7.75 | [Core](https://core-electronics.com.au/serial-bus-servo-driver-board.html) | In stock. For ST/SC series servos, UART or USB-C. Core and the wiki rate the input 9 to 12.6 V, which is for 12 V servos. Waveshare's docs also say 5 to 8.4 V can be input and that the input must match the servo voltage, and the SO-101 arm runs 7.4 V STS3215s from a Waveshare board on a 5 V supply. So 6 V should work, but it's not a clearly rated input: bench-check it first (D-012). Feed power via the screw terminal. Jumper on **A** for MCU UART; logic level not stated, so measure the TX line with the AD2 before connecting the ESP32 |
| Pololu 6 V 2200 mAh NiMH pack, 3+2 AA cells (POLOLU-2224) | 1 | $41.25 | [Core](https://core-electronics.com.au/rechargeable-nimh-battery-pack-6-0-v-2200-mah-3-2-aa-cells-jr-connector.html) | D-012. Dispatch 4 to 7 Dec. JR plug doesn't fit the board: cut it off and run the bare leads through the breaker and e-stop to the board's screw terminal (crimp spade terminals for the breaker and e-stop, a few dollars at Jaycar). The 5x1 flat version is $53.10 |
| SkyRC iMax B6 V2 charger (CE09341) | 1 | $54.60 | [Core](https://core-electronics.com.au/skyrc-imax-b6-battery-charger.html) | In stock. Needs an 11 to 18 V DC supply (not included; Core sells a 12 V 5 A one, not priced here). An old 12 V 2 A plug pack you already own works at a 1 A charge rate. NiMH is supported; the page doesn't name 5-cell packs specifically, but the Pololu pack pages say it works with them. Can wait until late December, since the pack only needs charging before the first powered test. Never charge unattended (H-06) |
| 5 A panel-mount resettable circuit breaker (AS5505) | 1 | $10.95 | [Core](https://core-electronics.com.au/5a-panel-mount-circuit-breaker-resettable-fuse.html) | The "fuse" in the power path. 6 STS3215s stall at about 2 A each at 6 V. Several jammed at once trips it, the intended safe outcome (H-06). Rechecked 3 Dec (D-014): keep 5 A. Torque limits (R-08) keep a held grasp well under stall. If a grasp trips it, lower the torque limits; don't fit a bigger breaker, because the e-stop's 6 A AC rating would become the weak link. Log the total current during the first 5-finger grasp (T-07/T-09). Cheaper option: [blade fuse holder $4.30](https://core-electronics.com.au/standard-duty-30a-blade-fuse-holder.html) plus a 5 A blade fuse from an auto shop (Core only stocks 15 A and up, too big) |
| Jaycar latching emergency stop switch (SP0786) | 1 | $17.50 | [Jaycar](https://www.jaycar.com.au/latching-emergency-stop-switch/p/SP0786) | Push to latch, twist to release. One NC + one NO contact, 6 A AC rating, no DC rating listed. DC is harder on contacts than AC, but at 6 to 7 V and under 5 A (the breaker limit) arcing is minimal. T-10 confirms it, and inspect the contacts after the stall test. Pick it up at the Geelong store. Avoid Core's DFRobot one: its page doesn't say it latches |
| LEDs, buzzer, connectors, heat-shrink | 1 lot | ~$20 to $30 | any | Can wait until January |

**Power order total, about 14 Dec (excluding servo 1, which is a separate Core order; not yet placed on 3 Dec):** about $114 at Core (board, pack, charger, breaker) plus $17.50 at Jaycar, so about **$132**. Deferring the charger to late December takes it down to about $77. No buck converter is needed (D-012). The 2200 mAh pack is enough for 6 servos (D-014).

Cheaper option (unchanged from D-005): MG996R + PCA9685 at about half the servo cost, but no load feedback, so grip force (T-09) would need an FSR.

You will need the soldering kit for the battery, breaker and e-stop wiring by January.
