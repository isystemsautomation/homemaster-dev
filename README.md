Product names and model codes: [NAMING.md](NAMING.md)

# HOMEMASTER – Modular, Open, Local‑First Automation

![License: CERN-OHL-W v2 + GPLv3 + MIT](https://img.shields.io/badge/license-CERN--OHL--W_v2%20%7C%20GPLv3%20%7C%20MIT-informational)
![Status: Open Hardware](https://img.shields.io/badge/hardware-open--source-brightgreen)
![Works with: ESPHome & Home Assistant](https://img.shields.io/badge/works%20with-ESPHome%20%26%20Home%20Assistant-blue)

HomeMaster combines the reliability and modularity of industrial DIN‑rail automation with the openness of the ESPHome / Home Assistant ecosystem — fully open hardware and firmware, local‑first, no cloud, no vendor lock‑in.

**Website:** [home-master.eu](https://www.home-master.eu/) · **Shop / Products:** [Products](https://www.home-master.eu/products) · **Partner kit:** [partner-kit/](https://github.com/isystemsautomation/homemaster-dev/tree/site/partner-kit) (reseller listing assets)

---

## Why HomeMaster

| Strength | What you get |
|---|---|
| **Fully open** | Hardware under **CERN‑OHL‑W v2**, firmware and ESPHome configs under **MIT**. Schematics, PCB data, and firmware are public — repairable, reproducible, no lock‑in. You can build or modify your own boards. |
| **Native ESPHome API** | Controllers talk to Home Assistant over the native API — **no MQTT broker**, no hand‑mapped Modbus registers, no protocol converters. Devices appear as ready‑to‑use entities, low latency, fully local. |
| **Local‑first / edge‑resilient** | *The controller does the thinking; the server only visualizes.* Critical logic runs on the controller and on each module. Lighting, leak shut‑off, and alarm actions keep working if the network or Home Assistant is down. No cloud; data stays on site (GDPR‑friendly). |
| **Distributed logic** | Each Modbus I/O module runs onboard rules. **RP2350 modules** persist configuration in on‑device flash (**LittleFS**) across reboots and power loss. |
| **Standard RS‑485 Modbus RTU** | A deterministic, robust wired bus. Modules speak standard Modbus RTU and work with **any Modbus master** — HomeMaster controllers, third‑party PLCs, or industrial HMI / SCADA systems. Not locked to HomeMaster. |
| **Driverless USB‑C WebConfig (modules)** | Configure each RP2350 module in the browser (Chrome, Edge, Opera): set Modbus address, calibrate, map inputs and rules. No drivers, no software to install. |
| **EU design, CE marked** | Designed and placed on the market as **CE marked** products. Directives and the signed EU Declaration of Conformity are listed under [Safety & compliance](#safety--compliance). |
| **Developer‑friendly** | ESPHome, Arduino, PlatformIO, MicroPython, ESP‑IDF, Pico SDK / CircuitPython, and UF2 drag‑and‑drop on RP2350 modules. |

---

## Hardware Guide

Industrial‑grade DIN‑rail controllers and I/O modules for smart homes, labs, and professional installations:

- **ESP32 controllers** — [MiniPLC](./MiniPLC/) and [MicroPLC](./MicroPLC/) (ESPHome pre‑installed; Modbus RTU masters on RS‑485)
- **[OpenTherm Gateway](./OpenthermGateway/)** — ESP32 OpenTherm **master** for boiler telemetry and control in Home Assistant (not a Modbus slave)
- **RP2350 Modbus I/O modules** — energy, lighting, analog, alarm, leak detection, and more
- **RS‑485 Modbus RTU** field bus and **USB‑C WebConfig** on every module

### System Architecture

```mermaid
%%{init: {"flowchart":{"htmlLabels":true,"nodeSpacing":50,"rankSpacing":60}}}%%
flowchart TD
  classDef hub fill:#EDEFFB,stroke:#6B72FF,stroke-width:1.2px,color:#111,font-weight:bold;
  classDef big fill:#EDEFFB,stroke:#1F35FF,stroke-width:3px,color:#111,font-weight:bold,font-size:28px;
  classDef mod fill:#FFFffC,stroke:#E0B100,stroke-width:1.2px,color:#111,font-weight:bold,font-size:22px;
  classDef ot fill:#F0FFF4,stroke:#2F9E44,stroke-width:1.2px,color:#111,font-weight:bold,font-size:22px;
  classDef ghost fill:transparent,stroke:transparent,color:transparent;

  HA["Home Assistant<br/><br/>"]:::big --> PLC["MiniPLC / MicroPLC<br/><br/>"]:::big
  HA --> OTGW["OpenTherm Gateway<br/>boiler / HVAC"]:::ot
  PLC --> RS485[RS-485 Modbus RTU]:::hub

  subgraph Mods["<br/>"]
    ENM[ENM‑223‑R1<br>⚡ Energy + PQ]:::mod
    ALM[ALM‑173‑R1<br>🚨 Alarm I/O]:::mod
    DIM[DIM‑420‑R1<br>💡 AC Dimmer]:::mod
    AIO[AIO‑422‑R1<br>🌡️ Analog I/O]:::mod
    RGB[RGB‑621‑R1<br>🎨 LED Controller]:::mod
    DIO[DIO‑430‑R1<br>🔌 Digital I/O]:::mod
    STR[STR‑3221‑R1<br>💫 Staircase LED]:::mod
    WLD[WLD‑521‑R1<br>💧 Leak Detection]:::mod
    SP1["<br/><br/><br/><br/><br/><br/><br/><br/><br/><br/><br/><br/><br/><br/>"]:::ghost
  end
  style Mods fill:#FFFFFF,stroke:#E0B100,stroke-width:1.5px, font-weight:bold,font-size:22px

  RS485 --> ENM
  RS485 --> ALM
  RS485 --> DIM
  RS485 --> AIO
  RS485 --> RGB
  RS485 --> DIO
  RS485 --> STR
  RS485 --> WLD
```

OpenTherm Gateway joins Home Assistant over the native ESPHome API (same as the controllers). Modbus I/O modules sit on the RS‑485 bus behind MiniPLC / MicroPLC.

#### Quick module selector
- 💡 **Lighting** → DIM‑420‑R1, RGB‑621‑R1, STR‑3221‑R1
- ⚡ **Measurement & protection** → ENM‑223‑R1, WLD‑521‑R1
- 🚨 **Monitoring / alarm I/O** → ALM‑173‑R1 *(automation module — not a certified intruder alarm)*
- 🔌 **General I/O** → DIO‑430‑R1, AIO‑422‑R1
- 🔥 **Boiler / HVAC** → [OpenTherm Gateway](./OpenthermGateway/) · [🛒 Product page](https://www.home-master.eu/shop/opentherm-gateway-59)

### Controller Comparison

| Feature / Use Case | 🟢 [**MiniPLC**](./MiniPLC/) <br> [🛒 Product page](https://www.home-master.eu/shop/esp32-miniplc-55) <br> <a href="./MiniPLC/"><img src="https://config.home-master.eu/MiniPLC/Images/MiniPLC2.png" alt="MiniPLC" height="140"/></a> | 🔵 [**MicroPLC**](./MicroPLC/) <br> [🛒 Product page](https://www.home-master.eu/shop/esp32-microplc-56) <br> <a href="./MicroPLC/"><img src="https://config.home-master.eu/MicroPLC/Images/MicroPLC.png" alt="MicroPLC" height="140"/></a> | 🔥 [**OpenTherm Gateway**](./OpenthermGateway/) <br> [🛒 Product page](https://www.home-master.eu/shop/opentherm-gateway-59) <br> <a href="./OpenthermGateway/"><img src="https://config.home-master.eu/OpenthermGateway/Images/opentherm.png" alt="OpenTherm Gateway" height="140"/></a> |
|--------------------|---|---|---|
| **Role** | Flagship ESP32 Modbus master + rich onboard I/O | Compact ESP32 Modbus master — entry into the system | ESP32 OpenTherm **master** (not a Modbus slave) |
| **Onboard I/O** | 6× relays, 4× DI, 4× AI 0–10 V (16‑bit), 1× AO, 2× RTD, 2× 1‑Wire, OLED, RTC | 1× relay, 1× DI, 1‑Wire, RTC | OpenTherm interface, 1× relay, 1‑Wire |
| **Connectivity** | Ethernet, USB‑C, Wi‑Fi, BLE + Improv | USB‑C, Wi‑Fi, BLE + Improv | USB‑C, Wi‑Fi, BLE + Improv |
| **Storage** | microSD card slot | Internal flash | Internal flash |
| **Ideal for** | Full homes, labs, HVAC/solar, standalone offline control | Room‑level control, compact cabinets, modular expansion | Boiler telemetry & weather‑compensated heating in HA |
| **Power** | 85–265 V AC or 24 V DC | 24 VDC only | 85–265 V AC or 24 V DC |
| **Firmware** | ESPHome pre‑installed; runs standalone & offline | ESPHome pre‑installed | ESPHome pre‑installed |

> **OpenTherm relay note:** from serial OTGW-R1-2627 the relay output is separated from the mains primary by reinforced insulation. Serials OTGW-R1-2618-xxxx (first batch, 10 units) stay basic insulation and may connect C/NC only to the same mains as L/N, or to SELV/LPS. See the [OpenTherm Gateway README](./OpenthermGateway/).

### Module Overview

| Image | Module | Inputs | Outputs | Key Features | Best For | 🛒 Product page |
|---|---|---|---|---|---|---|
| <a href="./ENM-223-R1/"><img src="https://config.home-master.eu/ENM-223-R1/Images/photo1.png" alt="ENM‑223‑R1" height="80"/></a> | [**ENM‑223‑R1**](./ENM-223-R1/) | 3‑phase V + CTs | 2 relays | ATM90E32 metrology + PQ events (sag, phase‑loss, overcurrent, reverse‑phase); local alarm engine / load‑shed relays; **5 kV RMS** digital isolation | Solar, grid, protect‑and‑measure | [Product page](https://www.home-master.eu/shop/enm-223-r1-energy-metering-737) |
| <a href="./ALM-173-R1/"><img src="https://config.home-master.eu/ALM-173-R1/Images/photo1.png" alt="ALM‑173‑R1" height="80"/></a> | [**ALM‑173‑R1**](./ALM-173-R1/) | 17 DI | 3 relays | AUX loop power for detectors + local alarm logic. **Automation / monitoring module — not a certified or insurance‑grade intruder alarm.** | Contact / detector monitoring | [Product page](https://www.home-master.eu/shop/alm-173-r1-alarm-systems-733) |
| <a href="./DIM-420-R1/"><img src="https://config.home-master.eu/DIM-420-R1/Images/photo1.png" alt="DIM‑420‑R1" height="80"/></a> | [**DIM‑420‑R1**](./DIM-420-R1/) | 4 DI | 2× phase‑cut AC | Leading / trailing edge dimming + local switch mapping that works offline | AC lighting | [Product page](https://www.home-master.eu/shop/dim-420-r1-ac-dimmer-module-736) |
| <a href="./AIO-422-R1/"><img src="https://config.home-master.eu/AIO-422-R1/Images/photo1.png" alt="AIO‑422‑R1" height="80"/></a> | [**AIO‑422‑R1**](./AIO-422-R1/) | 4× AI 0–10 V + 2× RTD | 2× AO 0–10 V | HVAC / process‑grade analog + PT100/PT1000 in one module | HVAC, process sensors | [Product page](https://www.home-master.eu/shop/aio-422-r1-analog-io-rtd-735) |
| <a href="./DIO-430-R1/"><img src="https://config.home-master.eu/DIO-430-R1/Images/photo1.png" alt="DIO‑430‑R1" height="80"/></a> | [**DIO‑430‑R1**](./DIO-430-R1/) | 4 DI | 3 relays | Physical override buttons + local DI→relay mapping without a server | General control | [Product page](https://www.home-master.eu/shop/dio-430-r1-relay-module-58) |
| <a href="./RGB-621-R1/"><img src="https://config.home-master.eu/RGB-621-R1/Images/photo1.png" alt="RGB‑621‑R1" height="80"/></a> | [**RGB‑621‑R1**](./RGB-621-R1/) | 2 DI | 5 PWM + 1 relay | RGB + tunable white (CCT); **12‑bit + gamma‑corrected smooth dimming** | Color / white LED strips | [Product page](https://www.home-master.eu/shop/rgb-621-r1-rgbcct-module-57) |
| <a href="./STR-3221-R1/"><img src="https://config.home-master.eu/STR-3221-R1/Images/photo1.png" alt="STR‑3221‑R1" height="80"/></a> | [**STR‑3221‑R1**](./STR-3221-R1/) | 1 DI + 2 presence | 32 LED channels | Motion‑triggered staircase / architectural animations | Stair & path lighting | [Product page](https://www.home-master.eu/shop/str-3221-r1-stair-leds-module-66) |
| <a href="./WLD-521-R1/"><img src="https://config.home-master.eu/WLD-521-R1/Images/photo1.png" alt="WLD‑521‑R1" height="80"/></a> | [**WLD‑521‑R1**](./WLD-521-R1/) | 5 DI + temp | 2 relays | Multi‑zone leak detection, local auto valve shut‑off, pulse water metering | Leak safety & metering | [Product page](https://www.home-master.eu/shop/wld-521-r1-water-meter-leak-1035) |

#### Module highlights
- **ENM‑223‑R1** — measures *and* protects: 3‑phase ATM90E32 metrology with power‑quality event detection and a local relay alarm engine for load‑shedding, not metering alone.
- **AIO‑422‑R1** — 4× 0–10 V in, 2× 0–10 V out, and 2× RTD (PT100/PT1000) in a single DIN module.
- **ALM‑173‑R1** — dense DI count with AUX detector power and onboard logic for automation monitoring (not a certified alarm panel).
- **DIM‑420‑R1** — two‑channel phase‑cut AC dimmer with offline local switch mapping.
- **DIO‑430‑R1** — relays, inputs, front override buttons, and DI→relay rules that survive loss of the server.
- **RGB‑621‑R1** — RGB+CCT on five PWM channels with 12‑bit gamma‑corrected dimming, plus a strip power relay.
- **STR‑3221‑R1** — 32‑channel staircase LED controller with presence inputs and motion‑triggered sequences.
- **WLD‑521‑R1** — five leak zones, temperature, local valve shut‑off, and pulse water metering on one module.

### Recommended setups

| Scenario | Core devices | What it does |
|---|---|---|
| Apartment / home electrical cabinet | MiniPLC + DIO-430-R1 + WLD-521-R1 | Wall-switch lighting and relay control, plus multi-zone leak detection with local auto valve shut-off — core automation that keeps running offline. |
| Whole-home lighting | MiniPLC + RGB-621-R1 + DIM-420-R1 + STR-3221-R1 | RGB+CCT strips (12-bit + gamma dimming), phase-cut AC dimming, and motion-triggered staircase lighting, mapped locally. |
| 3-phase energy metering & load protection | MicroPLC + ENM-223-R1 | Per-phase metrology with local power-quality alarms and relay-based load-shedding — measures and protects, not metering alone. |
| HVAC / process control | MiniPLC + AIO-422-R1 + DIO-430-R1 | 0–10 V analog in/out plus PT100/PT1000 RTD and discrete relays for valves, actuators and setpoints, with standalone controller logic. |
| Heating (boiler control) | OpenTherm Gateway (+ MiniPLC/MicroPLC for the rest of the plant) | OpenTherm boiler telemetry. From firmware 1.3.0 the gateway runs the heating schedule and weather compensation on the device. |
| Contact & detector monitoring | MicroPLC + ALM-173-R1 | High-density digital inputs with AUX detector loop power and local alarm logic. Automation/monitoring module — not a certified intruder alarm. |
| Modular / room-level starter | MicroPLC + DIO-430-R1 + RGB-621-R1 | Compact entry setup: switch inputs, relay outputs and RGB control over one RS-485 bus, expandable later. |

---

## Quick Start

### 5-minute setup
1. **Power the controller** — ESPHome is pre-installed on MiniPLC, MicroPLC, and OpenTherm Gateway.
2. **Join Wi-Fi with Improv** — BLE or Serial via [improv-wifi.com](https://improv-wifi.com).

   > **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial — a bug in the site's Improv SDK, not in the device. If it doesn't work, use https://web.esphome.io in Chrome or Edge: connect the device with a USB-C cable → **Connect** → select "CP2102N USB to UART Bridge Controller" → **Configure Wi-Fi**. Do not click Install.

3. **Wire RS-485** (controllers + I/O modules) — A/B differential pair; **120 Ω termination** at both bus ends.
4. **Configure each module** — USB-C → WebConfig: set the **Modbus address**, calibration, mapping and rules. Note the address you assign — you'll reference it in the controller config.
5. **Add the modules to the controller** — in the controller's ESPHome YAML, include the ESPHome **package** for each module (see the [ESPHome example](#home-assistant-example-esphome) below) and set each module's Modbus address to match the one you assigned in WebConfig. Upload the config to the controller.
6. **Open Home Assistant** — add the ESPHome controller device. Each module's entities then appear in Home Assistant through the controller's packages.

> Modules do not auto-discover: they are Modbus RTU devices on the RS-485 bus, exposed to Home Assistant by the controller. The Modbus address in WebConfig must match the address used in the controller package.

OpenTherm Gateway is standalone over the native ESPHome API — it does not use the Modbus steps (3–5). Wire OT+/OT− to the boiler and commission it like any ESPHome device.

---

## Configuration

### Compatibility
| Component | Home Assistant | ESPHome | Standalone / offline logic |
|---|---|---|---|
| **Modbus I/O modules** | ✅ via controller packages | ✅ native packages | ✅ onboard rules + LittleFS |
| **MiniPLC** | ✅ full | ✅ pre‑installed | ✅ full |
| **MicroPLC** | ✅ full | ✅ pre‑installed | ✅ basic onboard I/O |
| **OpenTherm Gateway** | ✅ full | ✅ pre‑installed | ✅ relay + 1‑Wire without boiler link |

### Controller setup
1. Power on  
2. Connect via **improv-wifi.com** (BLE or USB)  

   > **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial — a bug in the site's Improv SDK, not in the device. If it doesn't work, use https://web.esphome.io in Chrome or Edge: connect the device with a USB-C cable → **Connect** → select "CP2102N USB to UART Bridge Controller" → **Configure Wi-Fi**. Do not click Install.

3. Enter Wi‑Fi credentials  
4. Device appears in **ESPHome Dashboard** and **Home Assistant**

### Module configuration (WebConfig)
Each Modbus module includes **USB WebConfig** — no drivers:
- Set **Modbus address** and **baud rate**
- Configure **relay behavior** and **input mappings**
- Perform **calibration** and **live diagnostics**
- Adjust **alarm thresholds** and **LED modes**

> WebConfig requires a **Chromium-based browser** (Chrome, Edge, Opera). **Not supported in Safari; Firefox only via Nightly with the Web Serial flag.** Plug in **USB-C** and click **Connect**. Settings on RP2350 modules persist in **LittleFS**.

### Networking
- **RS‑485 Modbus:** `19200 8N1` (default), **120 Ω termination** required — deterministic wired field bus  
- **Wi‑Fi:** controllers and OpenTherm Gateway; **Improv** onboarding  
- **Ethernet:** MiniPLC (optional LAN8720)  
- **USB‑C:** configuration and programming  

---

## Advanced

### Firmware development
All HomeMaster controllers and modules support firmware customization via **USB‑C**.

- **ESPHome YAML** (pre-installed on controllers and OpenTherm Gateway)
- **Arduino IDE** (ESP32 and RP2040/RP2350)
- **PlatformIO** (cross-platform)
- **MicroPython** (via Thonny)
- **ESP-IDF** (ESP32-based controllers)
- **Pico SDK / CircuitPython** (RP2350-based modules)

### USB‑C developer flashing
Controllers and modules support flashing and auto-reset via **USB‑C**, without pressing BOOT or RESET.

- **ESP32** (MiniPLC, MicroPLC, OpenTherm Gateway): Arduino IDE, PlatformIO, ESP-IDF, or ESPHome Dashboard.
- **RP2350 modules**: drag‑and‑drop **UF2** and the RP2040/RP2350 toolchain (Pico SDK, CircuitPython).

> All devices ship with pre-installed firmware. Controllers and the OpenTherm Gateway are ESPHome-ready. Modules are functional out of the box and configurable via WebConfig. Flashing is only required to replace the default firmware.

### Build environment (reproducible)

RP2350 module firmware is built with the **arduino-pico** core (Earle Philhower). Each sketch folder includes a `sketch.yaml` manifest.

#### Core & board

| Item | Value |
|---|---|
| Core | **arduino-pico** — platform id `rp2040:rp2040` |
| Board Manager URL | `https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json` |
| Board | **Generic RP2350** (`generic_rp2350`) |
| Base FQBN | `rp2040:rp2040:generic_rp2350:flash=2097152_1048576` |

**Install core (arduino-cli):**

```bash
arduino-cli config add board_manager.additional_urls \
  https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json
arduino-cli core update-index
arduino-cli core install rp2040:rp2040@5.6.0
```

**Arduino IDE:** Boards Manager → search **RP2040/RP2350 by Earle F. Philhower** → install **5.6.0** → select board **Generic RP2350**.

> **Flash Size / LittleFS (required for RP2350 module sketches):** In Arduino IDE → **Tools → Flash Size**, choose **2MB (Sketch: 1MB, FS: 1MB)** — the sketches persist config in LittleFS. FQBN suffix: `:flash=2097152_1048576` (already set in each `sketch.yaml` and CI).

Provided by the core (do **not** list in `sketch.yaml`): `LittleFS`, `Wire`, `OneWire` (WLD), `pico/time.h`, `hardware/watchdog.h`. Local sketch headers: `hm_common.h` (all modules), `atm90e32.h` (ENM only).

#### Libraries by module (Library Manager)

| Module | Additional libraries | Common (all modules) |
|---|---|---|
| AIO-422-R1 | ADS1X15, Adafruit MAX31865 library, Adafruit MCP4725, Adafruit BusIO | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| ALM-173-R1 | PCF8574 | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| DIM-420-R1 | — | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| DIO-430-R1 | — | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| ENM-223-R1 | — *(atm90e32.h local)* | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| RGB-621-R1 | — | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |
| WLD-521-R1 | — | Arduino_JSON, Modbus-Arduino, Modbus-Serial, Simple Web Serial |

Pinned versions are listed in each sketch’s **`sketch.yaml`** (aligned with CI).

#### Two ways to build

1. **Arduino IDE** — install core and libraries at the versions listed in the module’s `sketch.yaml`, open the `.ino` sketch, set board/FQBN and **Flash Size** as above, then **Sketch → Export Compiled Binary** (UF2 appears under `build/<fqbn>/`).

2. **arduino-cli (recommended)** — reproducible, isolated build from the manifest:

```bash
cd DIO-430-R1/Firmware/v0.2.0/default_DIO_430_R1   # example
arduino-cli compile --profile default .
# or, before versions are pinned in sketch.yaml:
arduino-cli compile --fqbn rp2040:rp2040:generic_rp2350 --export-binaries .
```

> **Note:** Arduino IDE 2.x does **not** compile from `sketch.yaml` today; the manifest is for **arduino-cli**, and as the version reference for IDE users (install matching library/core versions manually).

### Home Assistant Example (ESPHome)
```yaml
# Example ESPHome configuration for Alarm Module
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

# ---------- Pull ALM Modbus entities from GitHub ----------
packages:

  alm1:
    url: https://github.com/isystemsautomation/homemaster-dev
    ref: main
    files:
      - path: ALM-173-R1/Firmware/v0.2.0/default_alm_173_r1_plc/default_alm_173_r1_plc.yaml
```

> **ESPHome 2026.7.0 raised the Modbus client defaults** — `turnaround_time` from
> 100 ms to 600 ms and `send_wait_time` from 250 ms to 2000 ms (PR #11969).
>
> At the 600 ms default the bus carries only about 1.5 Modbus transactions per
> second, whatever the UART speed, because the controller stays silent for 600 ms
> after every response. Two modules on one RS-485 bus become slow to respond.
> With three or more, one module can stop being polled altogether — with no
> timeout and no CRC error in the log.
>
> On ESPHome 2026.7.0 and newer, set both values explicitly as shown above.
> On earlier releases these were the defaults and the two lines are not required.

---

## Resources

- 🌐 **Support:** https://www.home-master.eu/support  
- 🛒 **Shop / Products:** https://www.home-master.eu/products  
- 🧠 **Hackster.io:** [Projects & tutorials](https://www.hackster.io/homemaster)  
- 🎥 **YouTube:** [Video guides](https://www.youtube.com/@HomeMasterAutomation)  
- 💬 **Reddit:** [r/HomeMaster](https://www.reddit.com/r/HomeMaster)  
- 📷 **Instagram:** [@home_master.eu](https://www.instagram.com/home_master.eu)

---

## Safety & compliance

### Electrical safety
- Only trained personnel should install or service modules
- Disconnect all power before wiring
- Follow local electrical codes and standards

### Installation
- Mount on 35 mm DIN rails in protective enclosures
- Separate low‑voltage and high‑voltage wiring
- Avoid moisture, chemicals, and extreme temperatures

### Device‑specific warnings
- Connect PE/N properly for metering modules
- Use correct CTs (1 V or 333 mV) — never connect 5 A CTs directly
- Avoid reverse polarity on RS‑485 lines
- OpenTherm Gateway: serials OTGW-R1-2618-xxxx keep the relay use restriction (basic insulation); from OTGW-R1-2627 the relay barrier is reinforced. See the device README

### CE marking
HomeMaster modules and controllers are **CE marked**. Relevant frameworks include:

- **EMC** — Directive 2014/30/EU  
- **LVD** — Directive 2014/35/EU, EN 62368‑1  
- **RoHS** — applicable substance restrictions  

A signed **EU Declaration of Conformity (DoC)** is available for each device (see the device folder / Manuals, and the shop product page). CE here is a compliance fact, not a performance claim.

---

## Licensing

HomeMaster uses more than one licence. Hardware designs are CERN-OHL-W v2, our
ESPHome configurations and tools are MIT, and the compiled firmware images are
GPL-3.0 because they are built with [ESPHome](https://github.com/esphome/esphome),
whose C++ runtime is GPL-3.0.

Each module's README states which licence covers which file, and the licence
texts are published beside the files they cover.

---

## Versioning & updates

Firmware is versioned per module. Each module's firmware lives in its own folder (`<MODULE>/Firmware/vX.Y.Z/`) and is updated independently — there is no single system-wide version. Install or update the firmware for the specific module you are working with from that module's folder.

**Documentation last updated:** 2026-07-26
