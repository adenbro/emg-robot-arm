# firmware

ESP32-S3 code. Nothing here yet. Phase 1 week 1 starts with one MyoWare channel read by the ADC and streamed over serial.

Planned modules: EMG sampling (1 kHz raw + envelope), calibration (rest/max per channel, saved to flash), control state machine (IDLE > CLOSE > HOLD > OPEN, with hysteresis), servo bus driver (STS3215), safety (lost-signal, saturation, watchdog, stall, joint and rate limits).
