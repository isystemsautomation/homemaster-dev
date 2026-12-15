# HomeMaster OpenTherm Gateway

<a href="https://devices.esphome.io/devices/homemaster-openthermgateway/"><img src="https://media.esphome.io/made-for-esphome/made-for-esphome-black-on-white.svg" alt="Made for ESPHome" height="28"></a>

![Device](https://config.home-master.eu/OpenthermGateway/Images/opentherm.png)

**Part No.:** OTGW-R1 · **Hardware Version:** V1.0 · **Manufacturer:** ISYSTEMS AUTOMATION S.R.L.

| Resource | Link |
|---|---|
| 🛒 Product page | [home-master.eu](https://www.home-master.eu/shop/opentherm-gateway-59) |
| 📁 Repository | [GitHub](https://github.com/isystemsautomation/homemaster-dev) |
| 📄 Datasheet (PDF) | [OpenTherm_Datasheet.pdf](https://config.home-master.eu/OpenthermGateway/Manuals/OpenTherm_Datasheet.pdf) |
| 📄 UK PSTI statement (PDF) | [PSTI_OpenthermGateway.pdf](https://config.home-master.eu/OpenthermGateway/Manuals/PSTI_OpenthermGateway.pdf) |
| ⚙️ Default Firmware (YAML) | [opentherm.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/OpenthermGateway/Firmware/opentherm.yaml) |
| 📝 Changelog | [CHANGELOG.md](Firmware/CHANGELOG.md) |
| 🔧 Schematics | [Schematics/](https://github.com/isystemsautomation/homemaster-dev/tree/site/OpenthermGateway/Schematics) |
| 🏠 Maker | [home-master.eu](https://www.home-master.eu/) |

## Contents

1. [Overview](#1-overview)
2. [Quick Start](#2-quick-start)
3. [Safety](#3-safety)
4. [Hardware](#4-hardware)
5. [Installation and Wiring](#5-installation-and-wiring)
6. [Commissioning and Home Assistant](#6-commissioning-and-home-assistant)
7. [Heating Control (firmware 1.3.0)](#7-heating-control-firmware-130)
8. [Firmware Updates](#8-firmware-updates)
9. [Troubleshooting](#9-troubleshooting)
10. [Reference](#10-reference)
11. [Support & Community](#11-support--community)
12. [Compliance & Certifications](#12-compliance--certifications)
13. [License](#13-license)

## 1. Overview

<a id="description"></a>
### 1.1 Description

The HomeMaster OpenTherm Gateway is an ESP32 **OpenTherm master** (not a Modbus slave) for OpenTherm®-compatible boilers. It exposes full boiler telemetry in Home Assistant via pre-installed ESPHome, and from firmware **1.3.0** it runs the heating schedule and the weather-compensation curve on the device itself. A dry-contact relay and two 1-Wire buses are included. Terminal D1 can be switched from a temperature sensor to an external contact that disables central heating and domestic hot water while it is closed.

The device initiates all OpenTherm communication with the boiler (boiler must be OpenTherm slave — standard for OT-capable boilers). If no boiler is connected, OpenTherm entities are unavailable but the relay and 1-Wire functions continue to operate.

This repository includes the full ESPHome configuration used on shipped devices (including vendor OTA update settings).

<a id="key-advantages"></a>
### 1.2 Key advantages

- ESP32 **OpenTherm master** (not a Modbus slave) exposing full boiler telemetry — modulation, flame, temperatures, faults — in Home Assistant.
- **Heating schedule and weather compensation run on the device.** Weekday and weekend comfort windows, a flow-temperature curve from the outside temperature, and a manual mode that leaves the boiler setpoint alone. The schedule keeps running with no Home Assistant connection.
- Includes a dry-contact **relay** and **2× 1-Wire** buses. D1 can instead be an external dry contact.
- **ESPHome pre-installed**; native Home Assistant API — no MQTT, no register mapping.
- **Improv** Wi-Fi onboarding; runs local and offline.
- Open hardware (**CERN-OHL-W v2**) and firmware (**MIT**) — no vendor lock-in.

<a id="features"></a>
### 1.3 Features

- ESP32-WROOM-32U-N16 (16 MB flash)
- OpenTherm interface (OT+ / OT-)
- Relay output: 1 × SPDT relay (component), only **C and NC** terminals exposed externally — functionally **SPST-NC**. System limit: 3 A @ 250 VAC (resistive), 750 VA @ 250 VAC max, 90 W @ 30 VDC max. *Relay output is separated from the mains primary by reinforced insulation (serial numbers OTGW-R1-2618-xxxx: basic — see [Relay output](#56-relay-output)).*
- Two 1-Wire buses. D1 can be switched to an external dry contact (see [External contact on D1](#74-external-contact-on-d1))
- Power input options: 24 V DC or 85-265 V AC
- USB Type-C
- Wi-Fi 2.4 GHz (pre-certified radio module) and Bluetooth
- Typical power consumption: **3 W**
- ESPHome pre-installed
- OTA updates (ESPHome + HTTP)
- Improv provisioning
- DIN-rail mounting
- Modular architecture: MCU Board + Relay Board

<a id="tested-boilers"></a>
### 1.4 Boiler compatibility

This gateway acts as an **OpenTherm master** and works with any boiler that supports OpenTherm in slave mode — which is the standard configuration on every OT-capable boiler.

HomeMaster does not keep a list of individually tested boiler models; the brand notes below say what to expect.

**OpenTherm support across brands — what to expect:**

- **Best support:** Viessmann, Intergas, Atag — broad model coverage and complete OT command set.
- **Works well:** Bosch, Buderus, Remeha, and most modern modulating gas boilers from major EU brands.
- **Limited:** Worcester — very few models in their range expose OpenTherm.
- **Not OpenTherm:** Vaillant boilers using the VR66 controller use proprietary eBus, not OT. Older Vaillant systems with VR65 do support OT.

<a id="quick-start"></a>
## 2. Quick Start

1. Mount the device on 35 mm DIN rail inside a closed control cabinet.
2. Connect ONE power input (24 V DC at +V/0V, OR 85–265 V AC at L/N).
3. Wire OT+ and OT− to the boiler's OpenTherm terminals.
4. Power on, open https://improv-wifi.com, and provision Wi-Fi via Bluetooth.
5. Within **15 minutes** of power-on, open ESPHome Device Builder → click **Take control** to import the configuration and establish the API encryption key. Then add the device in Home Assistant (Settings → Devices & Services → ESPHome). See [Commissioning and Home Assistant](#6-commissioning-and-home-assistant).

## 3. Safety

<a id="electrical-and-safety-notes"></a>
### 3.1 Electrical and safety notes

> ⚠️ **Safety — read before installation:**
> - **L / N terminals carry hazardous mains voltage.** Installation
>   by qualified personnel only.
> - **Use only ONE power input at a time** (24 V DC or AC L/N).
>   Never connect multiple power inputs simultaneously.
> - **Disconnect all power before wiring changes.**
> - Relay output is **not internally fused** — always add an
>   external fuse or circuit breaker on the load circuit.
> - Install inside a closed control cabinet only.
>   Protect all terminals from accidental contact.
> - **24 V DC input** is SELV (Safety Extra-Low Voltage).
> - The 24 V DC input is protected against reverse polarity
>   by a Schottky diode (STPS340U).
> - Follow local electrical code and boiler manufacturer
>   OpenTherm wiring requirements.
> - Units with serial numbers OTGW-R1-2618-xxxx only: the relay contacts (C/NC) and the L/N supply terminals are separated by basic insulation. Connect C/NC only to the same mains supply that feeds L/N, or to SELV/LPS circuits.

Details in [Relay output](#56-relay-output).

## 4. Hardware

<a id="mechanical-and-environmental"></a>
### 4.1 Specifications

<!-- hm:specs:start -->
| Specification | Details |
|---|---|
| Microcontroller | ESP32-WROOM-32U-N16 (dual-core) |
| Power Input | 24 V DC nominal or 85–265 V AC, 47–63 Hz (L / N) |
| Document revision | DS-OpenthermGateway Rev. B · 2026-09 · Hardware V1.0 |
| Relay outputs | 1 × relay, C and NC only (SPST-NC); 3 A @ 250 VAC per contact (module limit) |
| Temperature Inputs | 2 × 1-Wire (DS18B20 compatible) |
| User Interface | 1 button, 4 LEDs (PWR, 1 user, 1 status, relay state) |
| OpenTherm Interface | 1 × OpenTherm bus (OT+ / OT−) with optocoupler isolation |
| Wi-Fi | Wi-Fi (ESP32) |
| USB | USB-C (ESD protected, CC detection, data to ESP32) |
| Typical Power Consumption | 3 W |
| Operating temperature | 0 °C to +40 °C |
| Storage temperature | −10 °C to +55 °C |
| Relative humidity | 0–90 % RH, non-condensing |
| Ingress protection | IP20 (inside cabinet only) |
| Installation | Indoor control cabinet only; not for outdoor or exposed installation |
| Maximum altitude | 2000 m |
| Pollution degree | 2 |
| Dimensions | 35.5 × 90.6 × 67.3 mm (L × W × H) |
| DIN width | 2 modules (≈ 35.5 mm) |
| Mounting | 35 mm DIN rail |
| Enclosure | PC/ABS industrial enclosure |
| Terminal type | Fixed PCB screw terminals (DB129V-5.08 / DB129R-5.08), 5.08 mm pitch |
| Wire cross-section | 0.5–2.5 mm² (AWG 20–14) |
| Tightening torque | 0.5 Nm |
| Net weight | 129 g |
| Gross weight | 226 g |
| Pack size | 140 × 96 × 95 mm (L × W × H) |
<!-- hm:specs:end -->

### 4.2 Mechanical drawing

![Opentherm Gateway mechanical drawing](https://config.home-master.eu/OpenthermGateway/Images/OTGWDimensions.png)

*Mechanical drawing: front and side view, dimensions in mm*

<a id="pinout"></a>
### 4.3 Pinout

![Pinout](https://config.home-master.eu/OpenthermGateway/Images/pinout.png)

<!-- hm:relay-nc:begin -->
> ⚠️ **NC relay (reserve):** The onboard relay exposes **C and NC only** (no NO
> terminal). When the device is unpowered or the relay is switched OFF, the NC
> contact is **closed** and the load is **powered**. This channel is a
> **reserve** for the installer — use it where equipment must switch **on** if
> the panel loses power. Do not treat it as a normal failsafe-off output; use a
> module with NO/SPDT contacts (e.g. DIO-430-R1) for pumps, valves and heaters
> that must stay off when unpowered.
<!-- hm:relay-nc:end -->

<a id="terminal-reference"></a>
### 4.4 Terminal reference

<!-- hm:terminal-map:begin -->

**Top row** (1 WIRE | OT)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | Gnd | ONEWIRE | 1-Wire ground |
| 2 | D1 | ONEWIRE | 1-Wire bus 1 data |
| 3 | D2 | ONEWIRE | 1-Wire bus 2 data |
| 4 | +5V | ONEWIRE | 1-Wire sensor supply, max 50 mA |
| 5 | O+ | OT | OpenTherm bus positive |
| 6 | O- | OT | OpenTherm bus negative |

**Bottom row** (24Vdc | 220Vac | RELAY)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | 0V | POWER_DC | 24 V DC return |
| 2 | +V | POWER_DC | 24 V DC input |
| 3 | L | POWER_AC | AC line 85-265 V (MAINS) |
| 4 | N | POWER_AC | AC neutral (MAINS) |
| 5 | C | RELAY | Relay common |
| 6 | NC | RELAY | Relay normally closed |

**Ports & service interfaces**

| Id | Type | Note |
|----|------|------|
| USB-C |  |  |

**Housing notes**

- No RS-485 bus. The gateway talks OpenTherm to the boiler and reaches the controller over the network.
- Relay exposes C and NC only. There is no NO terminal and the contact is CLOSED when the relay is de-energised, so the load is powered by default.
- Two 1-Wire buses (D1, D2) share one Gnd and one +5V.
- The +5V rail is 50 mA - one third of the WLD and STR rails.
- Dual supply, 24 V DC or 230 V AC. Use one at a time.

<!-- hm:terminal-map:end -->

> The +5V terminal is an auxiliary output for powering 1-Wire sensors only.
> Do not connect other loads to this terminal.

> **D1** is 1-Wire bus 1 in the factory configuration. **D1 External Contact** turns it into a dry contact to Gnd. **D2** stays a temperature input.

<a id="gpio-map"></a>
### 4.5 GPIO map

All hardware-assigned GPIOs are listed below.
Do not reassign reserved GPIOs in custom ESPHome YAML.

| GPIO | Function | User-configurable |
|---|---|---|
| GPIO4 | 1-Wire Bus 1 (D1 terminal), or an external dry contact when **D1 External Contact** is on | No — reserved |
| GPIO5 | 1-Wire Bus 2 (D2 terminal) — strapping pin, pulled HIGH via 10 kΩ at boot | No — reserved |
| GPIO21 | OpenTherm IN (OT−) via optocoupler | No — reserved |
| GPIO26 | OpenTherm OUT (OT+) via optocoupler | No — reserved |
| GPIO25 | User LED U.1 | Yes — add to ESPHome YAML as output |
| GPIO32 | Relay output | No — reserved |
| GPIO33 | Status LED U.2 (inverted) — ESPHome status_led | No — reserved |
| GPIO35 | Button input (inverted, input only) | No — reserved |

<a id="led-and-button-behaviour"></a>
### 4.6 LEDs and button

#### LEDs

The device has 4 LEDs on the front panel: **PWR**, **O.1**, **U.1**, **U.2**.
O.1 reflects the relay output state. U.2 is the ESPHome status LED (GPIO33).
U.1 is user-assignable via ESPHome YAML.

| LED | Behaviour | Meaning |
|---|---|---|
| PWR | Solid ON | Device is powered |
| O.1 | Solid ON | Relay is energised |
| U.1 | Firmware-controlled | Configurable via ESPHome YAML |
| U.2 | Off | Normal operation — no warning or error |
| U.2 | Slow blink (~1 Hz) | Warning active. Warnings include Wi-Fi disruption and the native API being present with **no client connected** |
| U.2 | Fast blink | Error found during setup |
| U.2 | Blink pattern | OTA update in progress |

> U.2 is the ESPHome `status_led` (GPIO33). Its patterns follow the ESPHome
> `status_led` component (slow blink = warning, fast blink = setup error, off =
> OK). U.1 is user-assignable via ESPHome YAML automations.
> LED colours are not documented here — refer to the physical device or BOM.

> **Firmware 1.1.0 and later:** the native API is encrypted. Until Home Assistant (or another
> API client) connects with the device encryption key, there is no API client, so
> **U.2 slow-blinks continuously from boot until the device is adopted**. On 1.0.7
> the API was unencrypted and U.2 usually went dark soon after Wi-Fi came up. After
> upgrading to 1.1.0, a slow-blinking U.2 means the device is waiting to be
> commissioned — not that it has failed.

#### Button (GPIO35)
The physical button is exposed as a binary sensor in ESPHome (`button_1`).
Default behaviour: read-only input — pressing it triggers the `button_1`
binary sensor.
You can add automations in ESPHome or Home Assistant to assign actions
(e.g., restart device, toggle relay).

## 5. Installation and Wiring

<a id="installation"></a>
### 5.1 DIN rail mounting
- Mount on 35 mm DIN rail. The device occupies 2 DIN modules (≈ 35.5 mm width).
- Install only inside a ventilated control cabinet.
- The cabinet must include a protective front plate covering all terminals and a closing protective door.
- Not suitable for outdoor or exposed installation.

### 5.2 Terminal wiring
- Terminal type: Fixed PCB screw terminals, 5.08 mm pitch.
- Wire cross-section: 0.5–2.5 mm² (AWG 20–14), solid or stranded copper.
- Use ferrules for stranded wire. Tightening torque: 0.5 Nm.
- All wiring terminals must be protected against accidental contact by an insulating front plate, wiring duct, or terminal cover. **Exposed live terminals are not permitted.**

<a id="cable-recommendations--shield-grounding"></a>
### 5.3 Cable recommendations & shield grounding

#### General routing rules
- Route low-level signal cables (1-Wire / OT) separately from mains, relay output, contactors, and power wiring.
- If crossing power cables is unavoidable, cross at 90°.
- Keep cable runs as short as practical; avoid long parallel runs next to high-current conductors.

#### OpenTherm cable
- Construction: twisted pair.
- Overall shield recommended in cabinets or high-EMI environments.
- Conductor: 0.5–2.5 mm², stranded copper — the terminal range.

#### 1-Wire cable
- Recommended: shielded 3-core (+5V / DATA / GND).
- High-EMI or long runs: shielded pairs with an overall shield.
- Topology: **daisy-chain (bus) only** — star wiring is not supported.
- Keep sensor stubs ≤ 0.5 m.
- Maximum total bus length: **100 m** (standard DS18B20 with external power).
- Maximum recommended sensors per bus: **10** (with correct topology).

#### Shield grounding
- Bond cable shields to cabinet PE/EMC ground at the controller side only (single-end bonding).
- Do not connect shields directly to signal terminals (1-Wire / OT).
- If both ends are in equipotential-bonded cabinets, both-end bonding is permitted using proper 360° clamps.

<a id="wiring"></a>
### 5.4 Power input

| Input | Terminals | Range |
|---|---|---|
| 24 V DC | +V / 0V | 24 V DC nominal |
| AC Mains | L / N | 85–265 V AC |

| 24 V DC Input | 230 V AC Input |
|:---:|:---:|
| ![24V DC wiring](https://config.home-master.eu/OpenthermGateway/Images/OpenTherm_24Vdc.png)<br>*Connect +V to positive (24 V DC), 0V to negative. Use only one power input at a time.* | ![230V AC wiring](https://config.home-master.eu/OpenthermGateway/Images/OpenTherm_230Vac.png)<br>*Connect L to line (live), N to neutral. Include external fuse on the L conductor.* |
| Connect + to V+, − to 0V | Connect Live to L, Neutral to N |

### 5.5 OpenTherm bus
Connect OT+ and OT− between the gateway and the boiler OpenTherm interface.
Keep OT wiring separated from mains and relay output conductors.

### 5.6 Relay output

The relay output (C, NC) is separated from the mains primary (L/N) by reinforced insulation on units with serial numbers **OTGW-R1-2627-xxxx and later**.

> ⚠ **Serial numbers OTGW-R1-2618-xxxx (first production batch, 10 units) — use restriction:**
> On these units the insulation between L/N and the relay output is basic. Connect the relay output (C, NC) only to:
> - the **same mains supply** circuit as the L/N input of this device, OR
> - a **SELV** (Safety Extra-Low Voltage) circuit, OR
> - a **Limited Power Source (LPS)** circuit per EN 62368-1.
>
> A different mains phase, an isolated mains source or a higher voltage class is **not permitted** on these units.

The relay output is a 1 × SPDT relay (component), but only **C and NC** terminals are exposed externally — functionally **SPST-NC**.
System load limits: **3 A @ 250 VAC** (resistive) · **750 VA @ 250 VAC** max · **90 W @ 30 VDC** max.

> ⚠️ The relay output is **not internally fused**. Always add an external fuse or circuit breaker. Use an external contactor for loads above 3 A or for inductive / high-inrush loads.

### 5.7 1-Wire sensors
⚠️ **One sensor per bus by default.** The shipped configuration does not pin sensor addresses. With multiple sensors on the same 1-Wire bus, ESPHome reads the first sensor it discovers — assignment is non-deterministic across reboots. For multiple sensors per bus, set explicit `address:` values in YAML (visible in ESPHome logs at boot).

Two independent 1-Wire channels support DS18B20-compatible temperature sensors.

| OpenTherm Bus | Relay Output | 1-Wire Sensors |
|:---:|:---:|:---:|
| ![OT wiring](https://config.home-master.eu/OpenthermGateway/Images/OpenTherm_OTConnection.png)<br>*Connect OT+ and OT− to the boiler OpenTherm terminals.* | ![Relay wiring](https://config.home-master.eu/OpenthermGateway/Images/OpenTherm_RelayConnection.png)<br>*NC contact is closed when relay is de-energised — load is powered by default. Add external fuse on the load circuit.* | ![1-Wire wiring](https://config.home-master.eu/OpenthermGateway/Images/OpenTherm_1WireConnection.png)<br>*Use daisy-chain topology only. Connect +5V, DATA (D1 or D2), and Gnd. Keep stubs ≤ 0.5 m.* |
| Connect OT+ and OT− to boiler | C and NC contacts only | Daisy-chain only · stubs ≤ 0.5 m |

#### 1-Wire bus notes

- Maximum total bus length: **100 m** (DS18B20 with external power).
- Maximum recommended sensors per bus: **10**
  (with correct topology).
- For multiple sensors on one bus: assign explicit `address` values
  via ESPHome YAML. Addresses are visible in ESPHome logs at boot.
  See [ESPHome Dallas Temperature docs](https://esphome.io/components/sensor/dallas_temp.html).
- **D1 as a contact.** With **D1 External Contact** on, D1 is no longer a temperature bus. Wire a dry contact between D1 and Gnd. The board already pulls D1 up with 2.2 kΩ to +5 V; do not add another pull-up. D2 stays a temperature input. GPIO5 (D2) is a strapping pin and must not be used as a contact. Behaviour: [External contact on D1](#74-external-contact-on-d1).

## 6. Commissioning and Home Assistant

<a id="network-requirements"></a>
### 6.1 Network requirements

- Device and Home Assistant must be on the **same subnet**.
- **mDNS** must be functional on the network for auto-discovery.
  In VLAN setups, configure an mDNS repeater or use a static IP
  assigned via ESPHome YAML.
- ESPHome API uses **TCP port 6053**. Ensure this port is not blocked
  by firewall rules between the device and Home Assistant.
- Vendor-managed OTA updates require outbound **HTTPS (port 443)**
  access to GitHub Pages from the device.

<a id="commissioning-firmware-110"></a>
### 6.2 How commissioning works (firmware 1.1.0 and later)

From firmware **1.1.0** the factory image ships with an encrypted native API and a
timed provisioning window (EN 18031-1 / RED Art. 3(3)(d)). Commissioning has two
stages: put the device on Wi-Fi, then adopt it so each unit gets its own API
encryption key. No key is baked into the published factory binary — that binary is
identical for every unit and downloadable by anyone, so a baked-in key would be
public.

<a id="first-boot--wi-fi-setup"></a>
### 6.3 Wi-Fi provisioning with Improv

The device supports **Improv Wi-Fi** via [improv-wifi.com](https://improv-wifi.com) in Chrome or Edge, over BLE or USB Serial. This is the primary setup method.

1. Power on the device
2. Open https://improv-wifi.com
3. Connect via USB or Bluetooth
4. Enter Wi-Fi credentials
5. Wait for connection

> **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial — a bug in the site's Improv SDK, not in the device. If it doesn't work, use https://web.esphome.io in Chrome or Edge: connect the device with a USB-C cable → **Connect** → select "CP2102N USB to UART Bridge Controller" → **Configure Wi-Fi**. Do not click Install.

ℹ️ BLE Improv provisioning is open (`authorizer: none`) until the device successfully connects to Wi-Fi the first time. Provision in a private location and avoid leaving an un-provisioned device powered on within BLE range of untrusted devices.

If Wi-Fi credentials change later, power-cycle the device to reopen the 15-minute provisioning window, then provision again with Improv over BLE or USB.

After Wi-Fi connects, the device appears in ESPHome Device Builder / Home Assistant discovery. Complete adoption as described in [Take control / adoption](#66-take-control--adoption) and [Encryption key](#67-encryption-key--save-it). Until that is done, U.2 slow-blinks — expected from 1.1.0.

<a id="usb-serial-driver--port-access"></a>
### 6.4 USB serial driver & port access

The USB Type-C port uses a **Silicon Labs CP2102N** USB-to-UART bridge for serial console, Improv Wi-Fi provisioning over USB Serial, and ESPHome USB flashing.

- **Windows** — The CP210x driver installs automatically via **Windows Update** on first connect. The port appears as `COMx` in Device Manager.
- **macOS** — Install the **Silicon Labs CP210x VCP driver**, then **enable its system extension**: on **macOS 15 / 26**, open **System Settings → General → Login Items & Extensions → Extensions**; on older macOS, use **System Settings → Privacy & Security** and allow the Silicon Labs extension. Log out and back in, or reboot, if prompted.
- **Linux** — Support is **in-kernel** (`cp210x`). Add your user to the **`dialout`** group (`sudo usermod -aG dialout $USER`), then log out and back in. The port appears as `/dev/ttyUSB0` or similar.

**Bluetooth (BLE Improv):** no driver is needed. **Web Bluetooth** works in Chrome/Edge on most platforms; on **desktop Linux** it is **off by default** (use USB Serial or enable the browser flag); **Firefox** and **iOS** do not support Web Bluetooth — use USB Serial or Chrome/Edge on Android for BLE provisioning.

### 6.5 Provisioning window (15 minutes)

After power-on the device accepts initial configuration for **15 minutes**. When the
window closes:

- new native API clients are refused
- BLE Improv stops accepting credentials

**Power-cycle the device** to reopen the window for another 15 minutes. Serial
provisioning over USB continues to work regardless, because it requires physical
access.

### 6.6 Take control / adoption

![ESPHome Device Builder discovery with Take control](https://config.home-master.eu/OpenthermGateway/Images/take-control-discovery.png)

The device appears in ESPHome Device Builder as `homemaster-opentherm-<mac>`
running `homemaster.opentherm_gateway` (1.1.0 or later). Press **Take control** to import the
full configuration into your dashboard. That step generates the **API encryption
key** and **OTA password** for this device.

### 6.7 Encryption key — save it

![ESPHome Encryption Key dialog](https://config.home-master.eu/OpenthermGateway/Images/encryption-key-dialog.png)

![Device info showing firmware 1.1.0 and Show encryption key](https://config.home-master.eu/OpenthermGateway/Images/device-info-firmware-1.1.0.png)

Each device gets its own key at commissioning. Save it — you need it when moving
the device to another Home Assistant instance or re-adding it after removal. You
can retrieve it later from **Device info → Show encryption key**.

Until Home Assistant connects with that key, U.2 keeps slow-blinking (no API
client). Once HA is connected, U.2 goes out under normal conditions.

<a id="home-assistant-integration"></a>
### 6.8 Home Assistant integration

After Wi-Fi provisioning, the device appears automatically in:
- **ESPHome Dashboard** — for configuration and logs
- **Home Assistant** — under Settings → Devices & Services → ESPHome

Click **Take control** in ESPHome Device Builder to import the full configuration, establish the per-device API encryption key, and manage firmware yourself (see [6.6](#66-take-control--adoption)).

#### ⚠️ Note on taking control
After taking control, vendor-managed OTA updates stop working
unless you keep the `http_request`, `ota: platform: http_request`,
and `update` blocks from the original configuration in your YAML.

If you remove these blocks, update via ESPHome OTA or USB instead.

⚠️ `import_full_config: true` in the `dashboard_import:` block will overwrite any local edits to your YAML on every dashboard import. After your first successful import, set it to `false` (or remove the `dashboard_import:` block entirely) if you want to keep custom changes.

#### ESPHome compatibility
- Minimum ESPHome version for firmware **1.1.0** and **1.3.0**: **2026.7.0** (`esphome.min_version`)

<a id="heating-control"></a>
## 7. Heating Control (firmware 1.3.0)

From firmware **1.3.0** the gateway writes the central-heating flow setpoint itself. The loop starts 20 seconds after boot and then runs every 30 seconds. Domestic hot water is not part of the schedule. A closed external contact is the only thing that turns DHW off.

### 7.1 Clock

Home Assistant supplies the **UTC clock** while an API client is connected. The device asks every 15 minutes and sets its clock from the instant Home Assistant returns. **SNTP** is the clock when Home Assistant is absent; that needs outbound NTP (UDP port 123).

Home Assistant does **not** set the time zone. ESPHome applies a zone from Home Assistant only when the Home Assistant time platform has no timezone of its own. This firmware sets `Europe/Berlin` so a factory image never inherits the zone of the machine that built it. At boot, and whenever either setting changes, **UTC Offset** and **Summer Time** replace that default.

| Setting | Default | Meaning |
|---|---|---|
| UTC Offset | +1 h | Standard-time offset from UTC, in quarter hours, from −12 to +14 |
| Summer Time | Europe | Daylight-saving rule: Off, Europe, North America, Australia, New Zealand |

`Off` is standard time all year. Europe moves one hour forward on the last Sunday in March and back on the last Sunday in October. The factory pair (UTC+1, Europe) is central European time.

If neither clock is valid yet, the gateway stays inside the comfort window. An unknown time does not turn the heating off.

![UTC Offset and Summer Time in Home Assistant](https://config.home-master.eu/OpenthermGateway/Images/ha-time-zone.png)

*UTC Offset 2.0 h and Summer Time set to Europe. Home Assistant does not replace these.*

### 7.2 Schedule

Monday to Friday use the weekday window. Saturday and Sunday use the weekend window. A window that starts later than it ends runs through midnight. **Comfort Window** is on inside the window.

| Setting | Default |
|---|---|
| Weekday Comfort Start | 17:00 |
| Weekday Comfort End | 23:00 |
| Weekend Comfort Start | 09:00 |
| Weekend Comfort End | 23:00 |

Inside the window, with **Weather Compensation** on and an outside temperature available, the flow follows the curve. With compensation off, or with no outside reading, the flow is **Fixed Flow Setpoint** (default 55 °C).

Outside the window the flow is **Eco Flow Setpoint** (default 35 °C) and central heating stays enabled. The schedule changes the setpoint. It does not switch the boiler off.

![Outside the comfort window: CH on, setpoint 35 °C](https://config.home-master.eu/OpenthermGateway/Images/ha-gateway-overview.png)

*Outside the comfort window the flow setpoint is the eco value, 35 °C, and central heating stays on.*

![Comfort window on, fixed flow setpoint 55 °C](https://config.home-master.eu/OpenthermGateway/Images/ha-comfort-window.png)

*Inside the comfort window, with no outside temperature, the flow setpoint is the fixed value, 55 °C.*

**Heating Automatic** off: the gateway stops writing **Boiler CH Setpoint** and stops turning **Boiler CH Enable** on. Set both by hand. A closed external contact still forces them off.

![Heating Automatic off, setpoint held at 40 °C, CH off](https://config.home-master.eu/OpenthermGateway/Images/ha-manual-setpoint.png)

*Heating Automatic off: the setpoint stays at 40 °C and central heating stays off.*

### 7.3 Weather compensation

**Weather Compensation** is on by default. The curve is a straight line between two points, then clamped to 20–80 °C and to **Boiler Max CH Setpoint** when that value is known (default 80 °C).

| Point | Outside | Flow |
|---|---|---|
| Cold | −15 °C | 65 °C |
| Warm | +15 °C | 35 °C |

The four numbers are **Curve Cold Outside**, **Curve Cold Flow**, **Curve Warm Outside** and **Curve Warm Flow**.

**Outside Temperature Source** chooses the reading. The default, **Boiler, then 1-Wire, then Home Assistant**, uses the first one that has a value:

1. **Boiler Outside Temperature**, from the boiler over OpenTherm. Shown by default from 1.3.0.
2. A 1-Wire sensor. Bus 2 (D2) is preferred. Bus 1 (D1) is used only when D1 is not an external contact.
3. **Outside Temperature Input**, a number written by Home Assistant or by hand. It expires 30 minutes after the last write and is not kept across a restart.

The other options are **Boiler**, **1-Wire Bus 1**, **1-Wire Bus 2** and **Home Assistant**. **1-Wire Bus 1** has no reading while D1 is an external contact.

**Outside Temperature In Use** is the value the curve is using. **Flow Setpoint By Curve** is the curve result, before the schedule substitutes the eco setpoint.

![Outside temperature 0 °C from Home Assistant, curve flow 50 °C](https://config.home-master.eu/OpenthermGateway/Images/ha-outside-ha.png)

*Outside temperature 0 °C written from Home Assistant. The curve sets the flow to 50 °C.*

![Outside temperature from 1-Wire bus 2, curve flow 35 °C](https://config.home-master.eu/OpenthermGateway/Images/ha-outside-1wire.png)

*Outside temperature from 1-Wire bus 2. At the warm end of the curve the flow is 35 °C.*

<a id="external-contact-on-d1"></a>
### 7.4 External contact on D1

**D1 External Contact** is off by default, so D1 is 1-Wire bus 1. Turning it on stores the mode and reboots the device. D1 is then a dry contact to ground.

Wire the contact between D1 and Gnd (see [1-Wire bus notes](#57-1-wire-sensors)). Closed is ground. The board already has a 2.2 kΩ pull-up to +5 V. D2 is unchanged.

**External Contact** reports the filtered state. It is unknown while D1 is a 1-Wire input. The filter is 5 seconds in each direction; a bounce restarts the timer.

![D1 external contact enabled and open, CH and DHW on](https://config.home-master.eu/OpenthermGateway/Images/ha-contact-open.png)

*D1 External Contact on and the contact open. Central heating and domestic hot water stay on.*

Closed: **Boiler CH Enable** and **Boiler DHW Enable** are turned off. If the contact is already closed at boot, that happens immediately, before the 5 second filter. Turning either enable back on while the contact is closed turns it off again. This runs on the device, with or without Wi-Fi and Home Assistant.

![External contact closed, CH and DHW off](https://config.home-master.eu/OpenthermGateway/Images/ha-contact-closed.png)

*External contact closed. Central heating and domestic hot water are off.*

Open again: domestic hot water is turned back on if it was off. Central heating follows **Heating Automatic** and the schedule. It is not forced on.

1-Wire bus 1 is not read while contact mode is on.

<a id="device-behaviour-reference"></a>
### 7.5 Device behaviour reference

| Condition | CH Enable | DHW Enable | CH setpoint | Relay | OT Bus |
|---|---|---|---|---|---|
| Heating Automatic on, contact open, inside the window | Turned on | Unchanged | Curve, or Fixed Flow Setpoint | Controlled by HA | Active polling |
| Heating Automatic on, contact open, outside the window | Turned on | Unchanged | Eco Flow Setpoint | Controlled by HA | Active polling |
| Heating Automatic off, contact open | Left as set | Unchanged | Left as set | Controlled by HA | Active polling |
| External contact closed | Forced off | Forced off | Not written | Controlled by HA | Active polling |
| Wi-Fi lost | Schedule continues | Schedule continues | Schedule continues | Holds last state | Continues polling |
| HA disconnected | Schedule continues; clock falls back to SNTP | Schedule continues | Schedule continues | Holds last state | Continues polling |
| ESP reboot | Restores ON, then the contact or the schedule may change it | Restores ON; a closed contact turns it off | Restored, then the schedule may write it | Restores OFF (NC closes) | Restarts polling |
| OT communication failure | As above | As above | As above | Unchanged | Retries |
| No boiler connected to OT | CH/DHW entities unavailable | CH/DHW entities unavailable | Unavailable | Unaffected | No response |

> ⚠️ After reboot CH Enable and DHW Enable restore to ON
> (`restore_mode: RESTORE_DEFAULT_ON`). The relay restores to OFF —
> NC contact closes and the load is powered.
> A closed external contact turns CH and DHW back off before the first
> OpenTherm frame. Verify the relay behaviour is safe for your installation
> before deploying.

<a id="firmware-updates"></a>
## 8. Firmware Updates

The device supports two firmware update methods:

### 8.1 ESPHome updates (user-controlled)

After taking control in ESPHome Dashboard, firmware can be updated manually:

- Build new firmware from ESPHome
- Upload via OTA or USB
- Full control over configuration

> **Upgrading 1.0.7 → 1.1.0:** commissioning changes. After the update, U.2
> slow-blinks until the API encryption key is established and Home Assistant
> reconnects. Complete **Take control** / re-add the device with the new key as
> in [Commissioning and Home Assistant](#6-commissioning-and-home-assistant).

### 8.2 Managed updates (HTTP)

The device also supports vendor-provided firmware updates.

A firmware update entity is exposed in Home Assistant, allowing the device to check for new firmware versions and install updates directly.

This mechanism uses the `update.http_request` component with a hosted firmware manifest,
downloading updates over HTTPS directly to the device.

If a newer firmware version is available, it can be installed directly from Home Assistant.

The device polls the firmware manifest every 6 hours (`update_interval: 6h`). To disable vendor-managed OTA, remove the `update:`, `http_request:`, and `ota: platform: http_request` blocks from your YAML. Updates will then only be possible via ESPHome OTA or USB.

> ℹ️ **OTA security:** OTA updates are downloaded over HTTPS from GitHub Pages. Trust depends on the security of the HomeMaster GitHub account; firmware files are not separately signed. If you need a stricter trust model, take control in ESPHome Dashboard and manage updates yourself.

> ⚠️ **OTA safety:** Do not interrupt a firmware update once started.
> If an OTA update is interrupted mid-flash, the device may fail to boot.
> If this occurs, reflash via USB-C using ESPHome or the ESP flashing tool.
> ESPHome safe mode is active for the first 10 boot attempts after a
> failed OTA — connect via USB and reflash to recover.

<a id="troubleshooting"></a>
## 9. Troubleshooting

| Symptom | Checks | Action |
|---|---|---|
| Device not in HA or ESPHome Dashboard | PWR LED solid ON? U.2 slow-blinking? Same subnet as HA? Within 15 min of power-on? | Wait for Wi-Fi. Slow-blink U.2 usually means no API client yet — finish [commissioning](#6-commissioning-and-home-assistant). If Wi-Fi itself failed, power-cycle to reopen the 15-minute provisioning window and re-run Improv (BLE or USB) at [improv-wifi.com](https://improv-wifi.com). If USB on improv-wifi.com fails, use web.esphome.io → Connect → Configure Wi-Fi. |
| U.2 slow-blinks after flashing 1.1.0 or later, device otherwise works | Has the device been adopted in Home Assistant or ESPHome Device Builder? | Slow blink means no API client is connected. Complete **Take control** and add the device to Home Assistant. The LED goes out once Home Assistant connects. |
| No OpenTherm communication — all OT entities unavailable | OT+ / OT− connected? Boiler OpenTherm enabled in boiler settings? Short circuit on OT terminals? | - Check OT+ / OT− are firmly connected at both ends (no loose ferrules in the screw terminals).<br>- Verify OpenTherm is enabled in the boiler installer menu (often disabled by default).<br>- Confirm the boiler is OT-compliant. Some Vaillant models use eBus (e.g. VR66) and are not OpenTherm; most Worcester models do not support OT. Check the boiler manual.<br>- Look at ESPHome logs:<br>&nbsp;&nbsp;- `[opentherm] Timeout` → no response from boiler. Recheck wiring and that boiler-side OT is enabled.<br>&nbsp;&nbsp;- `[opentherm] Invalid response` → electrical noise. Re-route OT cable away from mains and use shielded twisted pair. |
| 1-Wire sensor shows unknown or no value | Sensor wired correctly (+5V, DATA, Gnd)? Stubs ≤ 0.5 m? Daisy-chain topology? **D1 External Contact** on? | Contact mode stops reading bus 1. Bus 2 is unaffected. If multiple sensors on one bus, assign explicit addresses in YAML. |
| Schedule is an hour or two off | **UTC Offset** and **Summer Time** | Home Assistant does not set the zone. Set both to the house. Factory default is UTC+1 with the Europe rule. |
| Comfort window stays on all day | Is either clock valid? | With no Home Assistant and no NTP the gateway stays in the comfort window. It does not turn the heating off for lack of a clock. |
| Boiler CH Setpoint will not stay where it was set | **Heating Automatic** | While that switch is on, the gateway rewrites the setpoint every 30 seconds. Turn it off to control the setpoint and CH Enable by hand. |
| CH and DHW turn off and will not stay on | **D1 External Contact**, **External Contact** | A closed contact forces both off, including at boot and with no Wi-Fi. Open the contact, or turn **D1 External Contact** off (the device reboots). |
| Relay does not switch | `Relay` switch entity enabled in HA? Wiring on C / NC correct? | Check external fuse or breaker. Note: NC contact is closed by default — load is powered when relay is OFF. |
| Relay switches but load does not work | External power connected to load circuit? Relay is dry-contact — it does not supply power. | Add external power supply to the load circuit. Use external contactor for inductive loads above 3 A. |
| Firmware update fails | Device has internet access? | Check manifest URL reachable: `https://isystemsautomation.github.io/homemaster-dev/OpenthermGateway/Firmware/manifest.json`. If `http_request`/`update` blocks removed from YAML, use ESPHome OTA instead. |
| Wi-Fi credentials changed, device unreachable | — | Power-cycle the device to reopen the 15-minute provisioning window, then set new credentials with Improv (BLE or USB) at [improv-wifi.com](https://improv-wifi.com) in Chrome or Edge. If USB on improv-wifi.com fails, use web.esphome.io → Connect → Configure Wi-Fi. |
| Device completely unreachable | Boot loop? OTA interrupted? | Reflash via USB. CP2102N bridge — Linux auto (add user to dialout), Windows auto via Windows Update, macOS needs the CP210x VCP driver with its extension enabled (see [6.4](#64-usb-serial-driver--port-access)). Use `https://web.esphome.io` (Chrome/Edge) or ESPHome Dashboard → Install → Plug into computer. USB can be connected with or without external power — no backfeed risk. |
| OT communication verification without HA | — | ESPHome Dashboard → Logs → look for `[opentherm]` lines: `Received response` = OK · `Timeout` = check wiring · `Invalid response` = check for electrical noise on OT line. Add `web_server: port: 80` to YAML for browser interface at `http://<device_ip>`. |

Expected device behaviour in each state is listed in [Device behaviour reference](#75-device-behaviour-reference).

## 10. Reference

<a id="entity-reference"></a>
### 10.1 Entity reference

<details>
<summary>Click to expand full entity reference table</summary>

| Entity | Type | Default | Description |
|---|---|---|---|
| Button | Binary Sensor | Enabled | Physical button (GPIO35) |
| ESP Status | Binary Sensor | Enabled | Wi-Fi / API connection status |
| Relay | Switch | Enabled | Dry-contact relay output (GPIO32) |
| Heating Automatic | Switch | Enabled, on | When on, the gateway writes the CH setpoint and turns CH on. When off, both are left as set |
| Weather Compensation | Switch | Enabled, on | Curve from the outside temperature. Off uses Fixed Flow Setpoint inside the comfort window |
| Comfort Window | Binary Sensor | Enabled | On inside the weekday or weekend window |
| D1 External Contact | Switch | Enabled, off (config) | Off: D1 is 1-Wire. On: D1 is a dry contact. Changing it reboots the device |
| External Contact | Binary Sensor | Enabled | Closed contact, after a 5 s filter. Unknown while D1 is 1-Wire. Closed disables CH and DHW |
| Weekday Comfort Start | Datetime | Enabled, 17:00 (config) | Monday–Friday window start |
| Weekday Comfort End | Datetime | Enabled, 23:00 (config) | Monday–Friday window end |
| Weekend Comfort Start | Datetime | Enabled, 09:00 (config) | Saturday and Sunday window start |
| Weekend Comfort End | Datetime | Enabled, 23:00 (config) | Saturday and Sunday window end |
| Fixed Flow Setpoint | Number | Enabled, 55 °C (config) | Flow when compensation is off or no outside temperature is available |
| Eco Flow Setpoint | Number | Enabled, 35 °C (config) | Flow outside the comfort window |
| Curve Cold Outside | Number | Enabled, −15 °C (config) | Cold end of the curve |
| Curve Cold Flow | Number | Enabled, 65 °C (config) | Flow at the cold end |
| Curve Warm Outside | Number | Enabled, +15 °C (config) | Warm end of the curve |
| Curve Warm Flow | Number | Enabled, 35 °C (config) | Flow at the warm end |
| Outside Temperature Source | Select | Enabled (config) | Boiler, then 1-Wire, then Home Assistant |
| Outside Temperature Input | Number | Enabled (config) | Outside temperature written from Home Assistant. Expires after 30 minutes |
| Outside Temperature In Use | Sensor | Enabled | Reading the curve is using |
| Flow Setpoint By Curve | Sensor | Enabled | Curve result before the schedule substitutes the eco setpoint |
| UTC Offset | Number | Enabled, +1 h (config) | Standard-time offset. Home Assistant does not replace this |
| Summer Time | Select | Enabled, Europe (config) | Daylight-saving rule. Home Assistant does not replace this |
| Boiler CH Enable | Switch | Enabled | Enable central heating |
| Boiler DHW Enable | Switch | Enabled | Enable domestic hot water |
| Boiler CH Setpoint | Number | Enabled | CH flow setpoint 20–80 °C. Rewritten every 30 s while Heating Automatic is on |
| Boiler DHW Setpoint | Number | Enabled | DHW setpoint 35–65 °C |
| Boiler Water Temperature | Sensor | Enabled | Boiler flow temperature |
| Boiler Relative Modulation Level | Sensor | Enabled | Burner modulation % |
| Boiler Flame On | Binary Sensor | Enabled | Flame active |
| Boiler CH Active | Binary Sensor | Enabled | CH mode active |
| Boiler DHW Active | Binary Sensor | Enabled | DHW mode active |
| Boiler Fault Indication | Binary Sensor | Enabled (diagnostic) | Boiler fault flag |
| Boiler Service Request | Binary Sensor | Enabled (diagnostic) | Service due |
| Boiler Lockout Reset | Binary Sensor | Enabled (diagnostic) | Lockout reset flag |
| Boiler Low Water Pressure | Binary Sensor | Enabled (diagnostic) | Low pressure fault |
| Boiler Flame Fault | Binary Sensor | Enabled (diagnostic) | Flame sensor fault |
| Boiler Air Pressure Fault | Binary Sensor | Enabled (diagnostic) | Air pressure fault |
| Boiler Water Overtemperature | Binary Sensor | Enabled (diagnostic) | Overtemperature fault |
| Boiler DHW Setpoint Transfer Enabled | Binary Sensor | Enabled (diagnostic) | DHW setpoint transfer capability |
| Boiler Max CH Setpoint Transfer Enabled | Binary Sensor | Enabled (diagnostic) | Max CH setpoint transfer capability |
| Boiler DHW Setpoint RW | Binary Sensor | Enabled (diagnostic) | DHW setpoint read/write capability |
| Boiler Max CH Setpoint RW | Binary Sensor | Enabled (diagnostic) | Max CH setpoint read/write capability |
| 1-Wire Bus 1 Temperature | Sensor | Enabled | GPIO4 temperature sensor |
| 1-Wire Bus 2 Temperature | Sensor | Enabled | GPIO5 temperature sensor |
| Firmware Update | Update | Enabled | Vendor OTA update entity |
| WiFi Signal | Sensor | Enabled (diagnostic) | RSSI in dBm |
| ESP IP Address | Text Sensor | Enabled (diagnostic) | Device IP address |
| ESPHome Version | Text Sensor | Enabled (diagnostic) | Running ESPHome version |
| ESP Uptime Human | Text Sensor | Enabled (diagnostic) | Human-readable uptime |
| ESP32 Temperature | Sensor | Enabled (diagnostic) | Internal chip temperature |
| Boiler Return Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler DHW Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler Outside Temperature | Sensor | Enabled | Outside temperature reported by the boiler. First choice for the curve |
| Boiler CH Pressure | Sensor | **Disabled** | Requires boiler support |
| Boiler DHW Flow Rate | Sensor | **Disabled** | Requires boiler support |
| Boiler Storage Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler Collector Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler CH2 Flow Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler DHW2 Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler Exhaust Temperature | Sensor | **Disabled** | Requires boiler support |
| Boiler Max CH Setpoint | Number | **Disabled** | Requires boiler support |
| Boiler Max Relative Modulation | Number | **Disabled** | Requires boiler support |
| Boiler OTC Heat Curve Ratio | Number | **Disabled** | Requires boiler support |
| Boiler Cooling Enable | Switch | **Disabled** | Requires boiler support |
| Boiler OTC Active | Switch | **Disabled** | Requires boiler support |
| Boiler CH2 Active | Switch | **Disabled** | Requires boiler support |
| Boiler Summer Mode Active | Switch | **Disabled** | Requires boiler support |
| Boiler DHW Block | Switch | **Disabled** | Requires boiler support |
| Boiler Diagnostic Indication | Binary Sensor | **Disabled** | Extended diagnostic |

</details>

<a id="default-firmware-configuration"></a>
### 10.2 Default firmware configuration

The full shipped configuration is available in the repository:
[opentherm.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/OpenthermGateway/Firmware/opentherm.yaml)

<details>
<summary>Click to expand full ESPHome configuration</summary>

```yaml
esphome:
  name: homemaster-opentherm
  name_add_mac_suffix: true
  friendly_name: HomeMaster OpenTherm Gateway
  min_version: 2026.7.0
  project:
    name: homemaster.opentherm_gateway
    version: "1.3.0"
  includes:
    - "<driver/gpio.h>"
  on_boot:
    # After one_wire setup (priority BUS). setup() drives GPIO4 high for
    # ~480 µs; in contact mode return the pin to a floating input. D1 already
    # has a 2.2 kΩ pull-up on the board.
    - priority: -100
      then:
        - lambda: |-
            if (!id(d1_contact_mode)) {
              return;
            }
            gpio_set_direction(GPIO_NUM_4, GPIO_MODE_INPUT);
            gpio_set_pull_mode(GPIO_NUM_4, GPIO_FLOATING);
            if (gpio_get_level(GPIO_NUM_4) != 0) {
              return;
            }
            // CH/DHW Enable restore to ON. Do not wait for the 5 s filter.
            ESP_LOGW("d1", "External contact closed at boot — CH/DHW disabled immediately");
            id(d1_force_heat_off).execute();
        # Restored timezone before the first schedule pass. Home Assistant
        # syncs the UTC clock only. The zone stays on UTC Offset and Summer
        # Time: this image sets a timezone on the Home Assistant time
        # platform, and ESPHome then ignores the zone Home Assistant sends.
        - script.execute: apply_tz

esp32:
  variant: esp32
  board: esp32dev
  flash_size: 16MB
  framework:
    type: esp-idf

logger:

api:
  encryption:
    # No `key:` here — intentional and required. The key is set during
    # provisioning. A key baked into a publicly published factory binary
    # would be identical on every unit, i.e. equivalent to no key at all.

provisioning:
  timeout: 15min
  on_timeout:
    then:
      - logger.log: "Provisioning window closed. Power-cycle the device to reopen it."

wifi:
  on_connect:
    then:
      - delay: 10s
      - component.update: firmware_update

esp32_improv:
  authorizer: none

improv_serial:

dashboard_import:
  package_import_url: github://isystemsautomation/homemaster-dev/OpenthermGateway/Firmware/opentherm.yaml@main
  import_full_config: true

http_request:

ota:
  - platform: esphome
  - platform: http_request

update:
  - platform: http_request
    id: firmware_update
    name: "Firmware Update"
    source: https://isystemsautomation.github.io/homemaster-dev/OpenthermGateway/Firmware/manifest.json
    update_interval: 6h

# Home Assistant supplies the UTC clock while an API client is connected.
# The platform asks every 15 minutes. It does not replace the time zone:
# ESPHome applies a Home Assistant zone only when this platform has no
# timezone key of its own. SNTP is the clock when Home Assistant is absent.
# Europe/Berlin is the image default so a factory build does not inherit the
# build machine's zone. UTC Offset and Summer Time replace it at boot and
# whenever those two settings change.
time:
  - platform: homeassistant
    id: ha_time
    timezone: Europe/Berlin
  - platform: sntp
    id: sntp_time
    timezone: Europe/Berlin

globals:
  - id: d1_contact_mode
    type: bool
    restore_value: true
    initial_value: "false"
  # Set only after an inhibit, so the filtered sensor's first OFF at boot
  # (contact open) does not force CH/DHW Enable back on.
  - id: d1_inhibit_latched
    type: bool
    restore_value: false
    initial_value: "false"
  # millis() of the last Outside Temperature Input write. Not restored:
  # nothing has been pushed yet after a restart.
  - id: ha_outside_at
    type: uint32_t
    restore_value: false
    initial_value: "0"

opentherm:
  id: ot_bus
  in_pin: GPIO21
  out_pin: GPIO26

binary_sensor:
  - platform: template
    id: d1_contact
    name: "External Contact"
    lambda: |-
      if (!id(d1_contact_mode)) {
        return {};
      }
      return gpio_get_level(GPIO_NUM_4) == 0;
    filters:
      - delayed_on_off: 5s
    on_press:
      - lambda: |-
          if (!id(d1_contact_mode)) {
            return;
          }
          ESP_LOGW("d1", "External contact closed — disabling CH and DHW");
          id(d1_force_heat_off).execute();
    on_release:
      - lambda: |-
          if (!id(d1_contact_mode) || !id(d1_inhibit_latched)) {
            return;
          }
          id(d1_inhibit_latched) = false;
          ESP_LOGI("d1", "External contact open — heating follows the schedule again");
          if (!id(ot_dhw_enable).state) {
            id(ot_dhw_enable).turn_on();
          }
          id(apply_heat_control).execute();

  - platform: status
    id: esp_status
    name: "ESP Status"
    entity_category: diagnostic

  - platform: gpio
    id: button_1
    name: "Button"
    pin:
      number: GPIO35
      inverted: true
      mode:
        input: true

  - platform: template
    id: in_comfort
    name: "Comfort Window"
    icon: mdi:calendar-clock
    lambda: |-
      auto t = id(ha_time).now();
      if (!t.is_valid()) t = id(sntp_time).now();
      // No clock yet: stay in comfort, same as the thermostat. An unknown
      // time must not shut the heating off.
      if (!t.is_valid()) return true;
      const int mins = t.hour * 60 + t.minute;
      // sunday = 1, saturday = 7.
      const bool weekend = (t.day_of_week == 1 || t.day_of_week == 7);
      const int on = weekend
          ? (id(sch_we_on).hour * 60 + id(sch_we_on).minute)
          : (id(sch_wd_on).hour * 60 + id(sch_wd_on).minute);
      const int off = weekend
          ? (id(sch_we_off).hour * 60 + id(sch_we_off).minute)
          : (id(sch_wd_off).hour * 60 + id(sch_wd_off).minute);
      if (on == off) return false;
      if (on < off) return mins >= on && mins < off;
      return mins >= on || mins < off;

  - platform: opentherm
    # Core (minimum) set: IDs 0, 5, 6.
    fault_indication:
      id: ot_fault_indication
      name: "Boiler Fault Indication"
      entity_category: diagnostic
    flame_on:
      id: ot_flame_on
      name: "Boiler Flame On"
    ch_active:
      id: ot_ch_active
      name: "Boiler CH Active"
    dhw_active:
      id: ot_dhw_active
      name: "Boiler DHW Active"
    service_request:
      id: ot_service_request
      name: "Boiler Service Request"
      entity_category: diagnostic
    lockout_reset:
      id: ot_lockout_reset
      name: "Boiler Lockout Reset"
      entity_category: diagnostic
    low_water_pressure:
      id: ot_low_water_pressure
      name: "Boiler Low Water Pressure"
      entity_category: diagnostic
    flame_fault:
      id: ot_flame_fault
      name: "Boiler Flame Fault"
      entity_category: diagnostic
    air_pressure_fault:
      id: ot_air_pressure_fault
      name: "Boiler Air Pressure Fault"
      entity_category: diagnostic
    water_over_temp:
      id: ot_water_over_temp
      name: "Boiler Water Overtemperature"
      entity_category: diagnostic
    dhw_setpoint_transfer_enabled:
      id: ot_dhw_setpoint_transfer_enabled
      name: "Boiler DHW Setpoint Transfer Enabled"
      entity_category: diagnostic
    max_ch_setpoint_transfer_enabled:
      id: ot_max_ch_setpoint_transfer_enabled
      name: "Boiler Max CH Setpoint Transfer Enabled"
      entity_category: diagnostic
    dhw_setpoint_rw:
      id: ot_dhw_setpoint_rw
      name: "Boiler DHW Setpoint RW"
      entity_category: diagnostic
    max_ch_setpoint_rw:
      id: ot_max_ch_setpoint_rw
      name: "Boiler Max CH Setpoint RW"
      entity_category: diagnostic

    # Extended set (model-dependent). Disabled by default.
    diagnostic_indication:
      id: ot_diagnostic_indication
      name: "Boiler Diagnostic Indication"
      entity_category: diagnostic
      disabled_by_default: true

one_wire:
  - platform: gpio
    id: ow_bus_1
    pin: GPIO4

  - platform: gpio
    id: ow_bus_2
    pin: GPIO5

interval:
  - interval: 60s
    then:
      - if:
          condition:
            lambda: 'return !id(d1_contact_mode);'
          then:
            - component.update: ow_bus_1_temperature
  - interval: 30s
    startup_delay: 20s
    then:
      - script.execute: apply_heat_control

sensor:
  - platform: uptime
    id: esp_uptime
    internal: true
    update_interval: 60s

  - platform: wifi_signal
    id: wifi_signal_db
    name: "WiFi Signal"
    update_interval: 60s
    entity_category: diagnostic

  - platform: internal_temperature
    id: esp32_temperature
    name: "ESP32 Temperature"
    update_interval: 60s
    entity_category: diagnostic

  - platform: opentherm
    # Core (minimum) set: IDs 17, 24.
    t_boiler:
      id: ot_t_boiler
      name: "Boiler Water Temperature"
      unit_of_measurement: "°C"
    rel_mod_level:
      id: ot_rel_mod_level
      name: "Boiler Relative Modulation Level"
      unit_of_measurement: "%"

    # Extended set (model-dependent). Disabled by default.
    t_ret:
      id: ot_t_ret
      name: "Boiler Return Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true
    t_dhw:
      id: ot_t_dhw
      name: "Boiler DHW Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true
    t_outside:
      id: ot_t_outside
      name: "Boiler Outside Temperature"
      unit_of_measurement: "°C"
    ch_pressure:
      id: ot_ch_pressure
      name: "Boiler CH Pressure"
      unit_of_measurement: "bar"
      disabled_by_default: true
    dhw_flow_rate:
      id: ot_dhw_flow_rate
      name: "Boiler DHW Flow Rate"
      unit_of_measurement: "l/min"
      disabled_by_default: true
    t_collector:
      id: ot_t_collector
      name: "Boiler Collector Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true
    t_flow_ch2:
      id: ot_t_flow_ch2
      name: "Boiler CH2 Flow Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true
    t_dhw2:
      id: ot_t_dhw2
      name: "Boiler DHW2 Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true
    t_exhaust:
      id: ot_t_exhaust
      name: "Boiler Exhaust Temperature"
      unit_of_measurement: "°C"
      disabled_by_default: true

  - platform: dallas_temp
    id: ow_bus_1_temperature
    one_wire_id: ow_bus_1
    name: "1-Wire Bus 1 Temperature"
    unit_of_measurement: "°C"
    update_interval: never

  - platform: dallas_temp
    id: ow_bus_2_temperature
    one_wire_id: ow_bus_2
    name: "1-Wire Bus 2 Temperature"
    unit_of_measurement: "°C"

  # Outside temperature after the source select. The curve reads this.
  - platform: template
    id: outside_temp
    name: "Outside Temperature In Use"
    unit_of_measurement: "°C"
    device_class: temperature
    state_class: measurement
    accuracy_decimals: 1
    update_interval: 30s
    lambda: |-
      auto usable = [](float v) { return !std::isnan(v); };
      const bool boiler_ok = id(ot_t_outside).has_state() && usable(id(ot_t_outside).state);
      const uint32_t at = id(ha_outside_at);
      const bool ha_ok = at != 0 && (millis() - at) < 1800000 &&
                         usable(id(ha_outside_in).state);
      // D1 in contact mode is not a temperature sensor.
      const bool bus1_ok = !id(d1_contact_mode) &&
                           id(ow_bus_1_temperature).has_state() &&
                           usable(id(ow_bus_1_temperature).state);
      const bool bus2_ok = id(ow_bus_2_temperature).has_state() &&
                           usable(id(ow_bus_2_temperature).state);
      auto from_wire = [&]() -> optional<float> {
        if (bus2_ok) return id(ow_bus_2_temperature).state;
        if (bus1_ok) return id(ow_bus_1_temperature).state;
        return {};
      };

      const auto src = id(src_outside).current_option();
      if (src == "Boiler")
        return boiler_ok ? optional<float>(id(ot_t_outside).state) : optional<float>(NAN);
      if (src == "1-Wire Bus 1")
        return bus1_ok ? optional<float>(id(ow_bus_1_temperature).state) : optional<float>(NAN);
      if (src == "1-Wire Bus 2")
        return bus2_ok ? optional<float>(id(ow_bus_2_temperature).state) : optional<float>(NAN);
      if (src == "Home Assistant")
        return ha_ok ? optional<float>(id(ha_outside_in).state) : optional<float>(NAN);
      // Boiler, then 1-Wire, then Home Assistant.
      if (boiler_ok) return optional<float>(id(ot_t_outside).state);
      if (optional<float> wire = from_wire()) return wire;
      if (ha_ok) return optional<float>(id(ha_outside_in).state);
      // Empty must publish NaN: returning {} keeps the previous value.
      return NAN;

  - platform: template
    id: flow_setpoint
    name: "Flow Setpoint By Curve"
    unit_of_measurement: "°C"
    device_class: temperature
    state_class: measurement
    accuracy_decimals: 1
    update_interval: 30s
    lambda: |-
      float cap = id(ot_max_t_set).state;
      auto capped = [&](float v) {
        if (!std::isnan(cap) && v > cap) v = cap;
        if (v < 20.0f) v = 20.0f;
        if (v > 80.0f) v = 80.0f;
        return v;
      };
      const float fixed = id(flow_fixed).state;
      if (!id(curve_enable).state) return capped(fixed);
      if (!id(outside_temp).has_state() || std::isnan(id(outside_temp).state))
        return capped(fixed);
      float x1 = id(curve_cold_out).state, y1 = id(curve_cold_flow).state;
      float x2 = id(curve_warm_out).state, y2 = id(curve_warm_flow).state;
      if (x2 <= x1) return capped(fixed);
      const float x = id(outside_temp).state;
      float out;
      if (x <= x1) out = y1;
      else if (x >= x2) out = y2;
      else out = y1 + (y2 - y1) * (x - x1) / (x2 - x1);
      return capped(out);

switch:
  - platform: template
    id: heat_auto
    name: "Heating Automatic"
    icon: mdi:home-thermometer
    optimistic: true
    restore_mode: RESTORE_DEFAULT_ON

  - platform: template
    id: curve_enable
    name: "Weather Compensation"
    icon: mdi:chart-bell-curve-cumulative
    optimistic: true
    restore_mode: RESTORE_DEFAULT_ON

  - platform: template
    id: d1_external_contact
    name: "D1 External Contact"
    entity_category: config
    # DISABLED: the default ALWAYS_OFF calls turn_off_action from setup()
    # and would clear the restored global, then reboot.
    restore_mode: DISABLED
    lambda: |-
      return id(d1_contact_mode);
    turn_on_action:
      - lambda: |-
          id(d1_contact_mode) = true;
          // RestoringGlobalsComponent writes NVS only from update()/on_shutdown().
          // Store and commit before reboot so the mode cannot be lost if
          // shutdown order ever changes. safe_reboot() also stores it:
          // the global (setup priority HARDWARE) shuts down before the
          // preferences syncer (BUS) on ESPHome 2026.7.0.
          d1_contact_mode->on_shutdown();
          global_preferences->sync();
          App.safe_reboot();
    turn_off_action:
      - lambda: |-
          id(d1_contact_mode) = false;
          d1_contact_mode->on_shutdown();
          global_preferences->sync();
          App.safe_reboot();

  - platform: opentherm
    # Core control (ID 0).
    ch_enable:
      id: ot_ch_enable
      name: "Boiler CH Enable"
      restore_mode: RESTORE_DEFAULT_ON
      on_turn_on:
        - script.execute: d1_reject_ch_enable
    dhw_enable:
      id: ot_dhw_enable
      name: "Boiler DHW Enable"
      restore_mode: RESTORE_DEFAULT_ON
      on_turn_on:
        - script.execute: d1_reject_dhw_enable
    # Extended control (model-dependent). Disabled by default.
    cooling_enable:
      id: ot_cooling_enable
      name: "Boiler Cooling Enable"
      disabled_by_default: true
    otc_active:
      id: ot_otc_active
      name: "Boiler OTC Active"
      disabled_by_default: true
    ch2_active:
      id: ot_ch2_active
      name: "Boiler CH2 Active"
      disabled_by_default: true
    summer_mode_active:
      id: ot_summer_mode_active
      name: "Boiler Summer Mode Active"
      disabled_by_default: true
    dhw_block:
      id: ot_dhw_block
      name: "Boiler DHW Block"
      disabled_by_default: true

  - platform: gpio
    id: relay_1
    name: "Relay"
    pin: GPIO32

number:
  - platform: template
    id: flow_fixed
    name: "Fixed Flow Setpoint"
    icon: mdi:radiator
    unit_of_measurement: "°C"
    min_value: 20
    max_value: 80
    step: 1
    initial_value: 55
    optimistic: true
    restore_value: true
    entity_category: config
    mode: box

  - platform: template
    id: flow_eco
    name: "Eco Flow Setpoint"
    icon: mdi:radiator-disabled
    unit_of_measurement: "°C"
    min_value: 20
    max_value: 60
    step: 1
    initial_value: 35
    optimistic: true
    restore_value: true
    entity_category: config
    mode: box

  - platform: template
    id: curve_cold_out
    name: "Curve Cold Outside"
    unit_of_measurement: "°C"
    min_value: -30
    max_value: 0
    step: 1
    initial_value: -15
    optimistic: true
    restore_value: true
    mode: box
    entity_category: config

  - platform: template
    id: curve_cold_flow
    name: "Curve Cold Flow"
    unit_of_measurement: "°C"
    min_value: 30
    max_value: 80
    step: 1
    initial_value: 65
    optimistic: true
    restore_value: true
    mode: box
    entity_category: config

  - platform: template
    id: curve_warm_out
    name: "Curve Warm Outside"
    unit_of_measurement: "°C"
    min_value: 0
    max_value: 25
    step: 1
    initial_value: 15
    optimistic: true
    restore_value: true
    mode: box
    entity_category: config

  - platform: template
    id: curve_warm_flow
    name: "Curve Warm Flow"
    unit_of_measurement: "°C"
    min_value: 20
    max_value: 60
    step: 1
    initial_value: 35
    optimistic: true
    restore_value: true
    mode: box
    entity_category: config

  - platform: template
    id: ha_outside_in
    name: "Outside Temperature Input"
    icon: mdi:thermometer-chevron-down
    unit_of_measurement: "°C"
    min_value: -50
    max_value: 60
    step: 0.1
    optimistic: true
    restore_value: false
    entity_category: config
    mode: box
    # set_action runs only on a write from Home Assistant. on_value also fires
    # on the boot-time publish of min_value (-50), which looked like a fresh
    # outside temperature for 30 minutes after every restart.
    set_action:
      then:
        - lambda: 'id(ha_outside_at) = millis();'

  - platform: template
    id: tz_offset
    name: "UTC Offset"
    icon: mdi:earth
    unit_of_measurement: "h"
    min_value: -12
    max_value: 14
    step: 0.25
    initial_value: 1
    optimistic: true
    restore_value: true
    entity_category: config
    mode: box
    on_value:
      - script.execute: apply_tz

  - platform: opentherm
    # Core (minimum) set: IDs 1, 56.
    t_set:
      id: ot_t_set
      name: "Boiler CH Setpoint"
      min_value: 20
      max_value: 80
      step: 1
    t_dhw_set:
      id: ot_t_dhw_set
      name: "Boiler DHW Setpoint"
      min_value: 35
      max_value: 65
      step: 1

    # Extended controls (model-dependent). Disabled by default.
    max_t_set:
      id: ot_max_t_set
      name: "Boiler Max CH Setpoint"
      min_value: 30
      max_value: 85
      step: 1
      initial_value: 80
      restore_value: true
      disabled_by_default: true
    max_rel_mod_level:
      id: ot_max_rel_mod_level
      name: "Boiler Max Relative Modulation Level"
      min_value: 0
      max_value: 100
      step: 1
      disabled_by_default: true
    otc_hc_ratio:
      id: ot_otc_hc_ratio
      name: "Boiler OTC Heat Curve Ratio"
      min_value: 0
      max_value: 127
      step: 1
      disabled_by_default: true

datetime:
  - platform: template
    id: sch_wd_on
    name: "Weekday Comfort Start"
    type: time
    optimistic: true
    restore_value: true
    initial_value:
      hour: 17
      minute: 0
      second: 0
    entity_category: config
  - platform: template
    id: sch_wd_off
    name: "Weekday Comfort End"
    type: time
    optimistic: true
    restore_value: true
    initial_value:
      hour: 23
      minute: 0
      second: 0
    entity_category: config
  - platform: template
    id: sch_we_on
    name: "Weekend Comfort Start"
    type: time
    optimistic: true
    restore_value: true
    initial_value:
      hour: 9
      minute: 0
      second: 0
    entity_category: config
  - platform: template
    id: sch_we_off
    name: "Weekend Comfort End"
    type: time
    optimistic: true
    restore_value: true
    initial_value:
      hour: 23
      minute: 0
      second: 0
    entity_category: config

select:
  - platform: template
    id: tz_dst
    name: "Summer Time"
    icon: mdi:sun-clock
    optimistic: true
    restore_value: true
    entity_category: config
    options:
      - "Off"
      - "Europe"
      - "North America"
      - "Australia"
      - "New Zealand"
    initial_option: "Europe"
    on_value:
      - script.execute: apply_tz
  - platform: template
    id: src_outside
    name: "Outside Temperature Source"
    icon: mdi:thermometer-lines
    optimistic: true
    restore_value: true
    entity_category: config
    options:
      - "Boiler, then 1-Wire, then Home Assistant"
      - "Boiler"
      - "1-Wire Bus 1"
      - "1-Wire Bus 2"
      - "Home Assistant"
    initial_option: "Boiler, then 1-Wire, then Home Assistant"

text_sensor:
  - platform: template
    id: esp_uptime_human
    name: "ESP Uptime Human"
    entity_category: diagnostic
    update_interval: 60s
    lambda: |-
      if (isnan(id(esp_uptime).state)) {
        return {};
      }
      int total_seconds = (int) id(esp_uptime).state;
      int days = total_seconds / 86400;
      int hours = (total_seconds % 86400) / 3600;
      if (days > 0) {
        return {to_string(days) + "d " + to_string(hours) + "h"};
      }
      int minutes = (total_seconds % 3600) / 60;
      if (hours > 0) {
        return {to_string(hours) + "h " + to_string(minutes) + "m"};
      }
      return {to_string(minutes) + "m"};

  - platform: version
    id: esphome_version
    name: "ESPHome Version"
    entity_category: diagnostic

  - platform: wifi_info
    ip_address:
      id: esp_ip_address
      name: "ESP IP Address"
      entity_category: diagnostic

script:
  - id: apply_tz
    mode: restart
    then:
      - lambda: |-
          // POSIX offsets are positive to the west, so the sign inverts.
          // Rules match the thermostat: Europe, North America, Australia,
          // New Zealand, or Off for standard time all year.
          const int off = (int) lroundf(id(tz_offset).state * 3600.0f);
          const auto rule = id(tz_dst).current_option();

          time::ParsedTimezone tz{};
          tz.std_offset_seconds = -off;
          tz.dst_offset_seconds = -off - 3600;
          tz.dst_start.type = time::DSTRuleType::MONTH_WEEK_DAY;
          tz.dst_end.type = time::DSTRuleType::MONTH_WEEK_DAY;
          tz.dst_start.day_of_week = 0;
          tz.dst_end.day_of_week = 0;

          if (rule == "Europe") {
            tz.dst_start.month = 3;  tz.dst_start.week = 5;
            tz.dst_start.time_seconds = off + 3600;
            tz.dst_end.month = 10;   tz.dst_end.week = 5;
            tz.dst_end.time_seconds = off + 7200;
          } else if (rule == "North America") {
            tz.dst_start.month = 3;  tz.dst_start.week = 2;
            tz.dst_start.time_seconds = 7200;
            tz.dst_end.month = 11;   tz.dst_end.week = 1;
            tz.dst_end.time_seconds = 7200;
          } else if (rule == "Australia") {
            tz.dst_start.month = 10; tz.dst_start.week = 1;
            tz.dst_start.time_seconds = 7200;
            tz.dst_end.month = 4;    tz.dst_end.week = 1;
            tz.dst_end.time_seconds = 10800;
          } else if (rule == "New Zealand") {
            tz.dst_start.month = 9;  tz.dst_start.week = 5;
            tz.dst_start.time_seconds = 7200;
            tz.dst_end.month = 4;    tz.dst_end.week = 1;
            tz.dst_end.time_seconds = 10800;
          } else {
            tz.dst_start.type = time::DSTRuleType::NONE;
            tz.dst_end.type = time::DSTRuleType::NONE;
            tz.dst_offset_seconds = -off;
          }
          time::set_global_tz(tz);

  - id: apply_heat_control
    mode: restart
    then:
      - component.update: outside_temp
      - component.update: flow_setpoint
      - lambda: |-
          // A closed external contact wins over the schedule. DHW is handled there.
          if (id(d1_inhibit_latched)) return;
          if (id(d1_contact_mode) && id(d1_contact).state) return;
          // Off: leave CH enable and the setpoint exactly as they are.
          if (!id(heat_auto).state) return;

          float flow;
          if (!id(in_comfort).state) {
            flow = id(flow_eco).state;
          } else if (id(flow_setpoint).has_state() && !std::isnan(id(flow_setpoint).state)) {
            flow = id(flow_setpoint).state;
          } else {
            return;
          }
          if (std::isnan(flow)) return;
          flow = roundf(flow);
          if (flow < 20.0f) flow = 20.0f;
          if (flow > 80.0f) flow = 80.0f;

          if (!id(ot_t_set).has_state() || std::isnan(id(ot_t_set).state) ||
              fabsf(id(ot_t_set).state - flow) >= 0.5f) {
            auto call = id(ot_t_set).make_call();
            call.set_value(flow);
            call.perform();
          }
          if (!id(ot_ch_enable).state) id(ot_ch_enable).turn_on();

  - id: d1_force_heat_off
    mode: single
    then:
      - lambda: |-
          id(d1_inhibit_latched) = true;
          if (id(ot_ch_enable).state) {
            id(ot_ch_enable).turn_off();
          }
          if (id(ot_dhw_enable).state) {
            id(ot_dhw_enable).turn_off();
          }
  - id: d1_reject_ch_enable
    mode: single
    then:
      - lambda: |-
          if (!id(d1_contact_mode) || !id(d1_contact).state) {
            return;
          }
          ESP_LOGW("d1", "CH Enable turned on while external contact is closed — forcing off");
          id(ot_ch_enable).turn_off();
  - id: d1_reject_dhw_enable
    mode: single
    then:
      - lambda: |-
          if (!id(d1_contact_mode) || !id(d1_contact).state) {
            return;
          }
          ESP_LOGW("d1", "DHW Enable turned on while external contact is closed — forcing off");
          id(ot_dhw_enable).turn_off();

status_led:
  pin:
    number: GPIO33
    inverted: true
```

</details>

<a id="support--community"></a>
## 11. Support & Community

| Channel | Link |
|---|---|
| 🛠️ Official Support | [home-master.eu/support](https://www.home-master.eu/support) |
| 📺 YouTube | [youtube.com/@HomeMaster](https://youtube.com/@HomeMaster) |
| 🛡️ Reddit | [reddit.com/r/HomeMaster](https://reddit.com/r/HomeMaster) |
| 📷 Instagram | [instagram.com/home_master.eu](https://instagram.com/home_master.eu) |
| 🔬 Hackster | [hackster.io/homemaster](https://hackster.io/homemaster) |
| 🐙 GitHub | [isystemsautomation](https://github.com/isystemsautomation/homemaster-dev) |

<a id="compliance--certifications"></a>
## 12. Compliance & Certifications

The OpenTherm Gateway module is CE marked. **ISYSTEMS AUTOMATION S.R.L.** (HomeMaster® brand)
maintains the technical documentation, a signed EU Declaration of Conformity (DoC),
and a signed UK PSTI statement of compliance for Great Britain.

### 12.1 Applicable EU directives

- **EMC Directive 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Class B emissions),
  EN 55035:2017 + A11:2020 (immunity); tested by Idvorsky Laboratories Ltd., Belgrade, Serbia
  (Job #1648, 20 April 2026)
- **Low Voltage Directive 2014/35/EU** — EN 62368-1:2020 + A11:2020; in-house dielectric and isolation
  test by ISYSTEMS AUTOMATION S.R.L. internal compliance laboratory
- **RoHS Directive 2011/65/EU** — EN IEC 63000 technical documentation

### 12.2 Compliance documents

| Document | File |
|---|---|
| EU Declaration of Conformity (DoC) | [DoC_OTGW-R1.pdf](https://config.home-master.eu/OpenthermGateway/Manuals/DoC_OTGW-R1.pdf) |
| UK PSTI Statement of Compliance | [PSTI_OpenthermGateway.pdf](https://config.home-master.eu/OpenthermGateway/Manuals/PSTI_OpenthermGateway.pdf) |
| Datasheet | [OpenTherm_Datasheet.pdf](https://config.home-master.eu/OpenthermGateway/Manuals/OpenTherm_Datasheet.pdf) |

### 12.3 Trademarks

**HomeMaster®** is a registered European Union trademark of ISYSTEMS AUTOMATION S.R.L.,
EUTM No. 019082911, registered with EUIPO on 15 January 2025.

**OpenTherm®**, OpenTherm/Plus® and OpenTherm/Lite® are registered trademarks of
The OpenTherm Association. ISYSTEMS AUTOMATION S.R.L. is not affiliated with, endorsed
by, sponsored by, or certified by The OpenTherm Association. All references to
OpenTherm® in this document are used for descriptive purposes only, to indicate
interoperability of this product with third-party equipment that implements the
OpenTherm® protocol.

All other product and company names (e.g. Viessmann, Intergas, Atag, Bosch, Buderus,
Remeha, Worcester, Vaillant, Home Assistant, ESPHome) are trademarks or registered
trademarks of their respective owners and are used here for identification and
compatibility reference only.

<a id="license"></a>
## 13. License

HomeMaster is published under more than one licence, because the parts have
different origins. The table says which licence covers what, and where the terms
are.

| What | Licence | Terms |
|---|---|---|
| Hardware design — schematics, PCB layout, BOM | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [about the licence](https://opensource.org/license/cern-ohl-w) |
| Our ESPHome configuration — `opentherm.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |
| The compiled firmware images — `homemaster-opentherm-firmware.ota.bin` | GPL-3.0 | [`Firmware/LICENSE.esphome-gpl-3.0`](Firmware/LICENSE.esphome-gpl-3.0) · [full text](https://www.gnu.org/licenses/gpl-3.0.en.html) |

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
**Registered office:** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania
**Office / Contact address:** Diligentei 18, Ploiesti, Romania
**CUI / VAT:** RO 21537032
**EUID:** ROONRC.J2007000919293
**Telephone:** +40 747 757 798
**Website:** [https://www.home-master.eu](https://www.home-master.eu)
