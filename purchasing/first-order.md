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

## Order list

| # | Part | Qty | Price each | Link | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | MyoWare 2.0 Muscle Sensor (SparkFun DEV-27924) | 1 or 2 | $84.50 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-muscle-sensor) | Page shows "available with lead time", 3 to 7 business days |
| 2 | MyoWare 2.0 Link Shield (DEV-18425) | 1 per sensor | $29.65 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-0-link-shield) | TRS cable not included. Lead time 3 to 7 days |
| 3 | 3.5 mm TRS-TRS audio cable, 1 m | 1 per sensor | $5.55 | [Little Bird](https://littlebirdelectronics.com.au/products/audio-cable-trs-1m) | Must be **TRS** (3-contact), not TS |
| 4 | MyoWare 2.0 Arduino Shield (DEV-18426) | 1 | $25.10 | [Little Bird](https://littlebirdelectronics.com.au/products/myoware-2-0-arduino-shield) | Headers pre-soldered. Set jumper to 3.3 V |
| 5 | Snap gel electrodes | 30+ to start | $16.70 / 10 (24 mm, latex-free gel) | [Core Electronics](https://core-electronics.com.au/biomedical-sensor-pad-10-pack.html) | In stock at Core. Cheaper alternative: [DFRobot 12-pack, $7.00](https://littlebirdelectronics.com.au/products/disposable-ecg-electrodes-pack) at Little Bird (size not stated) |
| 6 | ESP32-S3-DevKitC-1 (N8R8: 8 MB flash, 8 MB PSRAM) | 1 | $45.20 | [Core Electronics](https://core-electronics.com.au/esp32-s3-devkitc-1-n8r8-esp32-s3-wroom-1-8mb-flash-8mb-psram.html) | **Out of stock at Core on 30 Nov.** Alternatives: [N8 (no PSRAM)](https://core-electronics.com.au/esp32-s3-devkitc-1-n8-esp32-s3-wroom-1-dev-board-8mb-flash.html), or the [Little Bird listing](https://littlebirdelectronics.com.au/products/esp32-s3-devkitc-1-development-board). PSRAM is nice but not needed for v1.0 |
| 7 | Breadboard + male-female and male-male jumper wires, USB-C data cable | 1 lot | ~$15 | any | Check the USB cable carries data, not charge only (a known gotcha in the Winter Soldier troubleshooting table) |

### Totals (approx., before shipping)

- **1 channel now** (items 1-4 x1, 30 electrodes, ESP32, sundries): about **$255** with Core electrodes, or about $225 with the DFRobot ones.
- **2 channels now**: about **$375**.

**Update 30 Nov 2026 (D-010): buy 2 channels now.** With Phase 1 now ending 10 January, the second channel is needed in late December, when shipping is slow and shops close. Ordering both now costs about $120 more up front.

Original note (superseded): the plan's "cheaper start, about A$130" figure didn't include the Link Shield, Arduino Shield and cable, which you need to get the signal to an ESP32 without soldering. My recommendation was to **buy 1 channel now** and the second MyoWare + Link Shield + cable in January (Phase 1 weeks 5 to 6), once you've confirmed the signal chain works. Both shops are in Sydney, so one order from each (or everything from Little Bird if the ESP32 is in stock there) keeps shipping down.

## Things to check before you pay

- ESP32 board stock. One Core listing (an Adafruit-sourced page) says "no Arduino support, only ESP-IDF". That's out of date: the Espressif DevKitC-1 boards are supported by the Arduino-ESP32 core and PlatformIO. Any genuine ESP32-S3-DevKitC-1 variant is fine.
- Whether the DevKit ships with headers soldered (not stated on the page). If not, you'll need a soldering iron or a board with headers already fitted. The plan says no soldering in week 1, so prefer one with headers.
- Electrodes are not medical devices (the Core page says so). Fine for a desk demonstrator; it's another reason the README says "not a prosthesis".

## Second order: actuators and power (now this week, D-010)

Previously planned for February. Under the compressed timeline, order these in the first week of December, so they arrive before the Australia Post interstate Parcel Post cut-off on 21 December ([SBS, 8 Oct 2026](https://www.sbs.com.au/news/article/australia-post-christmas-cut-off-dates-2026/54hwr4304)).

| Part | Qty | Price each | Link | Notes |
| --- | --- | --- | --- | --- |
| Feetech STS3215 smart servo (6 to 7.4 V version) | 4 (5 with a spare) | $33.55 | [Core Electronics](https://core-electronics.com.au/feetech-sts3215-smart-servo.html) | Read 30 Nov: "available with a lead time, dispatch Dec 10 to 16". 4 = about $134. A spare is worth it, since a servo failure in February would stall the schedule. |
| Serial bus servo adapter board | 1 | not yet checked | | Core's servo page doesn't name one. Confirm it suits STS (TTL) servos and 3.3 V logic. |
| 2S battery pack (fused output), buck converter for the servo rail, inline fuse | 1 lot | not yet checked | Jaycar / Core | **2S Li-ion is 8.4 V when full, above the STS3215's 7.4 V max.** The servo rail must go through the buck (set about 6.5 to 7 V) and be rated for 4 servos stalling at once (check the STS3215 stall current on the datasheet). |
| Latching e-stop, rated for servo current | 1 | not yet checked | Jaycar | Wired first (D-011). |
| LEDs, buzzer, connectors, heat-shrink | 1 lot | ~$20 to $30 | any | |

Cheaper option (unchanged from D-005): MG996R + PCA9685 at about half the servo cost, but no load feedback, so grip force (T-09) would need an FSR.

You will need a soldering iron or crimp tool for the battery, fuse and e-stop wiring by January.
