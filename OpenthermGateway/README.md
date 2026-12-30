<a href="https://devices.esphome.io/devices/homemaster-openthermgateway/"><img src="https://media.esphome.io/made-for-esphome/made-for-esphome-black-on-white.svg" alt="Made for ESPHome" height="28"></a>

# OpenTherm Gateway — ESP32 OpenTherm boiler gateway

The OpenTherm Gateway is a HomeMaster OpenTherm master for an OpenTherm-compatible boiler. ESPHome is pre-installed. The gateway runs the heating schedule and the weather-compensation curve. Home Assistant shows the boiler state and keeps the history.

![Device](https://www.home-master.eu/files/OpenthermGateway/Images/opentherm.png)

**Part No.:** OTGW-R1 · **Hardware Version:** V1.0 · **Manufacturer:** ISYSTEMS AUTOMATION S.R.L.

**Document:** UM-OpenthermGateway Rev. G · 2026-12-22

Read the sections in this order: [what it is](#1-what-it-is) · [before you wire](#2-before-you-wire) · [mount and bring online](#3-mount-it-and-bring-it-online) · [wiring](#4-wiring) · [connect it to the boiler](#5-connect-it-to-the-boiler). The sections after those explain how to change what the gateway does. The [appendix](#appendix) is reference material.

## 1. What it is

The gateway is an OpenTherm master. It starts every OpenTherm exchange. The boiler must be an OpenTherm slave, which is the usual setting on an OpenTherm boiler. From firmware 1.3.0 the Monday-to-Friday and Saturday-and-Sunday schedule, and the weather-compensation curve, run on the device. The schedule keeps running when Home Assistant is offline. If no boiler is connected, the OpenTherm entities are unavailable. The relay and the two 1-Wire buses keep working.

The gateway also has a dry-contact relay and two 1-Wire buses. Terminal D1 can be a temperature bus, or an external contact that turns central heating and domestic hot water off while it is closed. The native Home Assistant API needs no MQTT broker and no register mapping. Improv can put the gateway on Wi-Fi over BLE or over USB. The supply is 24 V DC nominal, or 85–265 V AC at 47–63 Hz. Connect one input at a time. The compiled firmware images are GPL-3.0. The ESPHome YAML is MIT.

- OpenTherm master, not a Modbus slave. Boiler telemetry includes modulation, flame, temperatures and faults.
- Heating schedule and weather compensation run on the device. A manual mode leaves the boiler setpoint alone.
- One relay, C and NC only. Two 1-Wire buses. D1 can be an external dry contact.
- ESPHome is pre-installed. The gateway runs without a cloud connection.
- Hardware is CERN-OHL-W v2. See [A9. Open source and licensing](#a9-open-source-and-licensing).

### 1.1 Specifications

<!-- hm:specs:start -->
| Specification | Details |
|---|---|
| Microcontroller | ESP32-WROOM-32U-N16 (dual-core) |
| Power Input | 24 V DC nominal or 85–265 V AC, 47–63 Hz (L / N) |
| Power consumption | 50 mA typical, 100 mA maximum @ 24 V DC (≈ 1.2 W typical, ≈ 2.4 W maximum) |
| Document revision | DS-OpenthermGateway Rev. D · 2026-12-22 · Hardware V1.0 |
| Relay output | 1 × relay, C and NC only (SPST-NC); 3 A @ 250 VAC (module limit); 750 VA @ 250 VAC |
| Temperature Inputs | 2 × 1-Wire (DS18B20 compatible) |
| User Interface | 1 button, 4 LEDs (PWR, 1 user, 1 status, relay state) |
| OpenTherm Interface | 1 × OpenTherm bus (O+ / O−) with optocoupler isolation, polarity-independent |
| Wi-Fi | Wi-Fi (ESP32), external antenna on SMA; antenna supplied |
| USB | USB-C (PRTR5V0U2X ESD protection; CC pins to sink resistors; CP2102N USB-to-UART; UMH3N auto-reset and boot) |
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

## 2. Before you wire

> ⚠️ **Safety — read before installation:**
> - **L / N terminals carry hazardous mains voltage.** Installation by qualified personnel only.
> - **Use only ONE power input at a time** (24 V DC or AC L/N). Never connect both power inputs at once.
> - **Disconnect all power before wiring changes.**
> - The relay output is **not internally fused**. Always add an external fuse or circuit breaker on the load circuit.
> - Install the gateway inside a closed control cabinet only. Protect every terminal from accidental contact.
> - Supply the **24 V DC input** from a SELV (Safety Extra-Low Voltage) source only.
> - The 24 V DC input is protected against reverse polarity by a Schottky diode (STPS340U).
> - Follow the local electrical code and the boiler maker's OpenTherm wiring requirements.
> - Units with serial numbers OTGW-R1-2618-xxxx only: the relay contacts (C/NC) and the L/N supply terminals are separated by basic insulation. Connect C/NC only to the same mains supply that feeds L/N, or to SELV/LPS circuits.

The board has no fuse on L/N. The relay insulation by serial number is in [4.2 Relay output](#42-relay-output).

## 3. Mount it and bring it online

### 3.1 What you need

**In the box:** the gateway and the external Wi-Fi antenna (SMA). Nothing else.

You supply:

- A 35 mm DIN rail inside a closed, ventilated control cabinet.
- One supply: 24 V DC nominal on +V and 0V, or 85–265 V AC at 47–63 Hz on L and N.
- A two-wire cable from O+ and O− to the boiler OpenTherm terminals.
- A computer with Chrome or Edge, for Wi-Fi provisioning.
- A USB-C cable, if you provision over serial.
- Home Assistant on the same subnet, with ESPHome installed.

The device and Home Assistant must be on the **same subnet**. Auto-discovery needs **mDNS**. On a VLAN, add an mDNS repeater, or give the device a static IP in its ESPHome YAML. The ESPHome API uses **TCP port 6053**. Do not block that port between the device and Home Assistant. Managed updates need outbound **HTTPS (port 443)** from the device to GitHub Pages.

### 3.2 DIN rail mounting

- Mount the gateway on a 35 mm DIN rail. It occupies 2 DIN modules (≈ 35.5 mm).
- Install it only inside a ventilated control cabinet.
- The cabinet must have a protective front plate over every terminal, and a door that closes.
- Do not install it outdoors or anywhere it is exposed.

### 3.3 Opening the enclosure

Disconnect all power, including L/N, before opening the enclosure. Latches on both sides of the unit hold the top cover. Release them and lift the cover off. This gives access to the boards inside.

### 3.4 Power

Connect one supply only. The figures are in [1.1 Specifications](#11-specifications). The terminals are in [4.1 Terminal map](#41-terminal-map).

| Input | Terminals | Range |
|---|---|---|
| 24 V DC | +V / 0V | 24 V DC nominal |
| AC mains | L / N | 85–265 V AC, 47–63 Hz |

![Power wiring](https://www.home-master.eu/files/OpenthermGateway/Images/wiring_power.svg)

*Connect +V to positive (24 V DC), 0V to negative. Connect L to line, N to neutral. Include an external fuse on the L conductor. Use only one power input at a time.*

The external fuse on L is an installation fuse. It is not a fuse on the board.

USB-C is for programming and for serial provisioning. USB on its own is enough to power the logic, so you can program the gateway without 24 V and without mains. Supply the 24 V DC input from a SELV source only. See [2. Before you wire](#2-before-you-wire).

<a id="6-commissioning-and-home-assistant"></a>
### 3.5 Wi-Fi provisioning and adoption

From firmware **1.1.0** the factory image has an encrypted native API and a timed provisioning window (EN 18031-1 / RED Art. 3(3)(d)). The published version is **1.3.0**. First you put the gateway on Wi-Fi. Then you adopt it. Adoption gives that unit its own API encryption key. The published factory binary carries no key. The binary is the same for every unit, and anyone can download it.

Firmware **1.3.0** requires **ESPHome ≥ 2026.7.0** (`esphome.min_version`).

#### 1. Wi-Fi provisioning

The device supports **Improv Wi-Fi** at [improv-wifi.com](https://improv-wifi.com) in Chrome or Edge, over BLE or USB Serial.

1. Power on the device.
2. Open https://improv-wifi.com.
3. Connect over USB or Bluetooth.
4. Enter the Wi-Fi credentials.
5. Wait for the connection.

> **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial. This is a bug in the site's Improv SDK, not in the device. If it fails, use https://web.esphome.io in Chrome or Edge. Connect the device with a USB-C cable, choose **Connect**, select "CP2102N USB to UART Bridge Controller", then **Configure Wi-Fi**. Do not click Install.

BLE Improv provisioning is open (`authorizer: none`) until the device connects to Wi-Fi the first time. Provision it in a private place. Do not leave an unprovisioned device powered on within BLE range of untrusted devices.

If the Wi-Fi credentials change later, power-cycle the device to reopen the 15-minute window. Then provision again with Improv over BLE or USB.

After Wi-Fi connects, the device appears in ESPHome Device Builder and in Home Assistant discovery. Adopt it as in the next two steps. Until then U.2 slow-blinks. That is expected from firmware 1.1.0.

#### 2. Provisioning window (15 minutes)

After power-on the device accepts initial configuration for **15 minutes**. When the window closes:

- new native API clients are refused
- BLE Improv stops accepting credentials

**Power-cycle the device** to reopen the window for another 15 minutes. Serial provisioning over USB keeps working, because it needs physical access.

#### 3. Take control / adoption

![ESPHome Device Builder discovery with Take control](https://www.home-master.eu/files/OpenthermGateway/Images/take-control-discovery.png)

The device appears in ESPHome Device Builder as `homemaster-opentherm-<mac>`, running `homemaster.opentherm_gateway`. The published firmware is 1.3.0. The adoption steps below apply from 1.1.0. Press **Take control** to import the full configuration. That step generates the **API encryption key** and the **OTA password** for this device.

#### 4. Encryption key — save it

![ESPHome Encryption Key dialog](https://www.home-master.eu/files/OpenthermGateway/Images/encryption-key-dialog.png)

![Device info showing firmware 1.1.0 and Show encryption key](https://www.home-master.eu/files/OpenthermGateway/Images/device-info-firmware-1.1.0.png)

Each device gets its own key at commissioning. Save it. You need it when you move the device to another Home Assistant instance, or when you add it again after removal. You can read it later under **Device info → Show encryption key**. The screenshot shows firmware 1.1.0. The published firmware is 1.3.0.

Until Home Assistant connects with that key, U.2 keeps slow-blinking. Once Home Assistant is connected, U.2 goes out under normal conditions.

### 3.6 Verify

After Wi-Fi provisioning the device appears in the ESPHome Device Builder and in Home Assistant, under Settings → Devices & Services → ESPHome.

Check all of the following:

- **PWR** is on.
- **U.2** is off after Home Assistant has connected with the encryption key. A slow blink means no API client yet.
- The device is listed in Home Assistant.
- A boiler that answers OpenTherm shows boiler entities. See [5. Connect it to the boiler](#5-connect-it-to-the-boiler).
- The relay LED, marked **O.1**, follows the relay when you toggle **Relay** in Home Assistant.
- A 1-Wire sensor on D2 shows a temperature. D1 does the same while **D1 External Contact** is off.

Click **Take control** in ESPHome Device Builder before you rely on the imported configuration. That step creates the per-device API encryption key.

#### Note on taking control

After taking control, vendor-managed OTA updates stop unless you keep the `http_request`, `ota: platform: http_request` and `update` blocks from the original configuration.

If you remove these blocks, update by ESPHome OTA or by USB.

`import_full_config: true` in the `dashboard_import:` block overwrites local YAML edits on every dashboard import. After the first successful import, set it to `false`, or remove the `dashboard_import:` block, if you want to keep your changes.

If a check fails, go to [7.1 Common issues](#71-common-issues).

## 4. Wiring

Wire one terminal group at a time. Terminal numbers are the positions on the case. The OpenTherm terminals are wired in [5. Connect it to the boiler](#5-connect-it-to-the-boiler).

### 4.1 Terminal map

![OpenTherm Gateway terminal map](https://www.home-master.eu/files/OpenthermGateway/Images/terminal_map.svg)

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
| 3 | L | POWER_AC | AC line 85–265 V (MAINS) |
| 4 | N | POWER_AC | AC neutral (MAINS) |
| 5 | C | RELAY | Relay common |
| 6 | NC | RELAY | Relay normally closed |

**Ports & service interfaces**

| Id | Type | Note |
|----|------|------|
| USB-C | USB-C | Programming and serial; powers the logic on its own |

**Housing notes**

- No RS-485 bus. The gateway talks OpenTherm to the boiler and reaches the controller over the network.
- Relay exposes C and NC only. There is no NO terminal and the contact is CLOSED when the relay is de-energised, so the load is powered by default.
- Two 1-Wire buses (D1, D2) share one Gnd and one +5V.
- The +5V terminal supplies 50 mA maximum.
- Dual supply, 24 V DC or 85–265 V AC. Use one at a time.

<!-- hm:terminal-map:end -->

The positions match the front label. Top row: Gnd, D1, D2, +5V, O+, O−. Bottom row: 0V, +V, L, N, C, NC.

- Terminal type: fixed PCB screw terminals, 5.08 mm pitch.
- Wire cross-section: 0.5–2.5 mm² (AWG 20–14), solid or stranded copper.
- Use ferrules for stranded wire. Tightening torque: 0.5 Nm.
- Protect every wiring terminal against accidental contact. Use an insulating front plate, a wiring duct or a terminal cover. **Exposed live terminals are not permitted.**

The +5V terminal supplies 1-Wire sensors only, at 50 mA maximum. Do not connect another load to it.

**D1** is 1-Wire bus 1 in the factory configuration. **D1 External Contact** turns it into a dry contact to Gnd. **D2** stays a temperature input.

### 4.2 Relay output

<!-- hm:relay-nc:begin -->
> ⚠️ **NC relay (reserve):** The onboard relay exposes **C and NC only** (no NO
> terminal). When the device is unpowered or the relay is switched OFF, the NC
> contact is **closed** and the load is **powered**. This channel is a
> **reserve** for the installer — use it where equipment must switch **on** if
> the panel loses power. Do not treat it as a normal failsafe-off output; use a
> module with NO/SPDT contacts (e.g. DIO-430-R1) for pumps, valves and heaters
> that must stay off when unpowered.
<!-- hm:relay-nc:end -->

The relay output (C, NC) is separated from the mains primary (L/N) by reinforced insulation on units with serial numbers **OTGW-R1-2627-xxxx and later**.

> ⚠ **Serial numbers OTGW-R1-2618-xxxx (first production batch, 10 units) — use restriction:**
> On these units the insulation between L/N and the relay output is basic. Connect the relay output (C, NC) only to:
> - the **same mains supply** circuit as the L/N input of this device, or
> - a **SELV** (Safety Extra-Low Voltage) circuit, or
> - a **Limited Power Source (LPS)** circuit per EN 62368-1.
>
> A different mains phase, an isolated mains source or a higher voltage class is **not permitted** on these units.

The relay is an SPDT part. Only **C and NC** are brought out, so the contact is **SPST-NC**. The module limit is **3 A @ 250 VAC**, and **750 VA @ 250 VAC**. The 750 VA figure is 3 A × 250 VAC.

The relay drive is not isolated from the module ground. Do not treat the coil circuit as a barrier. Contact-to-mains insulation is the serial-number rule above.

> ⚠️ The relay output is **not internally fused**. Always add an external fuse or circuit breaker. Use an external contactor for a load above 3 A, and for an inductive load or a load with high inrush.

| Relay output |
|:---:|
| ![Relay wiring](https://www.home-master.eu/files/OpenthermGateway/Images/wiring_relay.svg)<br>*NC contact is closed when the relay is de-energised. The load is powered by default. Add an external fuse on the load circuit.* |
| C and NC contacts only |

### 4.3 1-Wire sensors

**One sensor per bus by default.** The shipped configuration does not pin sensor addresses. With more than one sensor on the same bus, ESPHome reads the first sensor it finds. The choice can change across reboots. For more than one sensor on a bus, set an explicit `address:` in YAML. The address is in the ESPHome log at boot.

Two 1-Wire buses accept DS18B20-compatible sensors. Bus 1 is D1, GPIO4. Bus 2 is D2, GPIO5.

| 1-Wire sensors |
|:---:|
| ![1-Wire wiring](https://www.home-master.eu/files/OpenthermGateway/Images/wiring_1wire.svg)<br>*Use daisy-chain topology only. Connect +5V, DATA (D1 or D2), and Gnd. Keep stubs ≤ 0.5 m.* |
| Daisy-chain only · stubs ≤ 0.5 m |

- Maximum total bus length: **100 m** (DS18B20 with external power).
- Maximum recommended sensors per bus: **10**, with the correct topology.
- For several sensors on one bus, assign an explicit `address` in ESPHome YAML. See [ESPHome Dallas Temperature docs](https://esphome.io/components/sensor/dallas_temp.html).
- **D1 as a contact.** With **D1 External Contact** on, D1 is no longer a temperature bus. Wire a dry contact between D1 and Gnd. The board already pulls D1 up with 2.2 kΩ to +5 V. D2 has the same pull-up. Do not add another pull-up. D2 stays a temperature input. GPIO5 (D2) is a strapping pin and must not be used as a contact. Behaviour: [External contact on D1](#67-external-contact-on-d1).

### 4.4 Cable routing and shields

#### General routing rules

- Route 1-Wire and OpenTherm cables away from mains, the relay output, contactors and power wiring.
- If a signal cable must cross a power cable, cross at 90°.
- Keep cable runs as short as practical. Do not run a signal cable parallel to a high-current conductor.

#### OpenTherm cable

- Use twisted-pair cable.
- An overall shield is recommended in a cabinet, and where interference is high.
- Conductor size follows the terminal range: 0.5–2.5 mm², stranded copper.

#### 1-Wire cable

- Use shielded 3-core cable (+5V / DATA / GND).
- For a long run, or where interference is high, use shielded pairs with an overall shield.
- Wire the sensors as a **daisy chain**. Star wiring is not supported.
- Keep every sensor stub at 0.5 m or shorter.
- Maximum total bus length: **100 m**.
- Maximum recommended sensors per bus: **10**.

#### Shield grounding

- Bond each cable shield to the cabinet PE/EMC ground at the gateway end only.
- Do not connect a shield to a signal terminal (1-Wire or OpenTherm).
- If both ends are in cabinets with equipotential bonding, you may bond the shield at both ends. Use a 360° clamp.

## 5. Connect it to the boiler

Connect **O+** and **O−** to the boiler OpenTherm terminals. The two wires have no polarity. A diode bridge on the gateway accepts either way round. Two optocouplers isolate the OpenTherm side from the module ground. The OpenTherm side has no connection to module GND.

Keep the OpenTherm cable away from mains and from the relay conductors.

| OpenTherm bus |
|:---:|
| ![OT wiring](https://www.home-master.eu/files/OpenthermGateway/Images/wiring_opentherm.svg)<br>*Connect O+ and O− to the boiler OpenTherm terminals.* |
| Connect O+ and O− to the boiler |

This gateway is an **OpenTherm master**. It works with a boiler that supports OpenTherm in slave mode. That is the standard setting on an OpenTherm boiler.

HomeMaster does not keep a list of tested boiler models. The notes below say what to expect.

- **Best support:** Viessmann, Intergas, Atag. Broad model coverage and a complete OpenTherm command set.
- **Works well:** Bosch, Buderus, Remeha, and most modern modulating gas boilers from major EU brands.
- **Limited:** Worcester. Very few models in that range expose OpenTherm.
- **Not OpenTherm:** Vaillant boilers that use the VR66 controller use eBus, not OpenTherm. Older Vaillant systems with VR65 do support OpenTherm.

To check the link, look at the boiler entities in Home Assistant. With a working OpenTherm link they show values. With no boiler, the OpenTherm entities are unavailable. The relay and the 1-Wire sensors are unaffected. In the ESPHome log, `[opentherm] Received response` means the boiler answered. `[opentherm] Timeout` means no answer. Check the wiring and that OpenTherm is enabled in the boiler menu.

## 6. Change what it does

Edit your own copy of the configuration, after **Take control**. Until then the gateway runs the factory YAML. The heating schedule and the weather curve are part of that factory configuration from firmware 1.3.0.

### 6.1 How it leaves the factory

The factory YAML configures the OpenTherm master, the relay, the button, the status LED, two 1-Wire buses, the heating schedule and the weather curve. **D1 External Contact** is off, so D1 is 1-Wire bus 1. **Heating Automatic** and **Weather Compensation** are on. The comfort window and the curve defaults are in the sections below.

### 6.2 Where the configuration lives

The configuration that ships on the device is published beside the firmware: [opentherm.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/site/OpenthermGateway/Firmware/opentherm.yaml). Do not edit that file. Take a copy into your ESPHome dashboard and edit the copy. The full text is in [A5. Default firmware configuration](#a5-default-firmware-configuration).

### 6.3 Clock, schedule, weather compensation and the contact on D1


From firmware **1.3.0** the gateway writes the central-heating flow temperature setpoint itself. The loop starts 20 seconds after boot and then runs every 30 seconds. Domestic hot water is not part of the schedule. A closed external contact is the only thing that turns DHW off.

<a id="clock"></a>
### 6.4 Clock

Home Assistant supplies the **UTC clock** while an API client is connected. The device asks every 15 minutes and sets its clock from the instant Home Assistant returns. **SNTP** is the clock when Home Assistant is absent; that needs outbound NTP (UDP port 123).

Home Assistant does **not** set the time zone. ESPHome applies a zone from Home Assistant only when the Home Assistant time platform has no timezone of its own. This firmware sets `Europe/Berlin` so a factory image never inherits the zone of the machine that built it. At boot, and whenever either setting changes, **UTC Offset** and **Summer Time** replace that default.

| Setting | Default | Meaning |
|---|---|---|
| UTC Offset | +1 h | Standard-time offset from UTC, in quarter hours, from −12 to +14 |
| Summer Time | Europe | Daylight-saving rule: Off, Europe, North America, Australia, New Zealand |

`Off` is standard time all year. Europe moves one hour forward on the last Sunday in March and back on the last Sunday in October. The factory pair (UTC+1, Europe) is central European time.

If neither clock is valid yet, the gateway stays inside the comfort window. An unknown time does not turn the heating off.

![UTC Offset and Summer Time in Home Assistant](https://www.home-master.eu/files/OpenthermGateway/Images/ha-time-zone.png)

*Example: UTC Offset 2.0 h and Summer Time set to Europe. Home Assistant does not replace these.*

### 6.5 Schedule

Monday to Friday use the Monday-to-Friday window. Saturday and Sunday use the Saturday-and-Sunday window. A window that starts later than it ends runs through midnight. **Comfort Window** is on inside the window.

| Setting | Default |
|---|---|
| Weekday Comfort Start | 17:00 |
| Weekday Comfort End | 23:00 |
| Weekend Comfort Start | 09:00 |
| Weekend Comfort End | 23:00 |

Inside the window, with **Weather Compensation** on and an outside temperature available, the flow temperature follows the curve. With compensation off, or with no outside reading, the flow temperature is **Fixed Flow Setpoint** (default 55 °C).

Outside the window the flow temperature is **Eco Flow Setpoint** (default 35 °C) and central heating stays enabled. The schedule changes the setpoint. It does not switch the boiler off.

![Outside the comfort window: CH on, setpoint 35 °C](https://www.home-master.eu/files/OpenthermGateway/Images/ha-gateway-overview.png)

*Example: outside the comfort window the flow temperature setpoint is the eco value, 35 °C, and central heating stays on.*

![Comfort window on, fixed flow temperature setpoint 55 °C](https://www.home-master.eu/files/OpenthermGateway/Images/ha-comfort-window.png)

*Example: inside the comfort window, with no outside temperature, the flow temperature setpoint is the fixed value, 55 °C.*

**Heating Automatic** off: the gateway stops writing **Boiler CH Setpoint** and stops turning **Boiler CH Enable** on. Set both by hand. A closed external contact still forces them off.

![Heating Automatic off, setpoint held at 40 °C, CH off](https://www.home-master.eu/files/OpenthermGateway/Images/ha-manual-setpoint.png)

*Example: Heating Automatic off: the setpoint stays at 40 °C and central heating stays off.*

### 6.6 Weather compensation

**Weather Compensation** is on by default. The curve is a straight line between two points, then clamped to 20–80 °C and to **Boiler Max CH Setpoint** when that value is known (default 80 °C).

| Point | Outside | Flow temperature |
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

![Outside temperature 0 °C from Home Assistant, curve flow temperature 50 °C](https://www.home-master.eu/files/OpenthermGateway/Images/ha-outside-ha.png)

*Example: outside temperature 0 °C written from Home Assistant. The curve sets the flow temperature to 50 °C.*

![Outside temperature from 1-Wire bus 2, curve flow temperature 35 °C](https://www.home-master.eu/files/OpenthermGateway/Images/ha-outside-1wire.png)

*Example: outside temperature from 1-Wire bus 2. At the warm end of the curve the flow temperature is 35 °C.*

<a id="external-contact-on-d1"></a>
### 6.7 External contact on D1

**D1 External Contact** is off by default, so D1 is 1-Wire bus 1. Turning it on stores the mode and reboots the device. D1 is then a dry contact to ground.

Wire the contact between D1 and Gnd (see [1-Wire bus notes](#43-1-wire-sensors)). Closed is ground. The board already has a 2.2 kΩ pull-up to +5 V on D1. D2 has the same pull-up. D2 is unchanged as a temperature input.

**External Contact** reports the filtered state. It is unknown while D1 is a 1-Wire input. The filter is 5 seconds in each direction; a bounce restarts the timer.

![D1 external contact enabled and open, CH and DHW on](https://www.home-master.eu/files/OpenthermGateway/Images/ha-contact-open.png)

*D1 External Contact on and the contact open. Central heating and domestic hot water stay on.*

Closed: **Boiler CH Enable** and **Boiler DHW Enable** are turned off. If the contact is already closed at boot, that happens immediately, before the 5 second filter. Turning either enable back on while the contact is closed turns it off again. This runs on the device, with or without Wi-Fi and Home Assistant.

![External contact closed, CH and DHW off](https://www.home-master.eu/files/OpenthermGateway/Images/ha-contact-closed.png)

*External contact closed. Central heating and domestic hot water are off.*

Open again: domestic hot water is turned back on if it was off. Central heating follows **Heating Automatic** and the schedule. It is not forced on.

1-Wire bus 1 is not read while contact mode is on.


### 6.8 Front-panel button and user LED

The button is GPIO35, inverted, and input only. It is the binary sensor `button_1`. A press sets that sensor. You can add an automation in ESPHome or in Home Assistant.

U.1 is GPIO25. The factory YAML does not drive it. Add it as an output if you want the LED.

The status LED and the relay LED are not user outputs. See [7.2 What it does when](#72-what-it-does-when).

### 6.9 Backup, and getting back to a known state

Keep a copy of the YAML you adopted, and of the API encryption key. There is no factory-reset button in the factory YAML. To return to the published configuration, adopt the device again, or flash it over USB. See [7.3 Recovery — USB flashing](#73-recovery--usb-flashing).

### 6.10 Installing your own firmware

After Take control, build and upload from ESPHome, over the network or over USB-C. The board resets itself for the upload. You do not need a BOOT or RESET sequence. The USB bridge is a CP2102N. The auto-reset circuit drives EN and GPIO0.

<a id="firmware-updates"></a>
### 6.11 Firmware updates


The device supports two firmware update methods:

#### ESPHome updates (user-controlled)

After taking control in ESPHome Device Builder, firmware can be updated manually:

- Build new firmware from ESPHome
- Upload via OTA or USB
- Full control over configuration

> **Upgrading 1.0.7 → 1.1.0:** commissioning changes. After the update, U.2
> slow-blinks until the API encryption key is established and Home Assistant
> reconnects. Complete **Take control** / re-add the device with the new key as
> in [Wi-Fi provisioning and adoption](#35-wi-fi-provisioning-and-adoption).

#### Managed updates (HTTP)

The device also supports vendor-provided firmware updates.

A firmware update entity is exposed in Home Assistant, allowing the device to check for new firmware versions and install updates directly.

This mechanism uses the `update.http_request` component with a hosted firmware manifest,
downloading updates over HTTPS directly to the device.

If a newer firmware version is available, it can be installed directly from Home Assistant.

The device polls the firmware manifest every 6 hours (`update_interval: 6h`). To disable vendor-managed OTA, remove the `update:`, `http_request:`, and `ota: platform: http_request` blocks from your YAML. Updates will then only be possible via ESPHome OTA or USB.

> ℹ️ **OTA security:** OTA updates are downloaded over HTTPS from GitHub Pages. Trust depends on the security of the HomeMaster GitHub account; firmware files are not separately signed. If you need a stricter trust model, take control in ESPHome Device Builder and manage updates yourself.

> ⚠️ **OTA safety:** Do not interrupt a firmware update once started.
> If an OTA update is interrupted mid-flash, the device may fail to boot.
> If this occurs, reflash via USB-C using ESPHome or the ESP flashing tool.
> ESPHome safe mode is active for the first 10 boot attempts after a
> failed OTA — connect via USB and reflash to recover.

<a id="troubleshooting"></a>

## 7. If it does not work

### 7.1 Common issues

| Symptom | Checks | Action |
|---|---|---|
| Device not in HA or ESPHome Device Builder | PWR LED solid ON? U.2 slow-blinking? Same subnet as HA? Within 15 min of power-on? | Wait for Wi-Fi. Slow-blink U.2 usually means no API client yet — finish [commissioning](#35-wi-fi-provisioning-and-adoption). If Wi-Fi itself failed, power-cycle to reopen the 15-minute provisioning window and re-run Improv (BLE or USB) at [improv-wifi.com](https://improv-wifi.com). If USB on improv-wifi.com fails, use web.esphome.io → Connect → Configure Wi-Fi. |
| U.2 slow-blinks after flashing 1.1.0 or later, device otherwise works | Has the device been adopted in Home Assistant or ESPHome Device Builder? | Slow blink means no API client is connected. Complete **Take control** and add the device to Home Assistant. The LED goes out once Home Assistant connects. |
| No OpenTherm communication — all OT entities unavailable | O+ / O− connected? Boiler OpenTherm enabled in boiler settings? Short circuit on OT terminals? | - Check O+ / O− are firmly connected at both ends (no loose ferrules in the screw terminals).<br>- Verify OpenTherm is enabled in the boiler installer menu (often disabled by default).<br>- Confirm the boiler is OT-compliant. Some Vaillant models use eBus (e.g. VR66) and are not OpenTherm; most Worcester models do not support OT. Check the boiler manual.<br>- Look at ESPHome logs:<br>&nbsp;&nbsp;- `[opentherm] Timeout` → no response from boiler. Recheck wiring and that boiler-side OT is enabled.<br>&nbsp;&nbsp;- `[opentherm] Invalid response` → electrical noise. Re-route OT cable away from mains and use shielded twisted pair. |
| 1-Wire sensor shows unknown or no value | Sensor wired correctly (+5V, DATA, Gnd)? Stubs ≤ 0.5 m? Daisy-chain topology? **D1 External Contact** on? | Contact mode stops reading bus 1. Bus 2 is unaffected. If multiple sensors on one bus, assign explicit addresses in YAML. |
| Schedule is an hour or two off | **UTC Offset** and **Summer Time** | Home Assistant does not set the zone. Set both for the place where the gateway is installed. Factory default is UTC+1 with the Europe rule. |
| Comfort window stays on all day | Is either clock valid? | With no Home Assistant and no NTP the gateway stays in the comfort window. It does not turn the heating off for lack of a clock. |
| Boiler CH Setpoint will not stay where it was set | **Heating Automatic** | While that switch is on, the gateway rewrites the setpoint every 30 seconds. Turn it off to control the setpoint and CH Enable by hand. |
| CH and DHW turn off and will not stay on | **D1 External Contact**, **External Contact** | A closed contact forces both off, including at boot and with no Wi-Fi. Open the contact, or turn **D1 External Contact** off (the device reboots). |
| Relay does not switch | `Relay` switch entity enabled in HA? Wiring on C / NC correct? | Check external fuse or breaker. Note: NC contact is closed by default — load is powered when relay is OFF. |
| Relay switches but load does not work | External power connected to load circuit? Relay is dry-contact — it does not supply power. | Add external power supply to the load circuit. Use an external contactor for a load above 3 A. |
| Firmware update fails | Device has internet access? | Check manifest URL reachable: `https://isystemsautomation.github.io/homemaster-dev/OpenthermGateway/Firmware/manifest.json`. If `http_request`/`update` blocks removed from YAML, use ESPHome OTA instead. |
| Wi-Fi credentials changed, device unreachable | — | Power-cycle the device to reopen the 15-minute provisioning window, then set new credentials with Improv (BLE or USB) at [improv-wifi.com](https://improv-wifi.com) in Chrome or Edge. If USB on improv-wifi.com fails, use web.esphome.io → Connect → Configure Wi-Fi. |
| Device completely unreachable | Boot loop? OTA interrupted? | Reflash via USB. CP2102N bridge — Linux auto (add user to dialout), Windows auto via Windows Update, macOS needs the CP210x VCP driver with its extension enabled (see [7.3](#73-recovery--usb-flashing)). Use `https://web.esphome.io` (Chrome/Edge) or ESPHome Device Builder → Install → Plug into computer. USB can be connected with or without external power — no backfeed risk. |
| OT communication verification without HA | — | ESPHome Device Builder → Logs → look for `[opentherm]` lines: `Received response` = OK · `Timeout` = check wiring · `Invalid response` = check for electrical noise on OT line. Add `web_server: port: 80` to YAML for browser interface at `http://<device_ip>`. |


<a id="device-behaviour-reference"></a>
### 7.2 What it does when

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


#### LEDs

The front panel has 4 LEDs: **PWR**, **O.1**, **U.1** and **U.2**.

| LED | Behaviour | Meaning |
|---|---|---|
| PWR | Solid ON | Device is powered |
| O.1 | Solid ON | Relay is energised |
| U.1 | Firmware-controlled | Configurable in ESPHome YAML |
| U.2 | Off | Normal operation |
| U.2 | Slow blink (~1 Hz) | Warning. Includes Wi-Fi disruption, and the native API with no client connected |
| U.2 | Fast blink | Error found during setup |
| U.2 | Blink pattern | OTA update in progress |

U.2 is the ESPHome `status_led` on GPIO33, inverted. U.1 is the user LED on GPIO25. O.1 follows the relay. PWR is fed from the +5 V rail.

From firmware **1.1.0** the native API is encrypted. Until an API client connects with the device key, U.2 slow-blinks from boot. On firmware 1.0.7 the API was not encrypted, and U.2 usually went dark soon after Wi-Fi came up. After an upgrade to 1.1.0 or later, a slow-blinking U.2 means the device is waiting to be adopted.


<a id="usb-serial-driver--port-access"></a>
### 7.3 Recovery — USB flashing

Reflash over USB-C with ESPHome or the ESP flash tool. USB can be connected with or without the external supply. USB on its own is enough to power the logic.


The USB Type-C port uses a **Silicon Labs CP2102N** USB-to-UART bridge for serial console, Improv Wi-Fi provisioning over USB Serial, and ESPHome USB flashing.

- **Windows** — The CP210x driver installs automatically via **Windows Update** on first connect. The port appears as `COMx` in Device Manager.
- **macOS** — Install the **Silicon Labs CP210x VCP driver**, then **enable its system extension**: on **macOS 15 / 26**, open **System Settings → General → Login Items & Extensions → Extensions**; on older macOS, use **System Settings → Privacy & Security** and allow the Silicon Labs extension. Log out and back in, or reboot, if prompted.
- **Linux** — Support is **in-kernel** (`cp210x`). Add your user to the **`dialout`** group (`sudo usermod -aG dialout $USER`), then log out and back in. The port appears as `/dev/ttyUSB0` or similar.

**Bluetooth (BLE Improv):** no driver is needed. **Web Bluetooth** works in Chrome/Edge on most platforms; on **desktop Linux** it is **off by default** (use USB Serial or enable the browser flag); **Firefox** and **iOS** do not support Web Bluetooth — use USB Serial or Chrome/Edge on Android for BLE provisioning.



## Appendix

### A1. Pinout and mechanical drawing

![Pinout](https://www.home-master.eu/files/OpenthermGateway/Images/pinout.svg)

![System block diagram](https://www.home-master.eu/files/OpenthermGateway/Images/block_diagram.svg)

![Opentherm Gateway mechanical drawing](https://www.home-master.eu/files/OpenthermGateway/Images/OTGWDimensions.png)

*Mechanical drawing: front and side view, dimensions in mm*

The terminal positions are in [4.1 Terminal map](#41-terminal-map) and in [A11. Terminal position tables](#a11-terminal-position-tables).

### A2. GPIO map


These assignments match the board and the factory YAML. Bus 1 is D1 on GPIO4. Bus 2 is D2 on GPIO5. Do not reassign a reserved GPIO in custom YAML.

| GPIO | Function | User-configurable |
|---|---|---|
| GPIO4 | 1-Wire Bus 1 (D1 terminal), or an external dry contact when **D1 External Contact** is on | No — reserved |
| GPIO5 | 1-Wire Bus 2 (D2 terminal) — strapping pin, pulled HIGH via 10 kΩ at boot | No — reserved |
| GPIO21 | OpenTherm receive (optocoupler) | No — reserved |
| GPIO26 | OpenTherm transmit (optocoupler) | No — reserved |
| GPIO25 | User LED U.1 | Yes — add to ESPHome YAML as output |
| GPIO32 | Relay output | No — reserved |
| GPIO33 | Status LED U.2 (inverted) — ESPHome status_led | No — reserved |
| GPIO35 | Button input (inverted, input only) | No — reserved |

<a id="led-and-button-behaviour"></a>


### A3. Front panel

The front panel has 1 button and 4 LEDs. The legends are **PWR**, **O.1**, **U.1** and **U.2**.

| Legend | What it shows |
|---|---|
| PWR | Power. Fed from +5 V |
| O.1 | Relay state. Driven with the relay coil |
| U.1 | User LED, GPIO25 |
| U.2 | Status LED, GPIO33, inverted |
| Button | GPIO35, inverted |


### A4. Entities exposed

<details>
<summary>Click to expand full entity reference table</summary>

| Entity | Type | Default | Description |
|---|---|---|---|
| Button | Binary Sensor | Enabled | Physical button (GPIO35) |
| ESP Status | Binary Sensor | Enabled | Wi-Fi / API connection status |
| Relay | Switch | Enabled | Dry-contact relay output (GPIO32) |
| Heating Automatic | Switch | Enabled, on | When on, the gateway writes the CH setpoint and turns CH on. When off, both are left as set |
| Weather Compensation | Switch | Enabled, on | Curve from the outside temperature. Off uses Fixed Flow Setpoint inside the comfort window |
| Comfort Window | Binary Sensor | Enabled | On inside the Monday-to-Friday or Saturday-and-Sunday window |
| D1 External Contact | Switch | Enabled, off (config) | Off: D1 is 1-Wire. On: D1 is a dry contact. Changing it reboots the device |
| External Contact | Binary Sensor | Enabled | Closed contact, after a 5 s filter. Unknown while D1 is 1-Wire. Closed disables CH and DHW |
| Weekday Comfort Start | Datetime | Enabled, 17:00 (config) | Monday–Friday window start |
| Weekday Comfort End | Datetime | Enabled, 23:00 (config) | Monday–Friday window end |
| Weekend Comfort Start | Datetime | Enabled, 09:00 (config) | Saturday and Sunday window start |
| Weekend Comfort End | Datetime | Enabled, 23:00 (config) | Saturday and Sunday window end |
| Fixed Flow Setpoint | Number | Enabled, 55 °C (config) | Flow temperature when compensation is off or no outside temperature is available |
| Eco Flow Setpoint | Number | Enabled, 35 °C (config) | Flow temperature outside the comfort window |
| Curve Cold Outside | Number | Enabled, −15 °C (config) | Cold end of the curve |
| Curve Cold Flow | Number | Enabled, 65 °C (config) | Flow temperature at the cold end |
| Curve Warm Outside | Number | Enabled, +15 °C (config) | Warm end of the curve |
| Curve Warm Flow | Number | Enabled, 35 °C (config) | Flow temperature at the warm end |
| Outside Temperature Source | Select | Enabled (config) | Boiler, then 1-Wire, then Home Assistant |
| Outside Temperature Input | Number | Enabled (config) | Outside temperature written from Home Assistant. Expires after 30 minutes |
| Outside Temperature In Use | Sensor | Enabled | Reading the curve is using |
| Flow Setpoint By Curve | Sensor | Enabled | Curve result before the schedule substitutes the eco setpoint |
| UTC Offset | Number | Enabled, +1 h (config) | Standard-time offset. Home Assistant does not replace this |
| Summer Time | Select | Enabled, Europe (config) | Daylight-saving rule. Home Assistant does not replace this |
| Boiler CH Enable | Switch | Enabled | Enable central heating |
| Boiler DHW Enable | Switch | Enabled | Enable domestic hot water |
| Boiler CH Setpoint | Number | Enabled | CH flow temperature setpoint 20–80 °C. Rewritten every 30 s while Heating Automatic is on |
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

### A5. Default firmware configuration

The full shipped configuration is available in the repository:
[opentherm.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/site/OpenthermGateway/Firmware/opentherm.yaml)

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


### A6. ESPHome compatibility

- Minimum ESPHome version for firmware **1.1.0** and **1.3.0**: **2026.7.0**.
- The published firmware is **1.3.0**, from `OpenthermGateway/Firmware/manifest.json`.

### A7. Support


| Channel | Link |
|---|---|
| 🛠️ Official Support | [home-master.eu/support](https://www.home-master.eu/support) |
| 📺 YouTube | [youtube.com/@HomeMaster](https://youtube.com/@HomeMaster) |
| 🛡️ Reddit | [reddit.com/r/HomeMaster](https://reddit.com/r/HomeMaster) |
| 📷 Instagram | [instagram.com/home_master.eu](https://instagram.com/home_master.eu) |
| 🔬 Hackster | [hackster.io/homemaster](https://hackster.io/homemaster) |
| 🐙 GitHub | [isystemsautomation](https://github.com/isystemsautomation/homemaster-dev) |


### A8. Files

| Resource | Link |
|---|---|
| Product page | [home-master.eu](https://www.home-master.eu/shop/opentherm-gateway-59) |
| Repository | [GitHub](https://github.com/isystemsautomation/homemaster-dev/tree/site/OpenthermGateway) |
| Firmware YAML | [opentherm.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/site/OpenthermGateway/Firmware/opentherm.yaml) |
| OTA image | [homemaster-opentherm-firmware.ota.bin](https://isystemsautomation.github.io/homemaster-dev/OpenthermGateway/Firmware/homemaster-opentherm-firmware.ota.bin) |
| Firmware changelog | [CHANGELOG.md](Firmware/CHANGELOG.md) |
| Schematics | [Schematics/](Schematics/) |

<!-- hm:documents:start -->
| Document | |
|---|---|
| User manual — online | <a href="https://www.home-master.eu/docs/opentherm/user-manual" hreflang="en">EN</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-de" hreflang="de">DE</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-fr" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-ro" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-it" hreflang="it">IT</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-es" hreflang="es">ES</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-pl" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/docs/opentherm/user-manual-nl" hreflang="nl">NL</a> |
| User manual — PDF | <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenTherm_UserManual.pdf" hreflang="en">EN</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_de.pdf" hreflang="de">DE</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_fr.pdf" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_ro.pdf" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_it.pdf" hreflang="it">IT</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_es.pdf" hreflang="es">ES</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_pl.pdf" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_UserManual_nl.pdf" hreflang="nl">NL</a> |
| Datasheet — PDF | <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenTherm_Datasheet.pdf" hreflang="en">EN</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_de.pdf" hreflang="de">DE</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_fr.pdf" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_ro.pdf" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_it.pdf" hreflang="it">IT</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_es.pdf" hreflang="es">ES</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_pl.pdf" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenthermGateway_Datasheet_nl.pdf" hreflang="nl">NL</a> |
| EU Declaration of Conformity — PDF | <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/DoC_OTGW-R1.pdf" hreflang="en">EN</a> |
| UK PSTI statement — PDF | <a href="https://www.home-master.eu/files/OpenthermGateway/Manuals/PSTI_OpenthermGateway.pdf" hreflang="en">EN</a> |
<!-- hm:documents:end -->

### A9. Open source and licensing


HomeMaster is published under more than one licence, because the parts have
different origins. The table says which licence covers what, and where the terms
are.

| What | Licence | Terms |
|---|---|---|
| Hardware design — schematics, PCB layout, BOM | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [about the licence](https://opensource.org/license/cern-ohl-w) |
| Our ESPHome configuration — `opentherm.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |
| The compiled firmware images — `homemaster-opentherm-firmware.ota.bin` | GPL-3.0 | [`Firmware/LICENSE.esphome-gpl-3.0`](Firmware/LICENSE.esphome-gpl-3.0) · [full text](https://www.gnu.org/licenses/gpl-3.0.en.html) |

#### Why the firmware images are GPL-3.0 and the YAML is not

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

#### Home Assistant

Home Assistant is licensed under the
[Apache License 2.0](https://home-assistant.io/developers/license/). We do not
redistribute any Home Assistant code. The module talks to Home Assistant over
the ESPHome native API, which is an interface, not a copy.

Firmware release history: [Firmware/CHANGELOG.md](Firmware/CHANGELOG.md)


### A10. Compliance and certifications


The OpenTherm Gateway module is CE marked. **ISYSTEMS AUTOMATION S.R.L.** (HomeMaster® brand)
maintains the technical documentation, a signed EU Declaration of Conformity (DoC),
and a signed UK PSTI statement of compliance for Great Britain.

#### Applicable EU directives

- **EMC Directive 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Class B emissions),
  EN 55035:2017 + A11:2020 (immunity); tested by Idvorsky Laboratories Ltd., Belgrade, Serbia
  (Job #1648, 20 April 2026)
- **Low Voltage Directive 2014/35/EU** — EN 62368-1:2020 + A11:2020; in-house dielectric and isolation
  test by ISYSTEMS AUTOMATION S.R.L. internal compliance laboratory
- **Radio Equipment Directive 2014/53/EU** — EN 300 328 V2.2.2, EN 301 489-1 V2.2.3,
  EN 301 489-17 V3.2.4, EN 18031-1:2024
- **RoHS Directive 2011/65/EU** — EN IEC 63000 technical documentation

#### Compliance documents

| Document | File |
|---|---|
| EU Declaration of Conformity (DoC) | [DoC_OTGW-R1.pdf](https://www.home-master.eu/files/OpenthermGateway/Manuals/DoC_OTGW-R1.pdf) |
| UK PSTI Statement of Compliance | [PSTI_OpenthermGateway.pdf](https://www.home-master.eu/files/OpenthermGateway/Manuals/PSTI_OpenthermGateway.pdf) |
| Datasheet | [OpenTherm_Datasheet.pdf](https://www.home-master.eu/files/OpenthermGateway/Manuals/OpenTherm_Datasheet.pdf) |

#### Trademarks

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


### A11. Terminal position tables

Every terminal, with its position, group and function. The positions are the front label. The generated map is in [4.1 Terminal map](#41-terminal-map).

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

## Manufacturer

<!-- hm:manufacturer:start -->
**ISYSTEMS AUTOMATION S.R.L.** (HomeMaster® brand)  
**Registered office:** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania  
**Office / contact address:** Str. Diligentei 18, 100575 Ploiesti, Jud. Prahova, Romania  
**CUI / VAT:** RO 21537032  
**EUID:** ROONRC.J2007000919293  
**Tel:** +40 747 757 798  
**Website:** [https://www.home-master.eu](https://www.home-master.eu)
<!-- hm:manufacturer:end -->
