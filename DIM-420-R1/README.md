![Modbus](https://img.shields.io/badge/Protocol-Modbus%20RTU-brightgreen)
![License](https://img.shields.io/badge/License-MIT%20%2F%20CERN--OHL--W-blue)

## Quick Start (current version)

**Firmware shipped on new modules: `v0.1.0`**

```yaml
packages:
  dim1:
    url: https://github.com/isystemsautomation/homemaster-dev
    ref: main
    files:
      - path: DIM-420-R1/Firmware/v0.1.0/default_dim_420_r1_plc/default_dim_420_r1_plc.yaml
        vars:
          dim_prefix: "DIM#1"
          dim_id: dim_1
          dim_address: 5
```

## Version History

| Version | Config path (`path:`) | Date | Changes |
|--------|------------------------|------|-----------|
| **v0.1.0** | `DIM-420-R1/Firmware/v0.1.0/default_dim_420_r1_plc/default_dim_420_r1_plc.yaml` | 2026-06 | First versioned release |

> **Reproducible firmware build (v0.2.0):** [Build environment (reproducible)](../README.md#build-environment-reproducible) · [`sketch.yaml`](Firmware/v0.2.0/default_DIM_420_R1/sketch.yaml)

# DIM-420-R1 — Module for Dual-Channel AC Dimming

**HOMEMASTER – Modular control. Custom logic.**

<img src="https://config.home-master.eu/DIM-420-R1/Images/photo1.png" align="right" width="440" alt="MODULE photo">

### Module Description

The **DIM-420-R1** is a configurable smart I/O module designed for **dimming AC loads via leading/trailing edge phase control**.  
It includes **4 digital inputs**, **2 dimming outputs**, **4 user buttons**, and **4 LEDs**, with configuration via **WebConfig** using **USB-C (Web Serial)**.  
It connects over **RS-485 (Modbus RTU)** to a **MicroPLC/MiniPLC**, enabling use in **smart lighting, scene control, and automation of resistive or LED loads**.

---


## Table of Contents

* [1. Introduction](#1-introduction)
* [2. Use Cases](#2-use-cases)
* [3. Safety Information](#3-safety-information)
* [4. Installation & Quick Start](#4-installation-quick-start)
* [5. DIM-420-R1 — Technical Specification](#5-module-code--technical-specification)
* [6. Modbus RTU Communication](#6-modbus-rtu-communication)
* [7. ESPHome Integration Guide (if applicable)](#7-esphome-integration-guide)
* [8. Programming & Customization](#8-programming--customization)
* [9. Maintenance & Troubleshooting](#9-maintenance--troubleshooting)
* [10. Open Source & Licensing](#10-open-source--licensing)
* [11. Downloads](#11-downloads)
* [12. Support](#12-support)

<br clear="left"/>

---

<a id="1-introduction"></a>

# 1. Introduction

## 1.1 Overview of the DIM-420-R1 Module

The **DIM‑420‑R1** is a **2-channel phase-cut AC dimmer** (leading/trailing per channel) with **4 digital inputs**. Local press-logic and dimming keep working offline; a MiniPLC/MicroPLC (or any Modbus master) adds ESPHome / Home Assistant supervision over RS-485. Setup is in-browser via **USB-C WebConfig**.

Typical use: wall switches on the DIs, **Leading/Trailing** and thresholds per load, local press-logic or PLC/ESPHome scenes.

> **Quick use case:**  
> Wire DI1–DI4 to wall switches → select *Momentary* or *Latching* with Short/Long/Double logic → choose **Cut Mode** and **Load Type** per channel → map LEDs/Buttons → connect RS‑485 A/B → control and monitor via PLC / ESPHome. 

## Key advantages

- **2-channel phase-cut AC dimmer** (leading/trailing, per channel) plus **4 inputs**; local press-logic and dimming keep working offline.
- Native ESPHome API via the MiniPLC/MicroPLC controller — no MQTT broker, no manual Modbus register mapping for the package entities.
- Local-first / edge-resilient — onboard logic keeps working if the network or Home Assistant is down.
- Open hardware (**CERN-OHL-W v2**) and firmware (**MIT**) — repairable, reproducible, no vendor lock-in.
- Standard **RS-485 Modbus RTU** — works with any Modbus master or industrial HMI/SCADA system, not locked to HomeMaster.
- Driverless **USB-C WebConfig** (Chrome, Edge, Opera); configuration persists in on-device flash (**LittleFS**).

> **Limitation:** Dimmer channels have **no per-channel power or energy metering**.

---

## 1.2 Features & Architecture

### Core Capabilities

| Subsystem       | Qty    | Description |
|-----------------|--------|-------------|
| **Digital Inputs** | 4      | IEC 61131-2 compliant 24 V digital inputs (ISO1212 front-end), dry-contact (module-wetted), with PTC fuse, TVS surge and reverse-polarity protection; modes: *Momentary*/*Latching* with **Short / Long / Double / Short‑then‑Long** press types. Debounced and firmware‑interpreted for actions.  |
| **Dimming Outputs** | 2      | MOSFET‑based **phase‑cut** AC outputs; **Leading/Trailing** per channel with **Lower/Upper** threshold limits and zero‑cross sync/monitoring.  |
| **Relays**         | 0      | – |
| **User LEDs**      | 4      | Steady/Blink; sources: CH1/CH2 state, DI1–DI4, or AC presence (**ZC OK**).  |
| **User Buttons**   | 4      | Local acknowledge/override; firmware press‑logic for toggle, ramp (ping‑pong), preset, max.  |
| **Config UI**      | Web Serial | **WebConfig** in any Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+) over **USB‑C**; edit Modbus addr/baud, thresholds, cut mode, presets; live log & JSON snapshot.  |
| **Modbus RTU**     | RS‑485 | Multi‑drop slave; **FC01/05/02/03/06/16** with discrete inputs, coils, and holding registers. Defaults **ID=3, 19200, 8N1**.  |
| **MCU**            | RP2350A | Dual‑core MCU; **QSPI flash** for firmware/config; Arduino/PlatformIO supported.  |
| **Power**          | 24 VDC | Protected 24 V input; on‑board **isolated 5 V rails** for power stages (B2405S‑2WR3) and local 3.3 V regulation.  |
| **Protection**     | TVS, PTC | Surge/ESD protection and resettable fuses on field I/O and RS‑485/USB/power paths.  |

---

## 1.3 System Role & Communication

The **DIM‑420‑R1** is a **standalone Modbus RTU slave** on an **RS‑485** multi‑drop trunk. It executes local input press‑logic and dimming behavior, mirrors state to **discrete inputs/holding registers**, and accepts control via **coils/holding writes** from a master (PLC/SCADA/ESPHome). A live **JSON snapshot** and event log stream over Web Serial for commissioning and diagnostics. 

| Role                | Description |
|---------------------|-------------|
| **System Position** | Expansion/field module on RS‑485 bus (A/B/COM).  |
| **Master Controller** | MiniPLC / MicroPLC or any third‑party **Modbus RTU master**.  |
| **Address / Baud**  | Configurable via WebConfig; **default Slave ID = 3**, **19200 baud, 8N1** (persisted to flash).  |
| **Bus Type**        | RS‑485 multi‑drop with proper termination and biasing.  |
| **USB‑C Port**      | Setup/diagnostics, UF2 firmware updates via RP2350 bootloader; in‑browser WebConfig.  |
| **Polling Model**   | Master polls **DI/LED/AC status** and writes **coils/registers** for ON/OFF, presets, levels, and config.  |

> ⚠️ **Note:** If multiple DIM‑420‑R1 modules share the same RS‑485 line, assign unique **Modbus IDs** in WebConfig and verify termination/bias. 

---

<a id="2-use-cases"></a>

# 2. Use Cases

## Scene Control with Wall Switches

Control dimmed lighting scenes using standard wall switches wired to the digital inputs.

- Short press toggles CH1 to preset.
- Long press ramps CH1 up or down.
- Double press sets CH2 to max.

**Setup Instructions:**
- Wire DI1–DI4 to wall pushbuttons.
- In WebConfig → set DI1: **Momentary**.
- Map actions:
  - Short → Toggle CH1
  - Long → Increase CH1
  - DoubleShort → Go Max CH2
- Set CH1 preset = 180 and CH2 upper threshold = 255.
- Save configuration and test with physical input.

---

<a id="3-safety-information"></a>

# 3. Safety Information

These guidelines apply to the **DIM‑420‑R1** dimmer module. Ignoring them may result in **equipment damage, electric shock, or fire**.

> ⚠️ **Mixed‑voltage device** — The module contains both **SELV/PELV** control electronics **and hazardous AC mains** on the dimmer channels (`Lx_IN/Lx_OUT`, `Nx_IN/Nx_OUT`). The logic side is galvanically isolated (opto + isolated 5 V rails), but **mains is present** on the power section and output terminals. Handle as a mains device. 

---

## 3.1 General Requirements

| Requirement           | Detail |
|-----------------------|--------|
| Qualified Personnel   | Installation and servicing by trained technicians only (panel wiring + mains safety). |
| Power Isolation       | **Isolate both 24 VDC and AC mains** before touching wiring or terminals (lockout/tagout). |
| Environmental Limits  | Mount inside a **dry, clean, ventilated** enclosure; avoid condensation, conductive dust, vibration. |
| Grounding             | Bond the control panel to protective earth. Keep **SELV grounds** and **mains earth/neutral** managed per code. |
| Voltage Domains       | Treat `+5V_ISO1/ISO2`, `GND_ISO1/ISO2` and L/N terminals as **mains domain**; do **not** bridge to logic `GND`.  |

---

## 3.2 Installation Practices

| Task | Guidance |
|---|---|
| ESD Handling | Handle PCBs by the edges; use antistatic strap and grounded work surface. |
| DIN Mounting | Secure on **35 mm DIN rail** inside an enclosure; provide strain relief on all cables. |
| Isolation Domains | Respect isolation: logic (24 V, RS‑485, USB) vs. **power side** (AC L/N, isolated 5 V rails). **Never** tie `GND` to `GND_ISO1/2`.  |
| AC Load Wiring | Use proper gauge; route **mains L/N** to `Lx_IN/Nx_IN` and load to `Lx_OUT/Nx_OUT`. Keep AC wiring segregated from SELV cabling.  |
| Cut‑Mode Selection | Choose **Leading**/**Trailing** to match lamp/driver; verify **Lower/Upper** thresholds to prevent flicker.  |
| Over‑current Protection | Provide upstream MCB/RCD per load and locale. Use external snubbers only if required by the load. |
| Commissioning | With mains **OFF**: verify RS‑485 A/B polarity, DI logic, and LED/Button mapping. Power on with **no load first**, then connect loads and test gradually. |

---

## 3.3 I/O & Interface Warnings

### Power

| Area        | Warning |
|-------------|---------|
| **24 VDC Input** | Use a **clean SELV 24 VDC** source; observe polarity. Protected by fuses/TVS and buck → 5 V/3.3 V regulators.  |
| **Isolated Rails** | `+5V_ISO1/ISO2` feed the dimmer power stages; they belong to the **mains domain**. Do **not** use for external sensors.  |

### Inputs (SELV)

| Area | Warning |
|------|---------|
| **DI1–DI4** | **Dry-contact (module-wetted)** only (IEC 61131-2 ISO1212 front-end). Do **not** apply mains or external voltage. Use `DIx_GND` returns and configure debounce/invert in UI.  |

### Dimming Channels (MAINS)

| Area | Warning |
|------|---------|
| **CH1 / CH2 AC Terminals** | `Lx_IN/Lx_OUT, Nx_IN/Nx_OUT` carry **hazardous mains**. Use appropriate insulation, creepage/clearance, and enclosure practices. Components include HV MOSFETs (**650 V class**) and opto interfaces.  |
| **Load Types** | Use loads compatible with selected **Leading/Trailing** edge. Many LED drivers require Trailing; check the datasheet.  |
| **Snubbers/EMI** | Internal suppression is provided in the power stage; add external RC snubbers only if the load manufacturer requires it. Keep mains wiring short and twisted where possible. |

### Communication & USB (SELV)

| Area | Warning |
|------|---------|
| **RS‑485 (A/B/COM)** | Use twisted pair (shielded). Terminate at bus ends (≈120 Ω). Maintain SELV separation from AC wiring.  |
| **USB‑C (setup only)** | For configuration/UF2 only. Avoid connecting a PC to the USB port while panels are open and mains wiring is exposed; mind ground loops.  |

---

### Pre‑Power Checklist

- All **AC and SELV** cables are routed separately with strain relief.  
- No bridges between **logic GND** and **GND_ISO1/2**; isolation gaps unobstructed.   
- **RS‑485** polarity/termination verified; DI wiring and logic mode match configuration.  
- **Cut Mode** and **Lower/Upper** thresholds set per lamp/driver datasheet; start with light loads.   
- Upstream **MCB/RCD** sized for the load; enclosure closed before applying mains.

---

<a id="4-installation-quick-start"></a>

# 4. Installation & Quick Start

The **DIM‑420‑R1** is a smart dual-channel dimmer with **Modbus RTU** and onboard **USB‑C WebConfig**. Setup has two main stages:

1. **Wiring & power** (24 V + RS‑485 + AC load)  
2. **Digital configuration** (WebConfig → Modbus ID, Cut Mode, etc.)

---

## 4.1 What You Need

| Category            | Item            | Details |
|---------------------|------------------|---------|
| **Hardware**         | DIM‑420‑R1       | DIN-rail dimmer with **2 AC outputs**, **4 DIs**, **4 buttons**, **4 LEDs**, **USB‑C**, **RS‑485** |
|                     | Controller (master) | HomeMaster MiniPLC / MicroPLC or any Modbus RTU master |
|                     | 24 VDC PSU (SELV) | Regulated 24 VDC to `V+ / 0V` (logic + UI). AC loads powered separately. |
|                     | RS‑485 Cable     | Twisted pair (shielded). Use `A/B/COM`, terminate with 120 Ω if needed. |
|                     | USB‑C cable      | For WebConfig via any Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+) (setup only) |
| **Software**         | WebConfig (built-in) | Open `ConfigToolPage.html` in any Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+) |
|                     | PLC/HA YAML (optional) | For ESPHome/Home Assistant: exposes CH/DI/LED control |
| **Field I/O**        | AC Load          | CH1/CH2 outputs to **trailing- or leading-edge dimmable** loads |
|                     | DI Switches      | Wall switches (dry contact). Use `DIx` + `GND`. Momentary/latching supported. |
|                     | RS‑485 bus       | A / B / COM (use shielded twisted pair). COM required on every node |
|                     | Power Terminals  | `V+`, `0V` = logic power (SELV). `Lx/Nx IN/OUT` = mains side. |

> 💡 **Quick path mount:** wire 24 VDC, RS‑485 (A/B/COM), and DI → connect USB‑C → open WebConfig → set Modbus & cut mode → tune thresholds → map DIs/LEDs → save → disconnect USB → go live.

---

## 4.2 Power

The DIM‑420‑R1 uses **24 VDC SELV** for logic, UI, RS‑485, and Web Serial.  
AC power is handled separately by the dimming channels (see §4.4).

### Supply Details

| Type              | Description |
|------------------|-------------|
| **24 VDC Input**   | Primary logic power. Connect `V+` / `0V`. Protected by fuse + TVS. |
| **AC Power**       | CH1/CH2 output sections are powered via `Lx_IN/Nx_IN` terminals. **Do not share logic power and AC domains.** |
| **Internal Rails** | Onboard 5 V + 3.3 V (buck-regulated) for logic, UI, and isolated side. |

### Current

- ~50 mA idle (logic + UI only)
- Add budget if using all 4 LEDs, buttons, and rapid RS‑485 comms.
- AC loads pull from **separate mains lines** — never through the 24 V rail.

---

## 4.3 Networking & Communication

DIM‑420‑R1 supports **RS‑485 Modbus RTU** for runtime control and **USB‑C WebConfig** for setup.

### RS-485 / Modbus RTU


<!-- hm:rs485-order:begin -->
> **Terminal order differs across the HomeMaster range.**
> Always read the silkscreen - do not wire by habit from another module.
> On this module the order is **B-A-COM**.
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

#### Protocol (Modbus defaults)

| Parameter      | Value         |
|----------------|---------------|
| Role           | Slave (DIM‑420‑R1) |
| Address Range  | 1–247 (default = `3`) |
| Baud           | 9600–115200 (default = `19200`) |
| Format         | 8 data bits, No parity, 1 stop bit (8N1) |

---

### 4.3.2 USB‑C (WebConfig)

For setup/diagnostics via any Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+):

#### Steps

1. Connect USB‑C to PC
2. Open `ConfigToolPage.html` (local or hosted)
3. Click **Connect** (Web Serial)
4. Set:
   - **Modbus Address & Baud**
   - Channel **Cut Mode** (Leading/Trailing)
   - **Lower/Upper** thresholds
   - **Input mode**: Momentary/Latching
   - Map **LEDs / Buttons**
5. Click **Save**
6. Disconnect USB → RS‑485 master takes over

> 🔐 If **Connect** is disabled, ensure you're using a Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+) + USB permission is granted. On macOS/Linux, close any app that may be holding the port (e.g., serial monitor).

---

<a id="installation-wiring"></a>

## 4.4 Installation & Wiring

The DIM‑420‑R1 separates **low‑voltage logic** (24 VDC, RS‑485, USB‑C, DIs) from **mains‑side dimmer outputs** (L/N IN/OUT). Use the visuals below when wiring.

---

### 24 VDC Logic Power

Connect regulated **24 VDC (SELV)** to the top‑left POWER terminals `V+` and `0V`.  
This powers the MCU, LEDs, USB‑C (setup), and RS‑485 interface.

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/DIM_24Vdc_PowerSupply.png" width="460" alt="24 VDC logic power wiring">
</div>

---

### Digital Inputs (DI1–DI4)

Connect **potential-free (dry) contacts** — wall switches, push buttons, or relay / open-collector / transistor outputs that simply close the input to its GND return. The module supplies the wetting current from its own 24 V rail; **do not feed external voltage into the input**. Three-wire sensors must be powered from your own supply, with their switching output wired to the input (the module provides no sensor-supply rail).  
Each input has its own paired **Gnd** and must be wired independently.  
Input mode (Momentary/Latching), debounce, invert, and press‑logic are set in WebConfig.

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/DIM_DigitslInputs.png" width="640" alt="Digital inputs wiring">
</div>

> Tip: keep DI wiring separate from mains cabling and provide strain relief.

---

### RS‑485 (Modbus RTU)

Bus hardware and wiring rules: [RS-485 / Modbus RTU](#rs-485--modbus-rtu).

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/DIM_RS485Connection.png" width="720" alt="RS-485 bus connection">
</div>

### USB‑C Port (Front)

For **setup/diagnostics only**:
- In‑browser WebConfig over Web Serial (any Chromium-based browser: Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+)
- Firmware updates via UF2 bootloader

Disconnect USB‑C after commissioning; use RS‑485 for runtime control.

---


<a id="software-ui-configuration"></a>

## 4.5 Software & UI Configuration

You can configure the DIM‑420‑R1 entirely from any Chromium-based browser (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+) using **Web Serial**. No drivers or apps required.

> Firefox: experimental only (Nightly with the Web Serial flag enabled). Safari and stable Firefox are not supported.

> 🔗 **Online WebConfig:**  
> [https://config.home-master.eu/DIM-420-R1/Firmware/v0.1.0/ConfigToolPage.html](https://config.home-master.eu/DIM-420-R1/Firmware/v0.1.0/ConfigToolPage.html)

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/webconfig1.png" width="880" alt="WebConfig landing and Modbus link">
</div>

---

### Browser & Cable

- Use any **Chromium-based browser** (Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+).
- Connect a **USB‑C cable** to the module.
- Power the module with **24 VDC** (USB only provides data).

---

### Modbus Connection

1. Open the WebConfig tool from the link above.
2. Select the current **Modbus Address** and **Baud Rate**.
3. Click **Connect** and allow Serial access.
4. The **Active Modbus Configuration** banner shows detected values.

> Default: Slave ID = **3**, Baud = **19200**, 8N1.

A live **Serial Log** keeps the last 5 messages for quick feedback.

---

### Dimming Channels (CH1 & CH2)

Each dimmer channel can be configured for its intended load and behavior:

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/webconfig2.png" width="880" alt="Channel configuration">
</div>

- **AC Presence / Frequency** badges confirm input signal quality.
- **Load Type:** Lamp (log), Heater (linear), or Key (non‑dimmable).
- **Cutoff Mode:** Leading (RL) or Trailing (RC).
- **Lower/Upper Thresholds:** Clamp range for reliable dimming.
- **Preset Level:** Value used when toggle/on events occur.
- **Percent Slider:** Sends live target; UI reflects actual level (0–255).

Changes apply instantly and persist to flash ~1.5s after the last edit.

---

### Digital Inputs (DI1–DI4)

Configure press logic, target channels, and press actions:

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/webconfig3.png" width="880" alt="Digital input mappings">
</div>

- Input mode: Momentary or Latching
- Mappable press types: Short, Long, Double, Short‑then‑Long
- Actions: Turn on/off, Toggle, Ramp, Go to MAX, Ping‑pong

Each DI has its own mapping per event and an optional invert.

---

### Buttons & LEDs

Configure onboard pushbuttons and indicator LEDs:

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/webconfig4.png" width="880" alt="Buttons and User LEDs">
</div>

- **Buttons:** Trigger actions like Toggle CH1, Ramp up/down, MAX preset.
- **LEDs:** Mode (Steady / Blink) and Source (Channel or None).

Button presses are de‑bounced and detected in firmware. LED states are updated live.

---

### Save & Restore

- Config is stored automatically in flash after changes.
- Settings persist through power loss and reset.

> If Connect is greyed out: check USB cable, browser support (any Chromium-based browser: Chrome, Edge, Opera, Brave, Vivaldi; Chrome/Edge 89+, Opera 76+), and Serial permissions.

---


<a id="5-module-code--technical-specification"></a>

# 5. DIM‑420‑R1 — Technical Specification

---

## 5.1 Diagrams & Pinouts

<div align="center">

| System Block Diagram | MCU Pinout |
|----------------------|------------|
| ![](https://config.home-master.eu/DIM-420-R1/Images/DIM_Diagram.png) | ![](https://config.home-master.eu/DIM-420-R1/Images/DIM_MCU_Pinouts.png) |

| Field Board Layout | MCU Board Layout |
|--------------------|------------------|
| ![](https://config.home-master.eu/DIM-420-R1/Images/FieldBoard_Diagram.png) | ![](https://config.home-master.eu/DIM-420-R1/Images/MCUBoard_Diagram.png) |

</div>

---

## 5.2 I/O Summary

| Interface        | Qty | Description |
|------------------|-----|-------------|
| **Digital Inputs** | 4   | IEC 61131-2 compliant 24 V digital inputs (ISO1212 front-end), dry-contact (module-wetted), with PTC fuse, TVS surge and reverse-polarity protection |
| **Dimming Outputs** | 2 | Phase-cut AC outputs (MOSFET, Leading/Trailing) |
| **User Buttons** | 4   | Local override / toggle / ramp / preset actions |
| **User LEDs**    | 4   | Configurable (CH state, AC presence, DI state) |
| **RS‑485 Bus**   | 1   | Modbus RTU slave (A/B/COM) |
| **USB‑C Port**   | 1   | Configuration & firmware via Web Serial (USB) |
| **Relays**       | 0   | Not present (uses solid-state AC dimming) |

---

## 5.3 Electrical Specifications


<!-- hm:specs:start -->
| Specification | Details |
|---|---|
| Microcontroller | RP2350A dual-core microcontroller |
| Storage | External QSPI Flash (W25Q32JV) |
| Power Input | 24 V DC nominal |
| File system | LittleFS persistent configuration storage |
| Document revision | DS-DIM-420-R1 Rev. B · 2026-09 · Hardware R1 (V1.0) |
| Digital Inputs | 4 × 24 V DC discrete inputs (DIx + GNDx), dry-contact closure (ISO1212 input receiver; the channel is isolated from the controller, while the loop is wetted from the module's own 24VDC_PROTECTED rail, so there is no galvanic barrier between field and module); per-channel PTC fuse, TVS surge suppression, and EMI filtering |
| Dimmer outputs | 2 × MOSFET phase-cut dimmer channels (leading / trailing edge, selectable); 1 A RMS per channel continuous, Ta ≤ 40 °C |
| User Interface | 4 buttons, 9 LEDs (LED1–LED9) |
| RS-485 | half-duplex Modbus RTU, not galvanically isolated |
| USB | USB-C (ESD protected, configuration and firmware upload) |
| Modbus defaults | Address 3, 19200 baud, 8N1 |
| Operating temperature | 0 °C to +40 °C |
| Storage temperature | −10 °C to +55 °C |
| Relative humidity | 0–90 % RH, non-condensing |
| Ingress protection | IP20 (inside cabinet only) |
| Installation | Indoor control cabinet only; not for outdoor or exposed installation |
| Maximum altitude | 2000 m |
| Pollution degree | 2 |
| Dimensions | 70 × 90.6 × 67.3 mm (L × W × H) |
| DIN width | 4 modules (≈ 70 mm) |
| Mounting | 35 mm DIN rail |
| Enclosure | PC/ABS industrial enclosure |
| Terminal type | Fixed PCB screw terminals (DB129V-5.08), 5.08 mm pitch |
| Wire cross-section | 0.5–2.5 mm² (AWG 20–14) |
| Tightening torque | 0.5 Nm |
| Net weight | 177 g |
| Gross weight | 290 g |
| Pack size | 140 × 125 × 94 mm (L × W × H) |
<!-- hm:specs:end -->

## 5.4 Terminal Map

All terminals are 5.08 mm pitch, 300 V / 20 A rated, 26–12 AWG.

<!-- hm:terminal-map:begin -->

**Top row** (24Vdc | CHANNEL 2 | CHANNEL 1)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | V+ | POWER | 24 V DC input |
| 2 | 0V | POWER | 24 V DC return |
| 3 | L2 | CH2_OUTPUT | Channel 2 dimmed line out (MAINS) |
| 4 | N2 | CH2_OUTPUT | Channel 2 neutral out (MAINS) |
| 5 | L2 | CH2_INPUT | Channel 2 line in (MAINS) |
| 6 | N2 | CH2_INPUT | Channel 2 neutral in (MAINS) |
| 7 | L1 | CH1_OUTPUT | Channel 1 dimmed line out (MAINS) |
| 8 | N1 | CH1_OUTPUT | Channel 1 neutral out (MAINS) |
| 9 | L1 | CH1_INPUT | Channel 1 line in (MAINS) |
| 10 | N1 | CH1_INPUT | Channel 1 neutral in (MAINS) |

**Bottom row** (RS-485 | DIGITAL INPUT)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | B | RS485 | RS-485 data - |
| 2 | A | RS485 | RS-485 data + |
| 3 | COM | RS485 | RS-485 signal reference |
| 4 | I.1 | DI1 | DI1 input |
| 5 | Gnd | DI1 | DI1 return |
| 6 | I.2 | DI2 | DI2 input |
| 7 | Gnd | DI2 | DI2 return |
| 8 | I.3 | DI3 | DI3 input |
| 9 | Gnd | DI3 | DI3 return |
| 10 | I.4 | DI4 | DI4 input |
| 11 | Gnd | DI4 | DI4 return |

**Ports & service interfaces**

| Id | Type | Note |
|----|------|------|
| USB-C | Front panel USB-C port | For setup only (Web Serial & UF2) |

**Housing notes**

- CHANNEL 2 is printed LEFT of CHANNEL 1 on the housing.
- DI pairs read signal-then-Gnd, the opposite of DIO and ALM.
- MIXED VOLTAGE. Mains is present across the whole top row except POWER.
- No per-channel energy metering.

<!-- hm:terminal-map:end -->

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/photo2.png" width="640" alt="DIM-420-R1 Terminal Block">
</div>

---

## 5.5 Absolute Electrical Specifications

| Parameter                | Min   | Typ     | Max    | Notes |
|--------------------------|--------|---------|--------|-------|
| **Supply voltage (V+)**  | 20 V   | 24 V    | 30 V   | SELV; reverse polarity protected |
| **Power consumption**    | –      | 1.85 W  | 3 W    | Logic only (no load) |
| **Logic rails**          | –      | 5 V / 3.3 V | –  | Buck + LDO derived |
| **Isolated rails**       | +5V_ISO1/2 | –     | –     | Internal use for dimmer stage only |
| **Digital inputs**       | –      | –       | 24 VDC | ISO1212 front-end, protected |
| **AC dimmer outputs**    | –      | –       | 110/230 VAC | 2× WMM36N65C4 (MOSFET) |
| **RS-485 Interface**     | –      | –       | 115.2 kbps | TVS/ESD + fail-safe |
| **USB-C (setup only)**   | 5 V    | –       | –     |  |
| **Ambient temperature**  | 0 °C   | –       | +40 °C | 32–104 °F |
| **Humidity (operating)** | –      | –       | 95 %RH | Non-condensing |

---

## 5.6 Protection Features

- **24 V Input**
  - Diode reversed path
  - TVS: **SMBJ33A**
  - High-side P-MOS + fuse (**F1206HI8000V024TM**)

- **DI Channels**
  - ISO1212 IEC 61131-2 digital-input front-end
  - PTC: **1206L016WR**
  - TVS: **SMBJ26CA**

- **Dimmer Stage**
  - Power switches: **WMM36N65C4**, 650 V
  - Isolation: **SFH6156‑3T** optocouplers
  - Input bridge: **MB6S**
  - Zero-cross & snubber integrated

- **RS‑485**
  - Transceiver: **MAX485**
  - TVS: **SMAJ6.8CA**
  - Pull-up/down: 4.7 kΩ bias
  - External 120 Ω bus termination at segment ends (installer-fitted; not on module)

- **USB-C**
  - USB-UART: **RP2350**
  - ESD Clamp: **PRTR5V0U2X**
  - Data-line resistors: 27 Ω

---

## 5.7 Mechanical

| Attribute             | Value                             |
|-----------------------|-----------------------------------|
| Mounting              | DIN rail (EN50022, 35 mm)         |
| Material              | PC/ABS, V-0                       |
| Color / Finish        | Light Gray / Smoke, Matte         |
| Dimensions (L×W×H)    | 70 × 90.6 × 67.3 mm              |
| DIN width | 4 modules (≈ 70 mm) |
| Terminal Specs        | 26–12 AWG, 0.5–0.6 Nm torque       |

![DIM-420-R1 mechanical drawing](https://config.home-master.eu/DIM-420-R1/Images/Dimension.png)

*Mechanical drawing: front and side view, dimensions in mm*

---

## 5.8 Environmental & Compliance

| Parameter              | Value                             |
|------------------------|-----------------------------------|
| Operating Temp         | 0 °C … +40 °C                      |
| Operating Humidity     | ≤ 95 % RH, non-condensing         |
| Ingress Protection     | IP20                              |
| Pollution Degree       | 2                                 |
| Impulse Voltage        | 2.5 kV                            |
| Operation Class        | Type 1                            |
| Altitude Rating        | ≤ 2000 m                          |
| Certifications         | CE                                |
| RoHS / Pb-free         | ✅ Compliant                      |

---

<a id="6-modbus-rtu-communication"></a>

# 6. Modbus RTU Communication

The DIM‑420‑R1 communicates via **Modbus RTU over RS‑485** as a **slave device**, polled by a PLC, SCADA, or ESPHome-based controller. It exposes **discrete inputs**, **coils**, and **holding registers** for full control and monitoring of the module.

---

## 6.1 Default Communication Settings

| Parameter        | Default     |
|------------------|-------------|
| Slave ID         | `3`         |
| Baud Rate        | `19200`     |
| Framing          | `8N1`       |
| Protocol         | Modbus RTU  |
| Port             | RS‑485 (A/B/COM) |
| Change via       | USB-C WebConfig |

---

## 6.2 Address Map

The following Modbus function codes are used:

- **FC01 / FC05** — Coils (write-triggered actions)
- **FC02** — Discrete Inputs (status flags)
- **FC03 / FC06 / FC16** — Holding Registers (configuration + real-time control)

---

## 6.3 Discrete Inputs (FC02)

| Addr | Name         | Description                              |
|------|--------------|------------------------------------------|
| 1–4  | DI1–DI4      | Digital input state (debounced, inverted) |
| 50   | CH1_ON       | CH1 active (enabled + Level > 0)          |
| 51   | CH2_ON       | CH2 active                                |
| 90–93| LED1–LED4    | Current physical LED output state         |
| 120  | ZC1_OK       | Zero-cross detected on CH1 AC input       |
| 121  | ZC2_OK       | Zero-cross detected on CH2 AC input       |

---

## 6.4 Coils (FC01 / FC05)

Coils are **momentary triggers**. Write `1` to trigger; auto-resets to `0`.

| Addr | Action                  |
|------|-------------------------|
| 200  | CH1 ON (to Preset)      |
| 201  | CH2 ON (to Preset)      |
| 210  | CH1 OFF                 |
| 211  | CH2 OFF                 |
| 300–303 | DI1..DI4 ENABLE      |
| 320–323 | DI1..DI4 DISABLE     |

---

## 6.5 Holding Registers (FC03 / FC06 / FC16)

| Addr (CH1/CH2) | Name        | Range / Type       | Description                            |
|----------------|-------------|--------------------|----------------------------------------|
| 400 / 401      | Level       | 0–255 (U8)         | Output level (0 = OFF)                 |
| 410 / 411      | Lower       | 0–255 (U8)         | Minimum level to light the load        |
| 420 / 421      | Upper       | 0–255 (U8)         | Maximum level                          |
| 430 / 431      | Freq_x100   | Hz×100 (RO)        | Measured AC mains frequency            |
| 440 / 441      | Percent×10  | 0–1000 (U16)       | Target dimming percent ×10             |
| 460 / 461      | LoadType    | 0=Lamp, 1=Heater, 2=Key | Affects mapping and logic         |
| 470 / 471      | CutMode     | 0=Leading, 1=Trailing | Phase-cut mode                      |
| 480 / 481      | Preset      | 0–255              | Value used by CH ON coil               |

> Writing **Percent×10** immediately recalculates and applies **Level** based on LoadType, Lower/Upper limits.

---

## 6.6 Register Usage Examples

| Operation                        | Write To / Read From      |
|----------------------------------|----------------------------|
| Turn CH1 ON                      | Coil `200` ← 1            |
| Set CH2 OFF                      | Coil `211` ← 1            |
| Set CH1 to 50%                   | Reg `440` ← 500           |
| Change CH2 to Trailing edge     | Reg `471` ← 1             |
| Clamp CH1 Level (e.g. 25–200)   | Reg `410` ← 25, `420` ← 200 |
| Disable DI3                     | Coil `322` ← 1            |
| Enable DI3                      | Coil `302` ← 1            |

---

## 6.7 Polling Recommendations

- **Interval**: 500–1000 ms recommended for discrete input/holding register polling
- **Write timing**: Momentary coils are safe to write every 1–2 seconds max
- **Avoid flooding**: Do not poll coils or write continuously at high speed
- **Sync strategy**: Read current Level before changing Percent to avoid flicker

---

## 6.8 Additional Notes

- All config/state is **mirrored** over Modbus and Web Serial snapshot
- Modbus address and baud rate are editable via USB-C (WebConfig)
- Disabling a DI via coil makes its press events inert until re-enabled

---

<a id="7-esphome-integration-guide"></a>

# 7. ESPHome Integration Guide

The DIM‑420‑R1 integrates natively with ESPHome and Home Assistant via **Modbus RTU** using a plug-and-play **YAML package**.  
Local press-logic and dimming run on the module; the ESPHome package additionally exposes all channels, DI events, LEDs and feedback as Home Assistant entities.

---

## 7.1 Installation via `packages:` Block

Add the DIM‑420‑R1 using the official GitHub YAML:

```yaml
packages:
  dim1:
    url: https://github.com/isystemsautomation/homemaster-dev
    ref: main
    files:
      - path: DIM-420-R1/Firmware/v0.1.0/default_dim_420_r1_plc/default_dim_420_r1_plc.yaml
        vars:
          dim_prefix: "DIM#1"
          dim_id: dim_1
          dim_address: 5
    refresh: 1d
```

> Replace `dim_address` with the actual **Modbus ID** of your device.  
> `dim_prefix` controls the name of entities in Home Assistant (e.g., `DIM#1 CH1 Level`).

---

## 7.2 Required UART/Modbus Setup

Add this to your `configuration.yaml` if not using a package:

```yaml
uart:
  tx_pin: 17
  rx_pin: 16
  baud_rate: 19200

modbus:
  id: modbus_bus
  turnaround_time: 100ms
  send_wait_time: 250ms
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


> The DIM‑420‑R1 supports 9600–115200 baud. Defaults to 19200/8N1/ID 3.

---

## 7.3 Exposed Entities (Per Package)


| Entity Type     | Description                                 |
|------------------|---------------------------------------------|
| `switch:`        | CH1/CH2 ON triggers (momentary)             |
| `number:`        | Level, Lower, Upper, Preset, Percent        |
| `select:`        | Cut Mode, Load Type                         |
| `binary_sensor:` | DI1–DI4, ZC1 OK, ZC2 OK, CH1/CH2 ON, LEDs   |

Example:

- `DIM#1 CH1 On` (switch) → writes coil 200  
- `DIM#1 CH1 Percent` (number) → writes register 440  
- `DIM#1 DI1` (binary_sensor) → maps discrete input 1  
- `DIM#1 LED1` (binary_sensor) → LED status from Modbus

---

## 7.4 Override & Acknowledge Actions

The included YAML handles:
- **Ramp** via `button:` components (step up/down)
- **Preset recall** via `switch:` (CH ON)
- **DI disable/enable** via modbus write
- **Button logic** via controller or mapped automation

> Use the `on_turn_on:` + `delay:` + `switch.turn_off:` pattern for all **momentary actions** (e.g., toggles).

---

## 7.5 Home Assistant Tips

- **Device classification** is already embedded in the package
- Add `device_class: light` to numeric outputs if desired
- Use ESPHome’s `delta` filters to prevent value flooding
- Use `entity_id: contains "DIM#1"` for dashboard grouping
- All sensors/entities are safe to publish with `on_value:` logic

---

<a id="8-programming--customization"></a>

# 8. Programming & Customization

---

## 8.1 Supported Languages

- **Arduino / PlatformIO** 
- **C++** (direct RP2040 SDK)
- *(MicroPython partially supported, but not recommended for precise dimming)*

---

## 8.2 Flashing the Module

The DIM‑420‑R1 includes a **USB‑C interface** for:

- WebConfig diagnostics
- Firmware updates via **UF2**
- Serial flashing via **Arduino IDE / PlatformIO**

### UF2 Drag-and-Drop Method

1. **Hold Button 1 + Button 2**
2. Connect USB-C
3. A drive named `RPI-RP2` will appear
4. Drag your `firmware.uf2` into it
5. Device reboots into normal mode

### Flash via Arduino or PlatformIO

1. Connect USB-C
2. Optional: press Reset (or hold U3+U4 for hard reset)
3. Upload via selected COM port

### Button Mapping (Front Panel)

<div align="center">
  <img src="https://config.home-master.eu/DIM-420-R1/Images/buttons1.png" width="400" alt="DIM-420-R1 Button Mapping (U1–U4)">
</div>

| Button | Label | Default Function | Special Use                         |
|--------|-------|------------------|-------------------------------------|
| 1      | U.1   | Action 1         | Hold with U.2 → Enter BOOT/UF2 mode |
| 2      | U.2   | Action 2         | Paired with U.1                     |
| 3      | U.3   | Action 3         | Hold with U.4 → Reset to firmware   |
| 4      | U.4   | Action 4         | Paired with U.3                     |


---

## 8.3 Arduino / PlatformIO Notes

### Required Libraries

#include <Arduino.h>
#include <ModbusSerial.h>
#include <SimpleWebSerial.h>
#include <Arduino_JSON.h>
#include <LittleFS.h>
#include <utility>
#include <math.h>
#include "pico/time.h"          // time_us_64(), add_alarm_in_us(), alarm_id_t

---

<a id="9-maintenance--troubleshooting"></a>

# 9. Maintenance & Troubleshooting

---

## LED Status

| LED  | Meaning                     |
|------|-----------------------------|
| **PWR** | Steady = Power OK          |
| **TX**  | Blinks = Sending Modbus    |
| **RX**  | Blinks = Receiving Modbus  |
| **U.1–U.4** | Firmware-controlled    |

---

## Common Issues

| Symptom                 | Fix / Tip                                 |
|--------------------------|--------------------------------------------|
| No RS‑485 Comms         | Check A/B polarity, Slave ID, baud         |
| LED not working         | Confirm LED source and mode in WebConfig   |
| DI not detected         | Use correct GND pair and debounce logic    |
| No USB detection        | Close all serial monitors;                 |
| CH not dimming          | Check ZC presence, Cut Mode, Lower/Upper   |

---

<a id="10-open-source--licensing"></a>

# 10. Open Source & Licensing

HomeMaster is published under more than one licence, because the parts have
different origins. The table says which licence covers what, and where the terms
are.

| What | Licence | Terms |
|---|---|---|
| Hardware design — schematics, PCB layout, BOM | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [about the licence](https://opensource.org/license/cern-ohl-w) |
| Our ESPHome configuration — `default_dim_420_r1_plc.yaml`, `default_dim_420_r1_plc_full.yaml`, `default_dim_420_r1_plc_lite.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |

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

---

<a id="11-downloads"></a>

# 11. Downloads

| Item               | Link                                                                 |
|--------------------|----------------------------------------------------------------------|
| **Firmware Source**   | [`/Firmware/v0.1.0/default_DIM_420_R1`](https://github.com/isystemsautomation/homemaster-dev/tree/site/DIM-420-R1/Firmware/v0.1.0/default_DIM_420_R1) |
| **ESPHome Config**    | [`default_dim_420_r1_plc.yaml`](https://github.com/isystemsautomation/homemaster-dev/blob/main/DIM-420-R1/Firmware/v0.1.0/default_dim_420_r1_plc/default_dim_420_r1_plc.yaml) |
| **WebConfig Tool**    | [Online Version](https://config.home-master.eu/DIM-420-R1/Firmware/v0.1.0/ConfigToolPage.html) |
| **Schematics (PDF)**  | [`/Schematics`](https://github.com/isystemsautomation/homemaster-dev/tree/site/DIM-420-R1/Schematics) |
| **Mechanical Images** | See `/Images/` in repo                                             |
| **Datasheet**         | [`DIM-420-R1_Datasheet.pdf`](https://config.home-master.eu/DIM-420-R1/Manuals/DIM-420-R1_Datasheet.pdf) |

---

<a id="12-support"></a>

# 12. Support

Need help using, wiring, or flashing the DIM‑420‑R1? Try these:

- 💼 [Official Support Portal](https://www.home-master.eu/support)
- 🔧 [WebConfig Tool](https://config.home-master.eu/DIM-420-R1/Firmware/v0.1.0/ConfigToolPage.html)
- 🎥 [YouTube Tutorials](https://youtube.com/@HomeMaster)
- 💬 [Reddit Community](https://reddit.com/r/HomeMaster)
- 🧪 [Hackster Projects](https://hackster.io/homemaster)
- 📷 [Instagram](https://instagram.com/home_master.eu)

> Or open an issue on GitHub if you're a developer or tester.

---

## Compliance & Certifications

The DIM-420-R1 module is CE marked. **ISYSTEMS AUTOMATION S.R.L.** (HomeMaster® brand)
maintains the technical documentation and a signed EU Declaration of Conformity (DoC).

### Applicable EU directives

- **EMC Directive 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Class B emissions),
  EN 55035:2017 + A11:2020 (immunity); tested by Idvorsky Laboratories Ltd., Belgrade, Serbia
  (Job #1648, 20 April 2026)
- **Low Voltage Directive 2014/35/EU** — EN 62368-1:2020 + A11:2020; in-house dielectric and isolation
  test by ISYSTEMS AUTOMATION S.R.L. internal compliance laboratory
- **RoHS Directive 2011/65/EU** — EN IEC 63000 technical documentation

### Compliance documents

| Document | File |
|---|---|
| EU Declaration of Conformity (DoC) | [DoC_DIM-420-R1.pdf](https://config.home-master.eu/DIM-420-R1/Manuals/DoC_DIM-420-R1.pdf) |
| Datasheet | [DIM-420-R1_Datasheet.pdf](https://config.home-master.eu/DIM-420-R1/Manuals/DIM-420-R1_Datasheet.pdf) |

### Trademark

**HomeMaster®** is a registered European Union trademark of ISYSTEMS AUTOMATION S.R.L.,
EUTM No. 019082911, registered with EUIPO on 15 January 2025.

---

**Manufacturer:** ISYSTEMS AUTOMATION S.R.L. (HomeMaster® brand)
**Registered office (registered office):** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania
**Office / Contact address:** Diligentei 18, Ploiesti, Romania
**CUI / VAT:** RO 21537032
**EUID:** ROONRC.J2007000919293
**Telephone:** +40 747 757 798
**Website:** [https://www.home-master.eu](https://www.home-master.eu)
