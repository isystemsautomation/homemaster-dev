<a href="https://devices.esphome.io/devices/homemaster-miniplc/"><img src="https://media.esphome.io/made-for-esphome/made-for-esphome-black-on-white.svg" alt="Made for ESPHome" height="28"></a>

# MiniPLC — ESP32 DIN-Rail Controller with Onboard I/O

The flagship HomeMaster controller: relays, digital inputs, 0–10 V analog in and out, RTD and 1-Wire on the board, plus an RS-485 Modbus RTU master for the HomeMaster expansion range. ESPHome is pre-installed — the controller runs the logic, Home Assistant provides dashboards and history.

![Device](https://config.home-master.eu/MiniPLC/Images/MiniPLC.png)

**Part No.:** MiniPLC-R1 · **Hardware Version:** V1.0 · **Manufacturer:** ISYSTEMS AUTOMATION S.R.L.

**Document map:** [1. Overview](#1-overview) · [2. Features](#2-features) · [3. Specifications](#3-specifications) · [4. Hardware & Interface](#4-hardware--interface) · [5. Getting Started](#5-getting-started) · [6. Configuration](#6-configuration) · [7. Modbus role](#7-modbus-role) · [8. ESPHome / Home Assistant Integration](#8-esphome--home-assistant-integration) · [9. Programming & Build](#9-programming--build) · [10. Maintenance & Troubleshooting](#10-maintenance--troubleshooting) · [11. Downloads & Resources](#11-downloads--resources) · [12. Open Source & Licensing](#12-open-source--licensing) · [13. Compliance & Certifications](#13-compliance--certifications) · [14. Support](#14-support)

## 1. Overview

The HomeMaster MiniPLC is the flagship ESP32 DIN-rail controller: rich onboard I/O (relays, DI, 0–10 V analog in/out, RTD, 1-Wire) plus an RS-485 Modbus RTU master (non-isolated) for HomeMaster expansion modules. ESPHome is pre-installed for local, offline Home Assistant integration — the controller runs the logic; HA provides dashboards and history.

This repository includes the full ESPHome configuration used on shipped devices (including vendor OTA update settings).

## Key advantages

- Flagship ESP32 DIN-rail controller with rich onboard I/O: **6 relays**, **4 DI**, **4× AI 0–10 V (16-bit)**, **1× AO 0–10 V**, **2× RTD (PT100/PT1000)**, **2× 1-Wire**, optional Ethernet, microSD, OLED, and RTC — RTD plus analog in/out on the controller is uncommon in this class.
- **ESPHome pre-installed**; native Home Assistant API — no MQTT broker, no Modbus register mapping for onboard entities.
- **Modbus RTU master** for the HomeMaster I/O module line over a deterministic RS-485 wired bus.
- *The controller does the thinking; the server only visualizes* — critical logic runs on the MiniPLC; Home Assistant is dashboards and history.
- **Improv** Wi-Fi onboarding (BLE/USB); runs local and offline without cloud dependency.
- Open hardware (**CERN-OHL-W v2**); our ESPHome configuration is **MIT** and the compiled firmware image is **GPL-3.0** — repairable, reproducible, no vendor lock-in. See [12. Open Source & Licensing](#12-open-source--licensing).

## 2. Features

- ESP32-WROOM-32U-N16 (dual-core, 16 MB flash, Wi-Fi + Bluetooth, external antenna)
- 4 × 24 V DC digital inputs with IEC 61131-2 **Type 3** characteristics (ISO1212 front end, R_SENSE 562 Ω and R_THR 1 kΩ per channel), dry-contact (module-wetted), with PTC fuse, TVS surge and reverse-polarity protection; per-channel EMI filtering
- Digital input switching thresholds, from the ISO1212 with the 1 kΩ R_THR fitted here: logic 0 below **8.7 V DC**, undefined **8.7 … 10.95 V DC**, logic 1 above **10.95 V DC** — the IEC 61131-2 Type 3 band. The inputs are sourcing and must not be used to power anything.
- 6 × SPDT mechanical relay outputs (Hongfa HF115F/005-1ZS3) with NO / NC / COM terminals. System limit **3 A @ 250 VAC** (resistive) per channel — the board/system rating governs.
- Relay contacts: 275 V rms metal-oxide varistor across each contact pair. Not suitable for the elevated open-contact voltage of directly connected capacitor motors — see [Safety](#51-safety-read-before-wiring).
- 4 × analog inputs 0–10 V (ADS1115, 16-bit) with op-amp buffer and scaling network; maximum sampling rate 0.86 ksps, ESD rating 2 kV HBM / 1.5 kV CDM, with EMI and RF filtering
- 1 × analog output 0–10 V (MCP4725, 12-bit DAC) with op-amp output stage
- 2 × RTD inputs (PT100 / PT1000 via MAX31865) with on-board jumper configuration (J-RTD/1, J-RTD/2) for sensor type and 2/3/4-wire mode
- 2 × 1-Wire buses (DS18B20 compatible) with auxiliary +5 V supply
- RS-485 / Modbus RTU bus (MAX485; non-isolated — see [RS-485 / Modbus RTU](#rs-485--modbus-rtu))
- 128 × 64 OLED display (SH1106, I²C)
- 4 front-panel buttons + 16 LEDs (PWR ×1, user ×3 U.1–U.3; U.3 is the status LED by default, reassignable; RX/TX ×2, DI ×4, relay ×6) + buzzer
- PCF8563 real-time clock with an on-board coin-cell holder; the cell is not fitted and is not supplied
- microSD card slot (SPI, power-switched 3.3 V rail)
- Power input options: 24 V DC or 85–265 V AC (single isolated input module)
- USB Type-C for programming and serial console (CP2102N, ESD-protected)
- Wi-Fi 2.4 GHz (pre-certified ESP32 radio module) and Bluetooth
- Optional Ethernet via on-board LAN8720 PHY (RMII, fixed pins)
- ESPHome pre-installed
- OTA updates (ESPHome + HTTP vendor-managed)
- Improv provisioning (BLE + USB Serial)
- DIN-rail mounting (9 DIN modules ≈ 158 mm)
- Modular architecture: MCU Board + Relay Board + USB Board

### Applications

The MiniPLC acts as a Modbus RTU master on its RS-485 bus. Each module below ships a ready-made ESPHome package; importing it is described step by step in [6.3 Connecting HomeMaster modules over RS-485](#63-connecting-homemaster-modules-over-rs-485), with a worked example.

| Module | Function | Repository |
|---|---|---|
| DIO-430-R1 | 4 × digital inputs + 3 × relays | [DIO-430-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/DIO-430-R1) |
| DIM-420-R1 | 2-channel MOSFET AC dimmer | [DIM-420-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/DIM-420-R1) |
| ENM-223-R1 | 3-phase energy & power-quality monitor | [ENM-223-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/ENM-223-R1) |
| ALM-173-R1 | 17 digital inputs + 3 relays, alarm logic (not a certified alarm system) | [ALM-173-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/ALM-173-R1) |
| AIO-422-R1 | 4 × analog inputs + 2 × analog outputs + 2 × RTD | [AIO-422-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/AIO-422-R1) |
| RGB-621-R1 | RGB + CCT LED controller (5 PWM + 1 relay) | [RGB-621-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/RGB-621-R1) |
| STR-3221-R1 | 32-channel staircase / architectural LED controller | [STR-3221-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/STR-3221-R1) |
| WLD-521-R1 | Multi-zone leak detection, valve control, pulse metering | [WLD-521-R1/](https://github.com/isystemsautomation/homemaster-dev/tree/site/WLD-521-R1) |

Any standard Modbus RTU slave device can also be connected. Refer to each module's own `README.md` for register maps and the recommended YAML package import.

## 3. Specifications

<!-- hm:specs:start -->
| Specification | Details |
|---|---|
| Microcontroller | ESP32-WROOM-32U-N16 (dual-core) |
| Storage | 16 MB flash on the module; microSD slot (SPI, power-switched 3.3 V rail), not used by the factory firmware |
| Power Input | 24 V DC nominal or 85–265 V AC, 47–63 Hz (L / N) |
| Power consumption | 150 mA @ 24 V DC (≈ 3.6 W), measured |
| RTC | RTC (PCF8563); backup battery holder, battery not fitted |
| Document revision | DS-MiniPLC Rev. B · 2026-09 · Hardware V1.0 |
| Digital Inputs | 4 × 24 V DC discrete inputs (DIx + GNDx), dry-contact closure (ISO1212 input receiver with IEC 61131-2 Type 3 characteristics; the channel is isolated from the controller, while the loop is wetted from the module's own +24VDC_FUSED rail, so there is no galvanic barrier between field and module); per-channel PTC fuse, TVS surge suppression, and EMI filtering |
| Relay outputs | 6 × SPDT (NO / C / NC); 3 A @ 250 VAC per contact (module limit) |
| Analog Inputs | 4 × 0–10 V, 16-bit (ADS1115) |
| Analog Outputs | 1 × 0–10 V, 12-bit (MCP4725) |
| Temperature Inputs | 2 × RTD (PT100/PT1000 via MAX31865), 2 × 1-Wire (DS18B20 compatible) |
| Display | 128 × 64 OLED (SH1106) |
| User Interface | 4 buttons, 16 LEDs: PWR ×1, user ×3 (U.1–U.3; U.3 is the status LED by default, reassignable), RX/TX ×2, DI ×4, relay ×6 |
| RS-485 | non-isolated RS-485 (MAX485; transceiver shares logic ground); half-duplex Modbus RTU, not galvanically isolated |
| Wi-Fi | Wi-Fi (ESP32) |
| Ethernet | Optional Ethernet (LAN8720 PHY) |
| USB | USB-C (ESD protected, CC detection, data to ESP32) |
| Operating temperature | 0 °C to +40 °C |
| Storage temperature | −10 °C to +55 °C |
| Relative humidity | 0–90 % RH, non-condensing |
| Ingress protection | IP20 (inside cabinet only) |
| Installation | Indoor control cabinet only; not for outdoor or exposed installation |
| Maximum altitude | 2000 m |
| Pollution degree | 2 |
| Dimensions | 158 × 90.6 × 67.3 mm (L × W × H) |
| DIN width | 9 modules (≈ 158 mm) |
| Mounting | 35 mm DIN rail |
| Enclosure | PC/ABS industrial enclosure |
| Terminal type | Fixed PCB screw terminals (DB129V-5.08 / DB129R-5.08), 5.08 mm pitch |
| Wire cross-section | 0.5–2.5 mm² (AWG 20–14) |
| Tightening torque | 0.5 Nm |
| Net weight | 515 g |
| Gross weight | 651 g |
| Pack size | 230 × 140 × 87 mm (L × W × H) |
<!-- hm:specs:end -->

![Mechanical Drawing](https://config.home-master.eu/MiniPLC/Images/dimension.png)

*Mechanical drawing: front and side view, dimensions in mm*

### 3.4 Temperature inputs

| Input | Sensor | Measuring range |
|---|---|---|
| RTD #1, RTD #2 | PT100 / PT1000 (MAX31865) | −200 … +850 °C (sensor range) |
| 1-Wire BUS #1, #2 | DS18B20 or compatible | −55 … +125 °C; ±0.5 °C in −10 … +85 °C (DS18B20 data) |

MAX31865 front end: 15-bit ADC, nominal resolution 0.03125 °C, total accuracy not worse than 0.5 °C (0.05 % of full scale) over the operating conditions, conversion time up to 21 ms, ±45 V input protection, with fault detection for an open or shorted sensor and for out-of-range voltage.

### 3.5 Reliability & protection

This section applies to **Analog (0–10 V)**, **Temperature (RTD / 1-Wire)**, and **RS-485** wiring. Use shielded, twisted constructions and bond shields correctly to reduce EMI and ground-loop issues.

#### General Routing Rules

- Route low-level signal cables (Analog / RTD / 1-Wire / RS-485) separately from mains, relay outputs, contactors, VFD motor cables, and power wiring.
- If crossing power cables is unavoidable, cross at **90°**.
- Keep cable runs as short as practical and avoid parallel runs with high-current conductors.

#### Analog (0–10 V) Cable

- Construction: twisted pair (Signal + GND) per channel.
- Conductor: 0.5–2.5 mm², stranded copper — the terminal range.
- Shielding: overall shield in a cabinet; individually shielded pairs in high-EMI installations.
- Bond the shield at the PLC end only — see Shield Grounding below.

#### RTD (PT100 / PT1000) Cable

- Construction: shielded multi-core for 2- and 3-wire; a shielded pair per lead pair for 4-wire.
- Conductor: 0.5–2.5 mm², stranded copper — the terminal range.
- In 2-wire mode the lead resistance is added to the measurement: keep the run short, or use 3- or 4-wire.
- Shielding: overall shield; individually shielded pairs where accuracy matters.

#### 1-Wire (DS18B20) Cable

- Construction: shielded 3-core (+5 V / DATA / GND).
- Conductor: 0.5–2.5 mm², stranded copper — the terminal range.
- High-EMI or long runs: shielded pairs with an overall shield.
- Topology: **daisy-chain (bus) only** — star wiring is not supported.
- Keep sensor stubs ≤ **0.5 m**.
- Maximum total bus length: **100 m** (DS18B20 with external power).
- Maximum recommended sensors per bus: **10**.

#### RS-485 Cable

- Construction: twisted pair for A/B.
- Characteristic impedance: **120 Ω** recommended.
- Shielding: overall shield in cabinets; individually shielded pairs + overall shield in high-EMI.
- Conductor: 0.5 mm² or larger, stranded copper.
- Cable must meet EN 50290-2-23 or an equivalent data-cable standard.
- Run COM to every node. Required, not optional: the RS-485 port is not galvanically isolated.

#### Shield Grounding

- Default: bond cable shields to cabinet **PE/EMC ground at the PLC end only** (single-end bonding).
- Do not connect shields to signal terminals (AI / AO / RTD / 1-Wire / RS-485 A/B/COM).
- If both ends are in equipotential-bonded cabinets, both-end bonding is permitted using proper 360° clamps.

## 4. Hardware & Interface

### 4.1 Diagrams & pinouts

![Pinout](https://config.home-master.eu/MiniPLC/Images/pinout.png)

*Module pinout — all 39 pins of the ESP32-WROOM-32U.*

![System block diagram](https://config.home-master.eu/MiniPLC/Images/block_diagram.png)

*System block diagram — what each terminal connects to, and over which bus.*

#### Power Input

> ⚠️ **Critical:** Exactly **ONE** power input may be used at a time. V+/0V and L/N must never be connected simultaneously.

| Input | Terminals | Range |
|---|---|---|
| 24 V DC | V+ / 0V | 24 V DC nominal |
| AC Mains | L / N | 85–265 V AC, 47–63 Hz |

![Power input](https://config.home-master.eu/MiniPLC/Images/wiring_power.png)

*24 V DC to V+ and 0V, or 85–265 V AC to L and N. Connect one supply only.*

Typical operating current: 150 mA @ 24 V DC (≈ 3.6 W), measured.
Upstream protection: external T0.5 A fuse or 0.5 A breaker on V+.

- Internal service fuse: **1.0 A** (soldered).
- AC input passes through an isolated AC/DC power module (MYRRA 47156) that generates the internal 24 V rail. That module is rated 24 V, 220 mA, 5 W, 79 % efficiency at Ta +50 °C.

#### Digital Input Wiring

![Digital inputs](https://config.home-master.eu/MiniPLC/Images/wiring_di.png)

*One potential-free contact per input, or several inputs with a common return to the module.*

#### Relay Output Wiring

> ⚠️ **External protection required:** Every relay output MUST be protected by an external fuse or circuit breaker, not more than **3 A per channel**. Relay output circuits are not internally fused.
>
> ⚠️ **Common protection:** If a single common fuse or breaker protects several channels, do **not** size it by summing the channel currents. The common device must still protect each channel, so its rating is not more than **3 A**.

> ⚠️ **Loads above 3 A or inductive / high-inrush loads** MUST be switched using an external contactor. The MiniPLC relay then drives the contactor coil, not the load directly.
>
> Capacitor motors: see [Safety](#51-safety-read-before-wiring).

![Relay outputs](https://config.home-master.eu/MiniPLC/Images/wiring_relay.png)

*A load up to 3 A on the contact, or a contactor coil when the load is larger or inductive.*

For inductive or DC loads, use appropriate suppression (RC snubbers, MOVs, or flyback diodes).

#### Analog Input Wiring (0–10 V)

![Analog inputs](https://config.home-master.eu/MiniPLC/Images/wiring_ai.png)

*One 0–10 V sensor, or several sensors sharing the single GND.*

- Reference: connect sensor 0 V to AI GND.
- Use a twisted pair (Signal + GND) for long runs.
- Keep AI wiring away from relay outputs, mains, and motor cables.

#### Analog Output Wiring (0–10 V)

![Analog output](https://config.home-master.eu/MiniPLC/Images/wiring_ao.png)

*0–10 V output to a drive or actuator, AO and GND as one pair.*

- Use a twisted pair (AO + AO GND) for long runs.
- Keep AO wiring away from power switching and motor cables.

#### RTD Sensor Wiring (PT100 / PT1000)

![RTD inputs](https://config.home-master.eu/MiniPLC/Images/wiring_rtd.png)

*2-wire, 3-wire and 4-wire PT100 or PT1000 on one channel.*

The sensor type (PT100 vs PT1000) and wiring mode (2/3/4-wire) are selected by on-board jumpers J-RTD/1 and J-RTD/2 — see [RTD Jumper Configuration](#rtd-jumper-configuration) below.

#### 1-Wire Sensor Wiring

![1-Wire bus](https://config.home-master.eu/MiniPLC/Images/wiring_1wire.png)

*Daisy-chained DS18B20 sensors on one bus, with stubs of 0.5 m or less.*

> ⚠️ **One sensor per bus by default.** The shipped configuration does not pin sensor addresses. With multiple sensors on the same 1-Wire bus, ESPHome reads the first sensor it discovers — assignment is non-deterministic across reboots. For multiple sensors per bus, set explicit `address:` values in YAML (visible in ESPHome logs at boot).

#### RS-485 / Modbus RTU


<!-- hm:rs485-order:begin -->
> **Terminal order differs across the HomeMaster range.**
> Always read the silkscreen - do not wire by habit from another module.
> On this module the order is **COM-B-A**.
> Swapping A and B damages nothing but the node will not communicate.
> COM is required on every node.
<!-- hm:rs485-order:end -->
All HomeMaster controllers and modules share the same RS-485 front end.

| Item | Value |
|---|---|
| Transceiver | MAX485CSA+T, half-duplex |
| Galvanic isolation | **None** — the transceiver shares the device's logic ground |
| Common-mode range | −7 V … +12 V referred to the device's own ground (MAX485 limit) |
| Terminals | A / B / COM |
| Surge protection | 3 × SMAJ6.8CA TVS (A–COM, B–COM, A–B) |
| Overcurrent | 2 × resettable PTC, 1.5 A hold, in series with A and B |
| EMI filtering | Common-mode choke on the A/B pair; COM referenced through 1 MΩ ∥ 4.7 nF |
| Idle state | Fail-safe biasing on board — do not add external bias resistors |
| Termination | 120 Ω at the two physical ends of the bus only |

**Bus wiring rules — apply to every device on the bus:**

- One twisted pair for A/B, 120 Ω characteristic impedance.
- Run **COM** to every node. Required, not optional: the ports are not isolated, and COM is what bounds the common-mode voltage the transceivers see.
- Prefer one power supply for the whole bus, distributed in star topology. With separate supplies, additionally tie the 0 V references together at a single point.
- Bond the cable shield to cabinet PE at one end only. Never land a shield on A, B or COM.
- Where the bus crosses into a different electrical installation with its own earthing reference — a utility or billing meter, another building, another cabinet's PE system — fit an external galvanic RS-485 isolator at that boundary. The on-board components are transient protection, not isolation, and will not survive a sustained ground-potential difference.

![RS-485 bus](https://config.home-master.eu/MiniPLC/Images/wiring_rs485.png)

*Modbus RTU on one twisted pair plus COM, with 120 Ω only at the two ends of the bus.*

#### GPIO map

All hardware-assigned GPIOs are listed below. Do not reassign reserved GPIOs in custom ESPHome YAML.

| GPIO | Function | User-configurable |
|---|---|---|
| GPIO36 | Digital Input #1 (24 V DC, module-wetted) | No — reserved |
| GPIO39 | Digital Input #2 (24 V DC, module-wetted) | No — reserved |
| GPIO34 | Digital Input #3 (24 V DC, module-wetted) | No — reserved |
| GPIO35 | Digital Input #4 (24 V DC, module-wetted) | No — reserved |
| GPIO32 | I²C SDA — OLED, RTC, ADC, DAC, PCF8574 | No — reserved |
| GPIO33 | I²C SCL — OLED, RTC, ADC, DAC, PCF8574 | No — reserved |
| GPIO17 | RS-485 UART TX | No — reserved |
| GPIO16 | RS-485 UART RX | No — reserved |
| GPIO5 | 1-Wire Bus 1 (D1 terminal) — strapping pin, must be HIGH at boot | No — reserved |
| GPIO4 | 1-Wire Bus 2 (D2 terminal) | No — reserved |
| GPIO2 | Buzzer (PWM via LEDC) — strapping pin | No — reserved |
| GPIO12 | SPI MISO — microSD + MAX31865 RTD | No — reserved |
| GPIO13 | SPI MOSI — microSD + MAX31865 RTD | No — reserved |
| GPIO14 | SPI SCLK — microSD + MAX31865 RTD | No — reserved |
| GPIO15 | SPI CS — microSD | No — reserved |
| GPIO1 | SPI CS — MAX31865 RTD #1 (TXD0 / CS_RTD1) | No — reserved |
| GPIO3 | SPI CS — MAX31865 RTD #2 (RXD0 / CS_RTD2) | No — reserved |
| GPIO23 | RMII MDC (Ethernet) | No — reserved (Ethernet) |
| GPIO18 | RMII MDIO (Ethernet) | No — reserved (Ethernet) |
| GPIO19 | RMII TXD0 (Ethernet) | No — reserved (Ethernet) |
| GPIO22 | RMII TXD1 (Ethernet) | No — reserved (Ethernet) |
| GPIO21 | RMII TXEN (Ethernet) | No — reserved (Ethernet) |
| GPIO26 | RMII RXD0 (Ethernet) | No — reserved (Ethernet) |
| GPIO25 | RMII RXD1 (Ethernet) | No — reserved (Ethernet) |
| GPIO27 | RMII CRS_DV (Ethernet) | No — reserved (Ethernet) |
| GPIO0 | RMII 50 MHz REF (Ethernet) — strapping pin | No — reserved (Ethernet) |

##### I²C addresses

| Address | Device |
|---|---|
| 0x20 | PCF8574 #A — buttons, user LEDs, status LED, relays #4–#6 |
| 0x21 | PCF8574 #B — relays #1–#3, user LEDs |
| 0x3C | SH1106 128 × 64 OLED |
| 0x48 | ADS1115 — analog inputs |
| 0x51 | PCF8563 — real-time clock |
| 0x60 | MCP4725 — analog output |

The bus runs at 400 kHz with `scan: true`, so every address above appears in the
ESPHome log at boot. A missing line there is a hardware fault, not a
configuration error.

##### PCF8574 Mapping

**PCF8574 #A (I²C 0x20)** — buttons, user LEDs, and status LED

| Pin | Signal | Function |
|---|---|---|
| P0 | BTN1 | Button #1 |
| P1 | BTN2 | Button #2 |
| P2 | BTN3 | Button #3 |
| P3 | BTN4 | Button #4 |
| P4 | LED1 | User LED #1 (Relay #6 control in default firmware) |
| P5 | LED2 | User LED #2 (Relay #5 control in default firmware) |
| P6 | LED3 | User LED #3 (Relay #4 control in default firmware) |
| P7 | LED_STATUS | User LED U.3 (status by default, reassignable) |

**PCF8574 #B (I²C 0x21)** — relays #1–#3 and user LEDs

| Pin | Signal | Function |
|---|---|---|
| P0 | Relay #3 | SPDT relay output |
| P1 | Relay #2 | SPDT relay output |
| P2 | Relay #1 | SPDT relay output |
| P3 | LED #2 | User LED |
| P4 | LED #3 | User LED |

> ℹ️ Relays #4, #5, #6 share PCF8574 #A pins P6, P5, P4 with the user LEDs U.3 / U.2 / U.1 silkscreen labels — they are the same physical signal lines driving both the relay coil and the front-panel relay-status LED.

#### RTD jumper configuration

> **CS pins (from MiniPLC.eprj2).** `TXD0` / `CS_RTD1` → **GPIO1** (RTD1); `RXD0` / `CS_RTD2` → **GPIO3** (RTD2). A 2026-09-17 README note that swapped these was wrong; the schematic net names and the `.eprj2` agree with GPIO1 = RTD1, GPIO3 = RTD2. Both channels ship as **PT100, 2-wire**.

The MiniPLC includes **two MAX31865 RTD interface ICs** for direct connection of **PT100 and PT1000 sensors** in **2-, 3-, or 4-wire** configurations.

RTD configuration jumpers sit on the **field/RTD front-end** for each channel (**J - RTD/1**, **J - RTD/2**). Each block has eight positions **J1–J8**. Factory default is **PT100** and **2-wire** on both channels. Use the table below when changing sensor type or wiring topology.

![RTD jumper blocks](https://config.home-master.eu/MiniPLC/Images/jumpers.png)

*RTD jumper blocks.*

##### Factory configuration (as shipped)

Both channels: **PT100, 2-wire**.

| Jumper | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| State | **ON** | **ON** | **OFF** | **OFF** | **ON** | **ON** | **OFF** | **ON** |

##### Jumper logic (per channel, J-RTD/1 and J-RTD/2)

| Mode | J1 | J2 | J3 | J4 | J5 | J6 | J7 | J8 |
|---|---|---|---|---|---|---|---|---|
| **PT100** | — | ON | OFF | — | — | ON | OFF | — |
| **PT1000** | — | OFF | ON | — | — | OFF | ON | — |
| **2-wire** | ON | — | — | OFF | ON | — | — | ON |
| **3-wire** | OFF | — | — | ON | OFF | — | — | ON |
| **4-wire** | OFF | — | — | OFF | ON | — | — | OFF |

Jumpers **J1, J4–J5 and J8** select wiring mode. Jumpers **J2–J3 and J6–J7** select sensor type. The full pattern must be set consistently.

##### Terminal mapping (per RTD block)

| Terminal | Signal |
|---|---|
| 1 | FORCE+ |
| 2 | RTDIN+ |
| 3 | RTDIN− |
| 4 | FORCE− |

##### How to change sensor type or wiring

1. Power OFF the MiniPLC.
2. Set jumpers J1–J8 per the logic table above.
3. Update ESPHome YAML for both the sensor type and the reference resistance, and set `wires` (2, 3, or 4):
   - **PT100** (factory jumpers): `rtd_nominal_resistance: 100 Ω` and `reference_resistance: 400 Ω`.
   - **PT1000** (J2/J3 and J6/J7): the jumpers put 3.6 kΩ in series with the 400 Ω reference (R1 400 Ω + R2 3.6 kΩ for channel 1; R3/R4 for channel 2), so set `rtd_nominal_resistance: 1000 Ω` **and** `reference_resistance: 4000 Ω`.
4. Power ON and verify temperature readings.

**Fixed by hardware:** MAX31865 IC, SPI pins, CS pins (RTD1 = GPIO1, RTD2 = GPIO3), reference resistor network, terminal order.

**Configurable in YAML:** sensor type (`rtd_nominal_resistance` + matching `reference_resistance`), wiring mode (`wires: 2/3/4`), update interval, filters, alarm thresholds.

#### Optional Ethernet (LAN8720)

The LAN8720 PHY and the RJ45 socket are fitted on every MiniPLC. "Optional" refers to the firmware, not the hardware: Ethernet is **not enabled in the factory firmware** — Wi-Fi is used by default, and the `ethernet:` block ships commented out in `miniplc.yaml`.

ESPHome does not allow `wifi:` and `ethernet:` to be enabled at the same time, so switching to Ethernet means **replacing** the Wi-Fi setup, not adding to it.

To enable Ethernet, after taking control of the device:

1. Add the `ethernet:` block:

```yaml
   ethernet:
     type: LAN8720
     id: eth_phy
     mdc_pin: GPIO23
     mdio_pin: GPIO18
     clk_mode: GPIO0_OUT
     phy_addr: 1
```

2. Remove (or comment out) all Wi-Fi-related blocks:
   - `wifi:`
   - `improv_serial:`
   - `esp32_improv:`
   - `wifi_signal` sensor under `sensor:`
   - `wifi_info` text sensor under `text_sensor:`

The `api:`, `ota:`, `update:`, `dashboard_import:` and all other non-Wi-Fi
components continue to work over Ethernet without changes. (Factory firmware
**1.1.0** no longer includes `web_server:` — see changelog.)

> **Ethernet and provisioning (1.1.0):** a working Ethernet link satisfies the
> network side of provisioning. There is no BLE / Serial Improv step on the
> Ethernet factory variant (`config-eth.yaml`). The device is considered
> provisioned once it has network connectivity and the API encryption key is
> established (Take control / adoption). The **15-minute** window and
> **power-cycle to reopen** behaviour are the same as on Wi-Fi.

> ⚠️ After switching to Ethernet you lose Wi-Fi provisioning via Improv. To go back, restore the Wi-Fi blocks and remove the `ethernet:` block.

### 4.2 Connectors & terminal map

- Terminal type: fixed PCB screw terminals (DB129V-5.08 / DB129R-5.08), 5.08 mm pitch — not pluggable.
- Wire cross-section: 0.5–2.5 mm² (AWG 20–14), solid or stranded copper (within the terminal part rating).
- Use ferrules for stranded wire. Tightening torque: 0.5 Nm.
- All wiring terminals must be protected against accidental contact by an insulating front plate, wiring duct, or terminal cover. **Exposed live terminals are not permitted.**

![Terminal map](https://config.home-master.eu/MiniPLC/Images/terminal_map.png)

*Both terminal rows with position numbers. Red marks mains, blue SELV, grey
returns and references.*

<!-- hm:terminal-map:begin -->

**Top row** (220Vac | 24Vdc | 1-WIRE/1 | 1-WIRE/2 | RELAY1-6)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | L | POWER_AC | AC line (MAINS) |
| 2 | N | POWER_AC | AC neutral (MAINS) |
| 3 | V+ | POWER_DC | 24 V DC input |
| 4 | 0V | POWER_DC | 24 V DC return |
| 5 | +5V | BUS1 | 1-Wire bus 1 supply |
| 6 | D | BUS1 | 1-Wire bus 1 data |
| 7 | Gnd | BUS1 | 1-Wire bus 1 ground |
| 8 | +5V | BUS2 | 1-Wire bus 2 supply |
| 9 | D | BUS2 | 1-Wire bus 2 data |
| 10 | Gnd | BUS2 | 1-Wire bus 2 ground |
| 11 | NO | RELAY1 | Relay 1 normally open |
| 12 | C | RELAY1 | Relay 1 common |
| 13 | NC | RELAY1 | Relay 1 normally closed |
| 14 | NO | RELAY2 | Relay 2 normally open |
| 15 | C | RELAY2 | Relay 2 common |
| 16 | NC | RELAY2 | Relay 2 normally closed |
| 17 | NO | RELAY3 | Relay 3 normally open |
| 18 | C | RELAY3 | Relay 3 common |
| 19 | NC | RELAY3 | Relay 3 normally closed |
| 20 | NO | RELAY4 | Relay 4 normally open |
| 21 | C | RELAY4 | Relay 4 common |
| 22 | NC | RELAY4 | Relay 4 normally closed |
| 23 | NO | RELAY5 | Relay 5 normally open |
| 24 | C | RELAY5 | Relay 5 common |
| 25 | NC | RELAY5 | Relay 5 normally closed |
| 26 | NO | RELAY6 | Relay 6 normally open |
| 27 | C | RELAY6 | Relay 6 common |
| 28 | NC | RELAY6 | Relay 6 normally closed |

**Bottom row** (AI 0-10V | AO 0-10V | RTD/1 | RTD/2 | DI 24Vdc | RS-485)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | GND | ANALOG_INPUT | Common return for AI1-AI4 |
| 2 | AI1 | ANALOG_INPUT | Analog input 1, 0-10 V |
| 3 | AI2 | ANALOG_INPUT | Analog input 2, 0-10 V |
| 4 | AI3 | ANALOG_INPUT | Analog input 3, 0-10 V |
| 5 | AI4 | ANALOG_INPUT | Analog input 4, 0-10 V |
| 6 | AO | ANALOG_OUTPUT | Analog output, 0-10 V |
| 7 | GND | ANALOG_OUTPUT | Analog output return |
| 8 | 1 | RTD1 | RTD 1 terminal 1 |
| 9 | 2 | RTD1 | RTD 1 terminal 2 |
| 10 | 3 | RTD1 | RTD 1 terminal 3 |
| 11 | 4 | RTD1 | RTD 1 terminal 4 |
| 12 | 1 | RTD2 | RTD 2 terminal 1 |
| 13 | 2 | RTD2 | RTD 2 terminal 2 |
| 14 | 3 | RTD2 | RTD 2 terminal 3 |
| 15 | 4 | RTD2 | RTD 2 terminal 4 |
| 16 | GND | DI1 | DI1 return |
| 17 | I.1 | DI1 | DI1 input |
| 18 | GND | DI2 | DI2 return |
| 19 | I.2 | DI2 | DI2 input |
| 20 | GND | DI3 | DI3 return |
| 21 | I.3 | DI3 | DI3 input |
| 22 | GND | DI4 | DI4 return |
| 23 | I.4 | DI4 | DI4 input |
| 24 | COM | RS485 | RS-485 signal reference |
| 25 | B | RS485 | RS-485 data - |
| 26 | A | RS485 | RS-485 data + |

**Ports & service interfaces**

| Id | Type | Note |
|----|------|------|
| ETHERNET | RJ45 |  |
| SD card |  |  |
| USB-C |  |  |
| ANTENNA | SMA |  |
| DISPLAY |  | on-board screen with four navigation buttons |

**Housing notes**

- Analog inputs share one GND, printed first.
- ONE analog output (AO + GND), not two.
- Two 1-Wire buses on separate blocks, 1-WIRE/1 and 1-WIRE/2.
- Dual supply, 230 V AC or 24 V DC.
- Only module in the range with Ethernet.

<!-- hm:terminal-map:end -->

### 4.3 Front panel — buttons & LEDs



#### LEDs

The device has 16 LEDs total on the front panel: **PWR**, **U.1–U.3** (user; U.3 is the status LED by default, reassignable), **RX**, **TX**, **DI×4**, and **R×6**.

| LED | Behaviour | Meaning |
|---|---|---|
| PWR | Solid ON | Device is powered |
| RX / TX | Activity | RS-485 / Modbus traffic |
| DI 1–4 | Solid ON when input is active | Digital input state mirror |
| R 1–6 | Solid ON when relay energised | Relay output state mirror |
| U.1, U.2, U.3 | Firmware-controlled | User-assignable via ESPHome YAML. U.3 is the status LED by default, reassignable |
| U.3 (default) | Off | Normal operation — no warning or error |
| U.3 (default) | Slow blink (~1 Hz) | Warning active. Warnings include Wi-Fi disruption and the native API being present with **no client connected** |
| U.3 (default) | Fast blink | Error found during setup |
| U.3 (default) | Blink pattern | OTA update in progress |

> U.3 is a user LED. The default firmware uses it as the ESPHome `status_led` on
> PCF8574 #A pin **P7**; it can be reassigned. Default patterns follow the
> ESPHome `status_led` component (off = OK, slow blink = warning, fast blink =
> setup error).

#### Display

The 128 × 64 OLED (SH1106, I²C `0x3C`, rotated 180°) is driven by the factory
firmware and refreshes once a second. It shows two things and nothing else:

- **HOMEMASTER** in small type, centred at the top.
- The **time**, `HH:MM`, in large type across the lower half, read from the
  on-board PCF8563 clock.

The display is not a menu and the four buttons do not navigate it. To put your
own content on it, edit the `display:` lambda in your YAML after taking control.
Time comes from the RTC, which is synchronised from Home Assistant on every
connect — see [10.2 Real-time clock (RTC) battery](#102-real-time-clock-rtc-battery).

#### Buzzer

A piezo buzzer sits on **GPIO2** (LEDC PWM). It is exposed to Home Assistant as
the **Buzzer** switch and is silent unless that switch is turned on: the factory
firmware sounds it for no event of its own — no alarm, no boot tone, no error
beep. Turning the switch on drives 2441 Hz at 75 % duty until it is turned off.
Use it from an automation when you want an audible signal.

#### microSD slot

The slot is wired to the SPI bus with chip select on **GPIO15**, on a
power-switched 3.3 V rail. **The factory firmware does not use it** — there is no
SD component in `miniplc.yaml`, and no card is required for the device to run.
The slot is there for your own YAML, for example local data logging. Nothing in
this manual depends on a card being fitted.

#### Buttons (GPIO via PCF8574 #A)

The 4 front-panel buttons are exposed as binary sensors in ESPHome (`button_1` through `button_4`). Default behaviour: read-only input — pressing each triggers the matching binary sensor.

You can add automations in ESPHome or Home Assistant to assign actions (e.g., toggle a relay, restart device, trigger a scene).

## 5. Getting Started

### 5.1 Safety *(read before wiring)*

> ⚠️ **Safety — read before installation:**
> - **L / N terminals carry hazardous mains voltage.** Installation by qualified personnel only.
> - **Use only ONE power input at a time** (24 V DC at V+/0V, OR 85–265 V AC at L/N). Never connect multiple power inputs simultaneously.
> - **Disconnect all power before wiring changes.**
> - Relay outputs are **not internally fused**. Protect every channel with an external fuse or breaker, not more than **3 A per channel**.
> - If several channels share one common breaker, its rating is **not** the sum of the channel currents. The common device must still protect each channel — so not more than **3 A**.
> - Loads above 3 A or inductive/high-inrush loads MUST be switched using an external contactor; the MiniPLC relay acts as a control signal.
>
> ⚠️ **Capacitor motors (roller shutters, blinds, awnings, gate and garage tubular
> motors) must NOT be connected directly to the relay outputs.** Each relay contact
> carries a 275 V arc-suppression varistor. While one direction runs, the motor's
> phase-shift capacitor raises the voltage across the open contact of the other
> direction above 330 V; the varistor conducts continuously and is destroyed within
> seconds, regardless of motor current. Drive such motors through an interposing
> relay or contactor with ≥ 400 V contacts and **no RC or varistor across the
> contacts**; the MiniPLC relay switches the interposing relay coil only. Follow the
> motor manufacturer's rules: the same phase for UP and DOWN, never UP and DOWN
> simultaneously, direction change through OFF with a pause of at least 0.5 s.
>
> - Install inside a closed control cabinet only. Protect all terminals from accidental contact.
> - **24 V DC input** is SELV (Safety Extra-Low Voltage).
> - Follow local electrical code.

### 5.2 What you need

- A 35 mm DIN rail inside a closed, ventilated control cabinet.
- One power source: a 24 V DC SELV supply, **or** a mains feed through an MCB. Never both at once.
- A computer with Chrome or Edge for Wi-Fi provisioning, and a USB-C cable if you provision over serial.
- Home Assistant reachable on the same subnet, with ESPHome installed.

- Device and Home Assistant must be on the **same subnet**.
- **mDNS** must be functional on the network for auto-discovery. In VLAN setups, configure an mDNS repeater or use a static IP assigned via ESPHome YAML.
- ESPHome API uses **TCP port 6053**. Ensure this port is not blocked by firewall rules between the device and Home Assistant.
- Vendor-managed OTA updates require outbound **HTTPS (port 443)** access to GitHub Pages from the device.

### 5.3 Power notes

Exactly one power input may be connected at a time: 24 V DC at V+/0V, **or** 85–265 V AC at L/N. Connecting both at once is not permitted.

Typical operating current is 150 mA at 24 V DC, about 3.6 W, measured. Fit an external T0.5 A fuse or a 0.5 A breaker upstream of V+. The internal 1.0 A service fuse is soldered and is not a field-replaceable part. On the AC input the supply passes through an isolated AC/DC module that generates the internal 24 V rail.

The 24 V DC input is SELV. Mains terminals L and N are not. See [5.1 Safety](#51-safety-read-before-wiring).

### 5.4 Step-by-step



#### DIN rail mounting

- Mount on 35 mm DIN rail. The device occupies 9 DIN modules (≈ 158 mm width).
- Install only inside a ventilated control cabinet.
- The cabinet must include a protective front plate covering all terminals and a closing protective door.
- Not suitable for outdoor or exposed installation.

#### Opening the enclosure

The white top cover is held by latches on both sides of the unit; release them and lift off the cover to access the board (RTC battery holder, RTD jumpers, microSD).

#### Wi-Fi provisioning and adoption

From firmware **1.1.0** the factory image ships with an encrypted native API and a
timed provisioning window (EN 18031-1 / RED Art. 3(3)(d)). Commissioning has two
stages: put the device on the network, then adopt it so each unit gets its own API
encryption key. No key is baked into the published factory binary — that binary is
identical for every unit and downloadable by anyone, so a baked-in key would be
public.

##### 1. Wi-Fi provisioning

Primary setup is **Improv** via [improv-wifi.com](https://improv-wifi.com) in Chrome or Edge, over BLE or USB Serial.

> **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial — a bug in the site's Improv SDK, not in the device. If it doesn't work, use https://web.esphome.io in Chrome or Edge: connect the device with a USB-C cable → **Connect** → select "CP2102N USB to UART Bridge Controller" → **Configure Wi-Fi**. Do not click Install.

Details: [Wi-Fi provisioning and adoption](#wi-fi-provisioning-and-adoption).

##### 2. Provisioning window (15 minutes)

After power-on the device accepts initial configuration for **15 minutes**. When the
window closes:

- new native API clients are refused
- BLE Improv stops accepting credentials

**Power-cycle the device** to reopen the window for another 15 minutes. Serial
provisioning over USB continues to work regardless, because it requires physical
access (unless RTD sensors have claimed GPIO1/GPIO3 — see [Enabling RTD sensors in YAML](#83-enabling-rtd-sensors-in-yaml)).

##### 3. Take control / adoption

The device appears in ESPHome Device Builder as `homemaster-miniplc-<mac>` running
`homemaster.miniplc 1.2.0`. Press **Take control** to import the full configuration
into your dashboard. That step generates the **API encryption key** and **OTA
password** for this device.

##### 4. Encryption key — save it

Each device gets its own key at commissioning. Save it — you need it when moving
the device to another Home Assistant instance or re-adding it after removal. You
can retrieve it later from **Device info → Show encryption key**.

The MiniPLC supports **Improv Wi-Fi provisioning** (BLE or USB Serial) via
[improv-wifi.com](https://improv-wifi.com) in Chrome or Edge. If Wi-Fi credentials
change later, power-cycle the device to reopen the 15-minute provisioning window,
then provision again with Improv over BLE or USB.

##### Improv Wi-Fi setup

You can provision Wi-Fi via either **Bluetooth (BLE)** or **USB-C (Serial)** — pick whichever is convenient.

1. Power on the device.
2. Open <https://improv-wifi.com> in Chrome or Edge (desktop or mobile).

   > **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial — a bug in the site's Improv SDK, not in the device. If it doesn't work, use https://web.esphome.io in Chrome or Edge: connect the device with a USB-C cable → **Connect** → select "CP2102N USB to UART Bridge Controller" → **Configure Wi-Fi**. Do not click Install.

3. Click **Connect device** and choose:
   - **Bluetooth LE** — pair with the device wirelessly (recommended for devices already mounted in a cabinet).
   - **USB Serial** — connect a USB-C cable from the MiniPLC to your computer.
4. Enter your Wi-Fi SSID and password, press **Connect**.
5. Wait a few seconds — the device joins your Wi-Fi.

ℹ️ BLE Improv provisioning is open (`authorizer: none`) until the device successfully connects to Wi-Fi for the first time. Provision in a private location and avoid leaving an un-provisioned device powered on within BLE range of untrusted devices.

After Wi-Fi connects, complete adoption as described in
[Wi-Fi provisioning and adoption](#wi-fi-provisioning-and-adoption) (**Take control**,
encryption key).

### 5.5 Verify

With the device powered and adopted, you should see all of the following:

- **PWR** solid on.
- **U.3** off. A slow blink means a warning is active — most often no API client connected yet.
- The device listed in Home Assistant under Settings → Devices & Services → ESPHome.
- Each **DI** LED following its input when you close the contact.
- Each **R** LED following its relay when you toggle the switch entity in Home Assistant.
- **RX** and **TX** blinking once expansion modules are polled on the RS-485 bus.

If any of these is missing, go to [10.3 Common issues](#103-common-issues).

## 6. Configuration

The MiniPLC has no browser configuration tool. It runs ESPHome and is configured
in YAML. The expansion modules in the range have a WebConfig page instead — that
difference matters when you set module addresses, below.

### 6.1 Where the configuration lives

The configuration that ships on the device is published beside the firmware:
[miniplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/MiniPLC/Firmware/miniplc.yaml).
You do not edit that file. You take a copy of it into your own ESPHome dashboard
and edit the copy:

1. Finish [commissioning](#wi-fi-provisioning-and-adoption) so the device is adopted.
2. In ESPHome Device Builder press **Take control**. The full configuration is
   imported into your dashboard as `homemaster-miniplc-<mac>.yaml`.
3. Edit that file, press **Install**, and choose OTA.

> ⚠️ `import_full_config: true` in the `dashboard_import:` block overwrites your
> local edits on every dashboard import. After the first successful import set it
> to `false`, or remove the `dashboard_import:` block, if you want to keep your
> changes.

> ⚠️ Keep the `http_request:`, `ota: platform: http_request` and `update:` blocks
> if you want vendor-managed updates to keep working. Remove them and the device
> updates only over ESPHome OTA or USB.

### 6.2 What is already configured

The shipped configuration brings up the hardware so you do not have to:

| Block | What it sets up |
|---|---|
| `esp32:` | ESP32, ESP-IDF framework |
| `wifi:` + `esp32_improv:` + `improv_serial:` | Wi-Fi and Improv provisioning over BLE and USB |
| `api:` with `encryption:` and `provisioning:` | Encrypted native API, 15-minute provisioning window |
| `i2c:` | `bus_a` on GPIO32 / GPIO33 at 400 kHz, with `scan: true` |
| `spi:` | MISO GPIO12, MOSI GPIO13, CLK GPIO14 |
| `uart:` | `uart_modbus` on GPIO17 / GPIO16 at 19200 baud |
| `pcf8574:` ×2, `ads1115:`, `mcp4725`, `pcf8563`, `display:` | All on-board peripherals |
| `binary_sensor:`, `switch:`, `sensor:`, `fan:`, `output:` | DI ×4, buttons ×4, relays ×6, user LEDs, buzzer, AI ×4, AO |
| `status_led:` | U.3 on PCF8574 #A pin P7 |

Analog inputs are polled every **60 s** by default (`update_interval: 60s` on each
`ads1115` sensor). If you need faster readings, lower it in your own YAML.

Optional features ship **commented out** — 1-Wire sensors, MAX31865 RTD inputs and
the `ethernet:` block. Uncomment and adjust to enable. See
[8.3 Enabling RTD sensors in YAML](#83-enabling-rtd-sensors-in-yaml),
[8.4 Enabling 1-Wire sensors in YAML](#84-enabling-1-wire-sensors-in-yaml) and
[Optional Ethernet (LAN8720)](#optional-ethernet-lan8720).

### 6.3 Connecting HomeMaster modules over RS-485

This is the MiniPLC's main job: it is the Modbus RTU **master** for the expansion
range. The bus is already wired up in the shipped firmware as `uart_modbus`; what
you add is a `modbus:` block and one package per module.

#### Bus parameters

| Parameter | Value |
|---|---|
| Baud rate | 19200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Terminals | A / B / COM — order on this module is **COM-B-A** |
| Termination | 120 Ω at the two physical ends of the bus only |

Every module on the bus must use the same parameters. Wiring rules are in
[RS-485 / Modbus RTU](#rs-485--modbus-rtu).

#### Procedure

1. **Set the module's address.** Expansion modules carry a WebConfig page; set a
   unique Modbus address there before putting the module on the bus. Two modules
   at the same address will not both answer.
2. **Wire A, B and COM** to the module, respecting the silkscreen on each board —
   the terminal order is not the same across the range.
3. **Fit 120 Ω** at the two ends of the bus, and nowhere else.
4. **Power up** and check the ESPHome log. A module that answers appears in the
   `[modbus]` traffic; one that does not logs a timeout.
5. **Import the module's package** into your YAML, as below, and install.

#### Worked example — one DIO-430-R1 at address 4

```yaml
uart:
  id: uart_modbus
  tx_pin: 17
  rx_pin: 16
  baud_rate: 19200
  parity: NONE
  stop_bits: 1

modbus:
  id: modbus_bus
  uart_id: uart_modbus
  turnaround_time: 100ms
  send_wait_time: 250ms

packages:
  dio1:
    url: https://github.com/isystemsautomation/homemaster-dev
    ref: main
    files:
      - path: DIO-430-R1/Firmware/v0.2.0/default_dio_430_r1_plc/default_dio_430_r1_plc.yaml
        vars:
          dio_prefix: "DIO#1"
          dio_id: dio_1
          dio_address: 4       # the address set in the module's WebConfig
    refresh: 1d
```

For a second module, duplicate the `dio1:` block as `dio2:` with its own
`dio_id`, `dio_prefix` and `dio_address`. Each module's own README carries its
package path, its register map and a manual mapping example if you would rather
write the entities yourself.

> ⚠️ **Set `turnaround_time` and `send_wait_time` explicitly.** ESPHome
> **2026.7.0** raised the Modbus client defaults to 600 ms and 2000 ms. At those
> values the bus carries roughly **1.5 transactions per second** whatever the baud
> rate, because the controller stays silent for 600 ms after every response. Two
> modules on one bus become sluggish; with three or more, a module can stop being
> polled altogether — with no timeout and no CRC error in the log. The MiniPLC
> requires ESPHome 2026.7.0 or newer, so this applies to every installation. The
> two lines in the example restore the previous behaviour.

#### How many modules, and how far

Two different limits apply, and the one you hit first is almost never the
electrical one.

**Polling — the limit that matters.** Seven to ten modules per controller is the
practical working point for a HomeMaster bus. Every module's registers are read
in turn over one half-duplex line, so each module you add lengthens the cycle for
all the others. Beyond ten, split the installation across more than one
controller rather than lengthening the bus.

**Electrical.** RS-485 budgets a bus at **32 unit loads**. The number of devices
that allows depends on each device's unit load: the MiniPLC's MAX485 is a
full-unit-load transceiver, not one of the reduced-load parts, so it counts as
one. Check the unit load of anything else you put on the line.

**Length.** At 19200 baud the cable is not the constraint in a building
installation; termination, the COM reference and separation from power wiring
are. Keep the bus to one trunk with short spurs, terminate only at the two ends,
and run COM to every node.

Any standard Modbus RTU slave can be added the same way, with a
`modbus_controller:` block of your own.

### 6.4 Configuring the inputs and outputs

Everything below is edited in **your** copy of the configuration, after
**Take control**. The shipped `miniplc.yaml` is the starting point, not the file
you edit.

#### Digital inputs

The four inputs are plain `binary_sensor` entries on GPIO36, GPIO39, GPIO34 and
GPIO35. Two things are usually wanted:

```yaml
binary_sensor:
  - platform: gpio
    id: di_1
    name: "DI #1"
    pin:
      number: GPIO36
      inverted: true          # closed contact reads ON
    filters:
      - delayed_on: 20ms      # debounce a mechanical contact
      - delayed_off: 20ms
```

`inverted: true` flips the sense of the contact. The `delayed_on` / `delayed_off`
filters are the debounce: raise them if a worn contact chatters, but keep them
below the shortest pulse you need to catch.

#### Relay outputs

The six relays are GPIO switches on the two PCF8574 expanders. What the relay
does at power-on is set by `restore_mode`:

```yaml
switch:
  - platform: gpio
    id: relay_1
    name: "RELAY #1"
    restore_mode: RESTORE_DEFAULT_OFF
    pin:
      pcf8574: pcf8574_hub_b
      number: 2
      mode:
        output: true
      inverted: true
```

| `restore_mode` | After a power cut the relay comes back |
|---|---|
| `RESTORE_DEFAULT_OFF` | in its previous state; off the first time ever |
| `RESTORE_DEFAULT_ON` | in its previous state; on the first time ever |
| `ALWAYS_OFF` | always off, whatever it was |
| `ALWAYS_ON` | always on, whatever it was |

The shipped configuration sets none of these, so the ESPHome default applies and
the relays come up **off**. Choose deliberately for anything that must fail safe.

#### Analog inputs

Each input is an `ads1115` sensor. The `multiplexer` and the `× 3` filter map the
0–10 V terminal to the chip's input range — leave both alone. The two things
worth changing are how often it reads and how much it smooths:

```yaml
sensor:
  - platform: ads1115
    id: ai_1
    ads1115_id: ads1115_hub
    multiplexer: 'A3_GND'
    gain: 6.144
    name: "AI 1"
    update_interval: 10s      # shipped value is 60s
    filters:
      - multiply: 3
      - median:
          window_size: 5
```

**The shipped `update_interval` is 60 s.** A sensor that seems to lag is usually
this and not the wiring.

#### Analog output

The 0–10 V output is an MCP4725 exposed as a `fan` so it appears in Home
Assistant with a percentage slider. To drive it from an automation, set the fan
speed; 100 % is 10 V.

#### User LEDs and the buzzer

U.1, U.2 and U.3 are GPIO switches on the expanders. **U.3 is the status LED by
default** — reassign `status_led:` to another pin before you use U.3 for your own
purpose, or the firmware will keep writing to it.

The buzzer is a template switch on GPIO2. Turn it on from an automation for an
audible signal; it is silent otherwise.

### 6.5 Modbus addresses

Every module on the bus needs its own address. Get this right before wiring, and
keep a written list — an address clash does not announce itself, it just means
one module never answers.

| | |
|---|---|
| Valid range | **1 – 247** |
| Factory address | **3** on every expansion module |
| Baud rates | 9600, 19200, 38400, 57600, 115200 — the MiniPLC's bus runs at **19200** |
| Frame | 8 data bits, no parity, 1 stop bit |

**Every module ships on address 3.** Two un-addressed modules on one bus will
both try to answer. Address them one at a time, before they go on the line.

#### Setting an address

Over USB-C, on the module's own WebConfig page — this is the way to do it for a
module you have in your hand. Connect the module to a computer, open WebConfig,
set the Modbus address and baud rate, save.

Over Modbus, for a module already installed and reachable: write holding
register **3** (`MB_ADDR`) and, if needed, holding register **4** (`MB_BAUD`).
The change takes effect immediately, so the current connection drops and you
reconnect at the new address. Pulse coil **6** (`SAVE_CFG`) to store it and coil
**7** (`REBOOT`) if the module needs restarting. Each module's own README carries
its register map.

#### Keeping the plan

Write the addresses down with the installation, not only in the YAML. A useful
habit is to leave gaps — 11, 12, 13 for lighting, 21, 22 for shutters — so a
module added later does not force a renumber.

| Address | Module | Where |
|---|---|---|
| 11 | DIO-430-R1 | hallway cabinet |
| 12 | DIM-420-R1 | hallway cabinet |
| 21 | STR-3221-R1 | stairwell |

### 6.6 Backup, and getting back to a known state

#### What to keep a copy of

- **Your YAML.** This is the real backup: with it, a replacement unit is a flash
  and an install away. Keep it where your Home Assistant configuration is backed
  up, or in version control.
- **The API encryption key**, generated for this device at Take control. You need
  it to add the device to a different Home Assistant instance, or to add it again
  after removing it. It can be read later from the device page in Home Assistant,
  under **Device info → Show encryption key**, while the device is still adopted.
- **The OTA password**, generated at the same time.
- **The module addresses** on the RS-485 bus, as above.

A Home Assistant backup covers the ESPHome dashboard, and therefore your YAML, if
ESPHome runs as a Home Assistant add-on. If you run ESPHome elsewhere, back it up
yourself.

#### There is no factory-reset button

The MiniPLC has no reset combination and no reset entity: nothing on the device
erases its configuration. What you can do instead:

- **Change the Wi-Fi network** — re-provision over USB-C with Improv at any time.
  The serial path works regardless of the state the device is in.
- **Move the device to another Home Assistant** — add it there with its
  encryption key; no reset is needed.
- **Return it to the factory image** — reflash over USB-C, which erases what was
  on it. See [9.3 Recovery](#93-recovery--usb-flashing-of-the-factory-image).

## 7. Modbus role

The MiniPLC publishes no Modbus register map of its own. It is the **master** on the RS-485 bus: the shipped firmware exposes the UART as `uart_modbus` and leaves the `modbus_controller:` blocks to the integrator, so the register map that matters is the one belonging to each expansion module on the bus. Those are documented in each module's own README.

Onboard I/O is not reached over Modbus at all — it is exposed to Home Assistant through the native ESPHome API, with no register mapping in between. See [8. ESPHome / Home Assistant Integration](#8-esphome--home-assistant-integration).

## 8. ESPHome / Home Assistant Integration

After Wi-Fi provisioning, the device appears automatically in:

- **ESPHome Dashboard** — for configuration and logs.
- **Home Assistant** — under Settings → Devices & Services → ESPHome.

Click **Take control** in ESPHome Device Builder to import the full configuration,
establish the per-device API encryption key, and manage firmware yourself. See
[Wi-Fi provisioning and adoption](#wi-fi-provisioning-and-adoption).

### 8.1 Note on taking control

After taking control, vendor-managed OTA updates stop working unless you keep the `http_request`, `ota: platform: http_request`, and `update` blocks from the original configuration in your YAML.

If you remove these blocks, update via ESPHome OTA or USB instead.

⚠️ `import_full_config: true` in the `dashboard_import:` block will overwrite any local edits to your YAML on every dashboard import. After your first successful import, set it to `false` (or remove the `dashboard_import:` block entirely) if you want to keep custom changes.

#### ESPHome compatibility

- Minimum ESPHome version for firmware **1.2.0**: **2026.7.0** (`esphome.min_version`)

### 8.2 Entities exposed

<details>
<summary>Click to expand full entity reference table</summary>

| Entity | Type | Default | Description |
|---|---|---|---|
| ESP Status | Binary Sensor | Enabled | Wi-Fi / API connection status |
| DI #1 – DI #4 | Binary Sensor | Enabled | 24 V DC digital inputs (GPIO36/39/34/35) |
| Button #1 – Button #4 | Binary Sensor | Enabled | Front-panel buttons (PCF8574 #A pins 0–3) |
| RELAY #1 – RELAY #6 | Switch | Enabled | SPDT relay outputs (PCF8574 pins) |
| LED #2, LED #3 | Switch | Enabled | User LEDs |
| Buzzer | Switch | Enabled | Front-panel piezo buzzer (PWM, GPIO2) |
| AI 1 – AI 4 | Sensor | Enabled | 0–10 V analog inputs (ADS1115 channels A3 / A2 / A1 / A0) |
| DAC 0-10V | Fan / Output | Enabled | 0–10 V analog output (MCP4725) |
| 1-Wire Bus 1 Temperature | Sensor | Disabled by default | DS18B20 on GPIO5 — uncomment in YAML, set explicit address |
| 1-Wire Bus 2 Temperature | Sensor | Disabled by default | DS18B20 on GPIO4 — uncomment in YAML, set explicit address |
| RTD Temperature 1 | Sensor | Disabled by default | MAX31865 PT100/PT1000 — enable in YAML, set jumpers J-RTD/1 |
| RTD Temperature 2 | Sensor | Disabled by default | MAX31865 PT100/PT1000 — enable in YAML, set jumpers J-RTD/2 |
| Uptime | Sensor | Enabled (diagnostic) | Device uptime in seconds |
| WiFi Signal | Sensor | Enabled (diagnostic) | RSSI in dBm |
| ESP32 Temperature | Sensor | Enabled (diagnostic) | Internal chip temperature |
| Current Time | Text Sensor | Enabled (diagnostic) | Formatted RTC time |
| ESPHome Version | Text Sensor | Enabled (diagnostic) | Running ESPHome version |
| IP Address | Text Sensor | Enabled (diagnostic) | Device IP address |
| Firmware Update | Update | Enabled | Vendor OTA update entity (HTTP) |

</details>

### 8.3 Enabling RTD sensors in YAML

RTD inputs are **disabled in the factory firmware** because the MAX31865 chip-select lines are wired to **GPIO1** and **GPIO3**, which are the ESP32 UART0 TX/RX pins used by the USB serial logger and Improv Serial provisioning.

> ⚠️ **Trade-off:** Enabling RTD sensors disables the USB serial logger and Improv Serial. After this change, the device can be flashed only via OTA (Wi-Fi or Ethernet).
>
> Serial Improv is the **only** provisioning channel that remains open after the
> 15-minute provisioning window expires. With RTD enabled (Serial Improv removed),
> the only way to reopen provisioning is to **power-cycle** and use **BLE Improv**
> within the new 15-minute window.

To enable RTD sensors, after taking control of the device:

1. Disable the serial logger:

```yaml
   logger:
     baud_rate: 0
```

2. Remove the `improv_serial:` block.

3. Add the SPI bus and the MAX31865 sensors:

```yaml
   spi:
     miso_pin: GPIO12
     mosi_pin: GPIO13
     clk_pin: GPIO14

   sensor:
     - platform: max31865
       id: rtd_1
       name: "RTD Temperature 1"
       cs_pin: GPIO1
       reference_resistance: 400 Ω
       rtd_nominal_resistance: 100 Ω
       wires: 2
       update_interval: 60s
     - platform: max31865
       id: rtd_2
       name: "RTD Temperature 2"
       cs_pin: GPIO3
       reference_resistance: 400 Ω
       rtd_nominal_resistance: 100 Ω
       wires: 2
       update_interval: 60s
```

4. Match YAML to the jumper settings — see [RTD Jumper Configuration](#rtd-jumper-configuration). For PT1000 set `rtd_nominal_resistance: 1000 Ω` **and** `reference_resistance: 4000 Ω` (not 400 Ω). Set `wires` to `2`, `3`, or `4`.

### 8.4 Enabling 1-Wire sensors in YAML

The two 1-Wire buses (GPIO5 and GPIO4) are pre-declared in the factory firmware, but no DS18B20 sensors are read until they are added to the YAML.

```yaml
sensor:
  - platform: dallas_temp
    id: ow_bus_1_temp
    one_wire_id: ow_bus_1
    name: "1-Wire Bus 1 Temperature"
    update_interval: 60s
  - platform: dallas_temp
    id: ow_bus_2_temp
    one_wire_id: ow_bus_2
    name: "1-Wire Bus 2 Temperature"
    update_interval: 60s
```

If you wire more than one sensor to the same bus, set an explicit `address:` for each entry — discovered addresses are printed in the ESPHome boot logs.

## 9. Programming & Build

### 9.1 USB serial driver & port access

The USB Type-C port uses a **Silicon Labs CP2102N** USB-to-UART bridge for serial console, Improv Wi-Fi provisioning over USB Serial, and ESPHome USB flashing.

- **Windows** — The CP210x driver installs automatically via **Windows Update** on first connect. The port appears as `COMx` in Device Manager.
- **macOS** — Install the **Silicon Labs CP210x VCP driver**, then **enable its system extension**: on **macOS 15 / 26**, open **System Settings → General → Login Items & Extensions → Extensions**; on older macOS, use **System Settings → Privacy & Security** and allow the Silicon Labs extension. Log out and back in, or reboot, if prompted.
- **Linux** — Support is **in-kernel** (`cp210x`). Add your user to the **`dialout`** group (`sudo usermod -aG dialout $USER`), then log out and back in. The port appears as `/dev/ttyUSB0` or similar.

**Bluetooth (BLE Improv):** no driver is needed. **Web Bluetooth** works in Chrome/Edge on most platforms; on **desktop Linux** it is **off by default** (use USB Serial or enable the browser flag); **Firefox** and **iOS** do not support Web Bluetooth — use USB Serial or Chrome/Edge on Android for BLE provisioning.

### 9.2 Installing your own firmware

This is the normal route, and it needs no USB cable. The device arrives already
flashed; in ordinary use you never open a flashing tool at all.

1. **Have ESPHome running.** As a Home Assistant add-on, or standalone — either
   is fine, as long as it is on the same network as the device.
2. **Finish commissioning** ([5. Getting Started](#5-getting-started)). The
   device then shows up in ESPHome Device Builder on its own.
3. **Press Take control.** The shipped configuration is imported into your
   dashboard as your own file.
4. **Edit that file** — see [6.4 Configuring the inputs and
   outputs](#64-configuring-the-inputs-and-outputs).
5. **Press Install.** The useful choice is **Wirelessly** (OTA): the device is
   rebuilt and updated over the network. **Plug into this computer** and
   **Manual download** are there for when the network path is not available.

> ⚠️ Once you install your own build, vendor-managed updates stop applying to
> this device unless you keep the `update:`, `http_request:` and
> `ota: platform: http_request` blocks in your YAML. That is usually what you
> want — you are now the one deciding when it updates — but it is a choice, so
> make it knowingly.

### 9.3 Recovery — USB flashing of the factory image

Use this when the flash has been erased, or when the unit ran other firmware and OTA alone cannot restore the factory image. The factory binary is a full image (bootloader + partition table + app) flashed at offset `0x0`.

1. In **Chrome** or **Edge**, open <https://espressif.github.io/esptool-js/>.
2. Connect a USB-C cable from the MiniPLC to the computer → **Connect** → select **CP2102N USB to UART Bridge Controller**.
3. Choose [`homemaster-miniplc-firmware.factory.bin`](https://isystemsautomation.github.io/homemaster-dev/MiniPLC/Firmware/homemaster-miniplc-firmware.factory.bin).
4. Set **Flash Address** to `0x0` → **Program**.
5. After reboot, provision Wi-Fi with Improv (BLE or USB) within **15 minutes** — see [Wi-Fi provisioning and adoption](#wi-fi-provisioning-and-adoption).

The OTA app image (`homemaster-miniplc-firmware.ota.bin`) remains for managed HTTP updates and does not replace a missing bootloader or partition table.

### 9.4 Firmware updates

The device supports two firmware update methods:

#### ESPHome updates (user-controlled)

After taking control in ESPHome Dashboard, firmware can be updated manually:

- Build new firmware from ESPHome.
- Upload via OTA or USB.
- Full control over configuration.

#### Managed updates (HTTP)

The device also supports vendor-provided firmware updates. A `Firmware Update` entity is exposed in Home Assistant, allowing the device to check for new firmware versions and install updates directly.

This mechanism uses the `update.http_request` component with a hosted firmware manifest, downloading updates over HTTPS directly to the device.

The device polls the firmware manifest every 6 hours (`update_interval: 6h`). To disable vendor-managed OTA, remove the `update:`, `http_request:`, and `ota: platform: http_request` blocks from your YAML. Updates will then only be possible via ESPHome OTA or USB.

> ℹ️ **OTA security:** OTA updates are downloaded over HTTPS from GitHub Pages. Trust depends on the security of the HomeMaster GitHub account; firmware files are not separately signed. If you need a stricter trust model, take control in ESPHome Dashboard and manage updates yourself.

> ⚠️ **OTA safety:** Do not interrupt a firmware update once started. If an OTA update is interrupted mid-flash, the device may fail to boot. If this occurs, reflash via USB-C using ESPHome or the ESP flashing tool. ESPHome safe mode is active for the first 10 boot attempts after a failed OTA — connect via USB and reflash to recover.

## 10. Maintenance & Troubleshooting

### 10.1 Device behaviour reference

| Condition | Relays | DIs / AIs / RTD / 1-Wire | Modbus / RS-485 |
|---|---|---|---|
| Normal operation | Controlled by HA | Reported to HA | Master polls slaves |
| Wi-Fi lost | Hold last state | Continue local reading | Continue polling |
| HA disconnected | Hold last state | Continue local reading | Continue polling |
| ESP reboot | Restore OFF (relays open) | — | Restarts polling |
| Modbus slave offline | Unaffected | Unaffected | Logs timeout |

> ⚠️ After reboot all relays restore to OFF (open). Verify this is safe for your installation before deploying.

### 10.2 Real-time clock (RTC) battery

The MiniPLC includes a **PCF8563** real-time clock chip on the I²C bus (address `0x51`), with an on-board **coin-cell battery holder** for keeping time during power loss.

> ℹ️ **Battery is NOT installed by default.** The unit ships without a coin cell in the holder. The RTC and timekeeping work normally while the device is powered; install a battery only if you need the clock to keep running after a power outage.

To fit a backup battery (holder is on the board; cell not fitted):

1. Power OFF the MiniPLC and disconnect all inputs.
2. Open the enclosure (see [Opening the enclosure](#opening-the-enclosure)); the RTC battery holder is on the MCU Board.
3. Insert a fresh coin cell into the holder, observing the polarity marked on the PCB.
4. Re-assemble and power on.

The PCF8563 draws negligible current from the battery in standby — a typical CR-series coin cell will last for years.

In normal operation the MiniPLC synchronises time from Home Assistant on every Wi-Fi connect (see `time: platform: homeassistant` in the default firmware), so timekeeping works fully without a battery as long as the network is reachable. The battery only matters if you want correct timestamps on the OLED display and in local time-based automations during a power outage.

### 10.3 Common issues

| Symptom | Checks | Action |
|---|---|---|
| Device not in HA or ESPHome Dashboard | PWR LED solid ON? U.3 slow-blinking (warning)? Same subnet as HA? Within 15 min of power-on? | Check Wi-Fi / Ethernet. Slow-blink U.3 is a `status_led` warning (includes no API client). Finish [commissioning](#wi-fi-provisioning-and-adoption). Power-cycle to reopen the 15-minute window; use USB Serial Improv if BLE window closed. |
| Digital input not responding | DI LED on front panel ON when input active? Wiring uses potential-free contact to GND (not 0V power return)? | Wire the contact between the DI terminal and its GND return; do not apply external voltage. Verify the input is not inverted in YAML and debounce is not too high. |
| Relay does not switch | `RELAY #n` switch entity present in HA? | Toggle from HA. Check external fuse / breaker on the load circuit. Note: load needs its own power supply — relays are dry contact. |
| Analog input reads 0 V | Sensor 0 V tied to AI GND? Sensor powered? | Tie sensor reference to AI GND. Check that sensor output is actually in 0–10 V range (some sensors output 4–20 mA — those need a separate 250 Ω resistor or a 4–20 mA-capable module). |
| RTD reads `NaN` or constant -242 °C | Jumpers J-RTD/1 and J-RTD/2 set correctly for sensor type and wiring mode? YAML `rtd_nominal_resistance` and `wires` match? | Cross-check the jumper table above against the sensor wiring. PT100 vs PT1000 mismatch is the most common cause. |
| 1-Wire sensor shows unknown / no value | Sensor wired correctly (+5 V / DATA / Gnd)? Stubs ≤ 0.5 m? Daisy-chain topology? | If multiple sensors on one bus, assign explicit addresses in YAML. |
| OLED display blank | I²C bus working? | Look at ESPHome logs for I²C scan output at boot. Verify 0x3C appears. |
| Modbus slave not responding | Address correct on slave WebConfig? Same baud / parity? A/B not swapped? | Check ESPHome logs for `[modbus]` timeouts. Confirm A→A and B→B (not crossed). Confirm COM is tied between all nodes. |
| Firmware update fails | Device has internet access? | Check manifest URL reachable: `https://isystemsautomation.github.io/homemaster-dev/MiniPLC/Firmware/manifest.json`. If `http_request` / `update` blocks removed from YAML, use ESPHome OTA instead. |
| Wi-Fi credentials changed, device unreachable | — | Re-provision Wi-Fi via USB-C Serial Improv at <https://improv-wifi.com>. The serial path always works regardless of Wi-Fi state. If USB on improv-wifi.com fails, use web.esphome.io → Connect → Configure Wi-Fi. |
| Device completely unreachable | Boot loop? OTA interrupted? | Reflash via USB. CP2102N bridge — Linux auto (add user to dialout), Windows auto via Windows Update, macOS needs the CP210x VCP driver with its extension enabled (see the USB Serial Driver & Port Access section). Use <https://web.esphome.io> (Chrome/Edge) or ESPHome Dashboard → Install → Plug into computer. |

## 11. Downloads & Resources

### Files

| Resource | Link |
|---|---|
| 🛒 Product page | [home-master.eu](https://www.home-master.eu/shop/esp32-miniplc-55) |
| 📁 Repository | [GitHub](https://github.com/isystemsautomation/homemaster-dev/tree/site/MiniPLC) |
| 📄 Datasheet (PDF) | [MiniPLC_Datasheet.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_Datasheet.pdf) |
| 📘 User Manual (PDF) | [User Manual.pdf](https://config.home-master.eu/MiniPLC/Manuals/User%20Manual.pdf) |
| 📄 UK PSTI statement (PDF) | [PSTI_MiniPLC.pdf](https://config.home-master.eu/MiniPLC/Manuals/PSTI_MiniPLC.pdf) |
| ⚙️ Default firmware (YAML) | [miniplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/MiniPLC/Firmware/miniplc.yaml) |
| 📝 Changelog | [CHANGELOG.md](Firmware/CHANGELOG.md) |
| 🔧 Schematics | [Schematics/](https://github.com/isystemsautomation/homemaster-dev/tree/site/MiniPLC/Schematics) |
| 🏠 Maker | [home-master.eu](https://www.home-master.eu/) |

### Version history

Firmware release history is kept in [Firmware/CHANGELOG.md](Firmware/CHANGELOG.md). The current factory image is **1.2.0**; `esphome.min_version` for it is **2026.7.0**. Release 1.2.0 removed the Wi-Fi fallback access point and the captive portal, for RED Art. 3(3)(d) / EN 18031-1. Provisioning is Improv only — see [5. Getting Started](#5-getting-started).

## 12. Open Source & Licensing

HomeMaster is published under more than one licence, because the parts have
different origins. The table says which licence covers what, and where the terms
are.

| What | Licence | Terms |
|---|---|---|
| Hardware design — schematics, PCB layout, BOM | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [about the licence](https://opensource.org/license/cern-ohl-w) |
| Our ESPHome configuration — `miniplc.yaml`, `config-eth.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |
| The compiled firmware images — `homemaster-miniplc-firmware.factory.bin`, `homemaster-miniplc-firmware.ota.bin` | GPL-3.0 | [`Firmware/LICENSE.esphome-gpl-3.0`](Firmware/LICENSE.esphome-gpl-3.0) · [full text](https://www.gnu.org/licenses/gpl-3.0.en.html) |

### Why the firmware images are GPL-3.0 and the YAML is not

The images are built with [ESPHome](https://github.com/esphome/esphome).
[ESPHome's licence](https://github.com/esphome/esphome/blob/dev/LICENSE) splits
the project by language: the C++ runtime — the code that is compiled into the
binary — is GPL-3.0, while the Python tooling is MIT.

A compiled image therefore contains GPL-3.0 code, and we distribute it under
GPL-3.0. Our own configuration is a separate work: the YAML files in
`Firmware/` stay MIT, and you may take them, change them and build your own
image on those terms.

**Corresponding source.** The images published here were built with ESPHome
`2026.7.0` from the YAML in this folder. ESPHome's own source is at
<https://github.com/esphome/esphome>. We hold no private patches to ESPHome —
the image is stock ESPHome plus the configuration published beside it.

### Home Assistant

Home Assistant is licensed under the
[Apache License 2.0](https://home-assistant.io/developers/license/). We do not
redistribute any Home Assistant code. The module talks to Home Assistant over
the ESPHome native API, which is an interface, not a copy.

### Trademarks

HomeMaster® is a registered European Union trademark of ISYSTEMS AUTOMATION
S.R.L., EUTM No. 019082911. ESPHome and Home Assistant are the marks of their
respective projects; naming them here describes compatibility and claims no
endorsement.

Firmware release history: [Firmware/CHANGELOG.md](Firmware/CHANGELOG.md)

---

**Manufacturer:** ISYSTEMS AUTOMATION S.R.L. (HomeMaster® brand)
**Registered office (registered office):** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania
**Office / Contact address:** Diligentei 18, Ploiesti, Romania
**CUI / VAT:** RO 21537032
**EUID:** ROONRC.J2007000919293
**Telephone:** +40 747 757 798
**Website:** [https://www.home-master.eu](https://www.home-master.eu)

## 13. Compliance & Certifications

The MiniPLC module is CE marked. **ISYSTEMS AUTOMATION S.R.L.** (HomeMaster® brand) maintains the technical documentation, a signed EU Declaration of Conformity (DoC), and a signed UK PSTI statement of compliance for Great Britain.

### Applicable EU directives

- **EMC Directive 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Class B emissions), EN 55035:2017 + A11:2020 (immunity); tested by Idvorsky Laboratories Ltd., Belgrade, Serbia.
- **Low Voltage Directive 2014/35/EU** — EN 62368-1:2020 + A11:2020; in-house dielectric and isolation test by ISYSTEMS AUTOMATION S.R.L. internal compliance laboratory.
- **RED Directive 2014/53/EU** — radio module pre-certification (ESP32 module) plus product-level EMC and EN 300 328 verification.
- **RoHS Directive 2011/65/EU** — EN IEC 63000 technical documentation.

### Compliance documents

| Document | File |
|---|---|
| EU Declaration of Conformity (DoC) | [DoC_MiniPLC.pdf](https://config.home-master.eu/MiniPLC/Manuals/DoC_MiniPLC.pdf) |
| UK PSTI Statement of Compliance | [PSTI_MiniPLC.pdf](https://config.home-master.eu/MiniPLC/Manuals/PSTI_MiniPLC.pdf) |
| Datasheet | [MiniPLC_Datasheet.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_Datasheet.pdf) |
| User Manual | [User Manual.pdf](https://config.home-master.eu/MiniPLC/Manuals/User%20Manual.pdf) |

### Trademark

**HomeMaster®** is a registered European Union trademark of ISYSTEMS AUTOMATION S.R.L., EUTM No. 019082911, registered with EUIPO on 15 January 2025.

## 14. Support

| Channel | Link |
|---|---|
| 🛠️ Official Support | [home-master.eu/support](https://www.home-master.eu/support) |
| 📺 YouTube | [youtube.com/@HomeMaster](https://youtube.com/@HomeMaster) |
| 🛡️ Reddit | [reddit.com/r/HomeMaster](https://reddit.com/r/HomeMaster) |
| 📷 Instagram | [instagram.com/home_master.eu](https://instagram.com/home_master.eu) |
| 🔬 Hackster | [hackster.io/homemaster](https://hackster.io/homemaster) |
| 🐙 GitHub | [isystemsautomation/homemaster-dev](https://github.com/isystemsautomation/homemaster-dev) |

---

**Manufacturer:** ISYSTEMS AUTOMATION S.R.L. (HomeMaster® brand)  
**Registered office:** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania  
**Office / contact address:** Diligentei 18, Ploiesti, Romania  
**CUI / VAT:** RO 21537032  
**EUID:** ROONRC.J2007000919293  
**Telephone:** +40 747 757 798  
**Website:** [https://www.home-master.eu](https://www.home-master.eu)
