<a href="https://devices.esphome.io/devices/homemaster-microplc/"><img src="https://media.esphome.io/made-for-esphome/made-for-esphome-black-on-white.svg" alt="Made for ESPHome" height="28"></a>

# MicroPLC — ESP32 DIN-rail Modbus controller

The MicroPLC is a HomeMaster controller with one relay, one digital input and one 1-Wire bus. It is also an RS-485 Modbus RTU master for HomeMaster expansion modules. ESPHome is pre-installed. The controller runs the logic. Home Assistant shows the state and keeps the history.

![Device](https://www.home-master.eu/files/MicroPLC/Images/MicroPLC.png)

**Part No.:** MicroPLC-R1 · **Hardware Version:** V1.0 · **Manufacturer:** ISYSTEMS AUTOMATION S.R.L.

**Document:** UM-MicroPLC Rev. E · 2026-12-21

Read the sections in this order: [what it is](#1-what-it-is) · [before you wire](#2-before-you-wire) · [mount and bring online](#3-mount-it-and-bring-it-online) · [wiring](#4-wiring) · [put modules on the bus](#5-put-modules-on-the-bus). The sections after those explain how to change what the controller does. The [appendix](#appendix) is reference material.

## 1. What it is

The MicroPLC drives a bus of HomeMaster I/O modules over RS-485. It also has onboard I/O for a small local job: one relay, one digital input, one 1-Wire bus and a real-time clock. The native Home Assistant API needs no MQTT broker. The onboard entities need no Modbus register mapping.

The controller keeps running its own logic when Home Assistant is offline. Improv can put the module on Wi-Fi over BLE or over USB. The supply is 24 V DC nominal. There is no AC mains input. There is no Ethernet port and no microSD slot.

The RS-485 port is not galvanically isolated. This matters when the bus leaves the cabinet. [4.5 RS-485](#45-rs-485) says what to do.

The compiled firmware images are GPL-3.0. The ESPHome YAML is MIT. The hardware design is CERN-OHL-W v2. See [A8. Open source and licensing](#a8-open-source-and-licensing).

### 1.1 Specifications

The table is the specification. The prose in this manual points here and does not keep a second copy of a figure.

<!-- hm:specs:start -->
| Specification | Details |
|---|---|
| Microcontroller | ESP32-WROOM-32U-N16 (dual-core) |
| Power Input | 24 V DC nominal |
| Power consumption | 50 mA typical, 100 mA maximum @ 24 V DC (≈ 1.2 W typical, ≈ 2.4 W maximum) |
| RTC | RTC (PCF8563); backup battery holder, battery not fitted |
| Document revision | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |
| Digital Inputs | 1 × 24 V DC discrete input (DIx + GNDx), dry-contact closure (ISO1212 input receiver; the channel is isolated from the controller, while the loop is wetted from the module's own 24VDC_FUSED rail, so there is no galvanic barrier between field and module); per-channel PTC fuse, TVS surge suppression, and EMI filtering |
| Relay outputs | 1 × relay, C and NC only (SPST-NC); 3 A @ 250 VAC (module limit) |
| Temperature Inputs | 1 × 1-Wire (DS18B20 compatible) |
| User Interface | 1 front-panel button, 6 LEDs (1 user, 1 status, RX, TX, relay, DI) |
| RS-485 | half-duplex Modbus RTU, not galvanically isolated |
| Wi-Fi | Wi-Fi (ESP32), external antenna on SMA; antenna supplied |
| USB | USB-C (ESD protected, CC detection, data to ESP32) |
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
| Terminal type | Fixed PCB screw terminals, 5.08 mm pitch |
| Wire cross-section | 0.5–2.5 mm² (AWG 20–14) |
| Tightening torque | 0.5 Nm |
| Net weight | 122 g |
| Gross weight | 218 g |
| Pack size | 140 × 96 × 95 mm (L × W × H) |
<!-- hm:specs:end -->

![Mechanical drawing](https://www.home-master.eu/files/MicroPLC/Images/dimensions.png)

*Mechanical drawing: front and side view, dimensions in mm*

## 2. Before you wire

> ⚠️ **Safety — read before installation:**
> - Only qualified personnel may install this module.
> - The supply is **24 V DC nominal**. There is no mains supply input. Mains may reach the relay contact C / NC only, within the module limit.
> - **Disconnect the supply before you change the wiring.**
> - The relay output is **not internally fused**. Protect the load with an external fuse or breaker. The protection must not exceed the module limit in [1.1 Specifications](#11-specifications): **3 A @ 250 VAC**.
> - Switch a load above that limit through an external contactor. Do the same for an inductive load and for a load with a high inrush current.
> - The RS-485 port is **not galvanically isolated**. Run COM to every node. Where the bus leaves this cabinet's earth reference, fit an external RS-485 isolator at that boundary.
> - Install the module inside a closed control cabinet only. Protect every terminal from accidental contact.
> - The **24 V DC** input is SELV.
> - Follow the local electrical code.

The relay board carries varistor RV1 (07D431K), optocoupler U8 (SFH6156), transistor Q2 and relay K1 (HF115F). The relay-board schematic connects RV1 across the two relay contact terminals, C and NC. RV1 is not connected from C to PE or to N.

## 3. Mount it and bring it online

### 3.1 What you need

**In the box:** the module, and the external Wi-Fi antenna. The antenna uses the SMA connector on the front. Nothing else is in the box. There is no power supply and no DIN rail. The RTC holder has no cell. See [7.3 Real-time clock battery](#73-real-time-clock-battery).

You supply:

- A 35 mm DIN rail inside a closed, ventilated control cabinet.
- A 24 V DC nominal SELV supply.
- A computer with Chrome or Edge, for Wi-Fi provisioning.
- A USB-C cable, if you provision over serial.
- Home Assistant on the same subnet, with ESPHome installed.

The device and Home Assistant must be on the **same subnet**. Auto-discovery needs **mDNS**. On a VLAN, add an mDNS repeater, or give the device a static IP in its ESPHome YAML. The ESPHome API uses **TCP port 6053**. Managed updates need the device to reach GitHub Pages over **HTTPS (port 443)**.

### 3.2 DIN rail mounting

- Mount the module on a 35 mm DIN rail. The width is in [1.1 Specifications](#11-specifications).
- Install it only inside a ventilated control cabinet.
- The cabinet must have a protective front plate over every terminal, and a door that closes.
- Do not install it outdoors or anywhere it is exposed.

### 3.3 Opening the enclosure

Latches on both sides of the unit hold the top cover. Release them and lift the cover off. This gives access to the MCU board and the CR2032 holder B1. The RTC holder is on the MCU board. See [7.3 Real-time clock battery](#73-real-time-clock-battery).

### 3.4 Power

Connect the 24 V DC nominal supply to **+V** and **0V**. The terminal map is in [4.1 Terminal map](#41-terminal-map). The supply figure is in [1.1 Specifications](#11-specifications).

![Power input](https://www.home-master.eu/files/MicroPLC/Images/wiring_power.svg)

*24 V DC to +V and 0V.*

USB-C is for programming and for serial provisioning. The supply current is in the specification.

The 24 V DC input is SELV. See [2. Before you wire](#2-before-you-wire).

### 3.5 Wi-Fi provisioning and adoption

From firmware **1.1.0** the factory image has an encrypted native API and a timed provisioning window. First you put the device on the network. Then you adopt it. Adoption gives that unit its own API encryption key.

The published factory YAML carries no key. The file is the same for every unit, and anyone can download it.

Firmware **1.3.2** requires **ESPHome ≥ 2026.7.0**.

#### 1. Wi-Fi provisioning

Provision over **Bluetooth (BLE)** or over **USB-C (Serial)**.

1. Power on the device.
2. Open <https://improv-wifi.com> in Chrome or Edge.
3. Connect over Bluetooth LE or USB Serial.
4. Enter the Wi-Fi SSID and password, then connect.
5. Wait until the device joins the Wi-Fi.

> **Known issue (Nov 2026):** improv-wifi.com may not open the Wi-Fi setup dialog over USB Serial. This is a bug in the site's Improv SDK, not in the device. If it happens, use https://web.esphome.io in Chrome or Edge. Connect the device with a USB-C cable, choose **Connect**, select "CP2102N USB to UART Bridge Controller", then **Configure Wi-Fi**. Do not click Install.

The factory YAML sets `improv_ble` with `authorizer: none`. Provision the device where you trust the BLE range.

#### 2. Provisioning window (15 minutes)

The factory YAML sets the provisioning timeout to **15 minutes**. After power-on, the device accepts initial configuration for that window. When the window closes:

- new native API clients are refused
- BLE Improv stops accepting Wi-Fi credentials

**Power-cycle the device** to reopen the window. Serial provisioning over USB keeps working, because it needs physical access.

#### 3. Take control / adoption

The device appears in ESPHome Device Builder as `homemaster-microplc-<mac>`, running `homemaster.microplc 1.3.2`. That name and version match `MicroPLC/Firmware/manifest.json` and the factory YAML. Press **Take control**. The dashboard imports the configuration from GitHub. That step creates the **API encryption key** and the **OTA password** for this device.

#### 4. Encryption key — save it

Each device gets its own key at adoption. Save the key. You need it when you move the device to another Home Assistant instance. You can read it later under **Device info → Show encryption key**.

### 3.6 Verify

Once the device is powered and adopted, check all of the following:

- **PWR** is on.
- The status LED is off. A slow blink means a warning is active. See [7.2 What it does when](#72-what-it-does-when).
- The device is listed in Home Assistant under Settings → Devices & Services → ESPHome.
- The **DI** LED follows the input when you close the contact.
- The relay LED, marked **O.1** on the front, follows the relay when you toggle the switch in Home Assistant.
- **RX** and **TX** blink when the controller polls the RS-485 bus.

The factory YAML exposes the entities listed in [A5. Entities exposed](#a5-entities-exposed). The 1-Wire temperature entity is one of them.

The firmware-update check runs 10 seconds after Wi-Fi connects. That delay is in the factory YAML.

If any of these checks fails, go to [7.1 Common issues](#71-common-issues).

## 4. Wiring

Wire one terminal group at a time. Terminal numbers are the positions on the case.

### 4.1 Terminal map

![MicroPLC terminal map](https://www.home-master.eu/files/MicroPLC/Images/terminal_map.svg)

<!-- hm:terminal-map:begin -->

**Top row** (24Vdc | DI 24Vdc | RELAY)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | +V | POWER | 24 V DC input |
| 2 | 0V | POWER | 24 V DC return |
| 3 | I.1 | DI1 | DI1 input |
| 4 | GND | DI1 | DI1 return |
| 5 | C | RELAY | Relay common |
| 6 | NC | RELAY | Relay normally closed |

**Bottom row** (RS-485 | BUS)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | COM | RS485 | RS-485 signal reference |
| 2 | B | RS485 | RS-485 data - |
| 3 | A | RS485 | RS-485 data + |
| 4 | +5V | BUS | 1-Wire sensor supply |
| 5 | D | BUS | 1-Wire data |
| 6 | Gnd | BUS | 1-Wire ground |

**Ports & service interfaces**

| Id | Type | Note |
|----|------|------|
| USB-C |  | 5 V via USB-C (programming) |

**Housing notes**

- Relay exposes C and NC only. There is no NO terminal and the contact is CLOSED when the relay is de-energised - the same inverted behaviour as the OpenTherm Gateway.
- ONE 1-Wire bus. The front legend reads '1WIRE 1/2'. The terminals are +5V, D and Gnd: one data line, not two data terminals.
- DI pair reads signal-then-GND, like DIM and opposite to DIO.
- Power reads +V then 0V.

<!-- hm:terminal-map:end -->

The front photograph shows one data terminal, marked **D**. The legend still reads **1WIRE 1/2**.

### 4.2 Digital inputs

The module has one digital input. Wire a dry contact between **I.1** and **GND**. The loop is wetted from the module's own rail. There is no galvanic barrier between the field and the module. The specification row states the receiver, the rail and the protection. Do not apply an external voltage to this input.

![Digital input](https://www.home-master.eu/files/MicroPLC/Images/wiring_di.svg)

*Dry contact between I.1 and GND.*

### 4.3 Relay outputs

The relay exposes **C** and **NC** only. There is no NO terminal. When the relay is de-energised, the contact is closed and the load is powered. Use this output where the load must switch on if the panel loses power. Do not use it as a fail-off output for a pump, a valve or a heater.

<!-- hm:relay-nc:begin -->
> ⚠️ **NC relay (reserve):** The onboard relay exposes **C and NC only** (no NO
> terminal). When the device is unpowered or the relay is switched OFF, the NC
> contact is **closed** and the load is **powered**. This channel is a
> **reserve** for the installer — use it where equipment must switch **on** if
> the panel loses power. Do not treat it as a normal failsafe-off output; use a
> module with NO/SPDT contacts (e.g. DIO-430-R1) for pumps, valves and heaters
> that must stay off when unpowered.
<!-- hm:relay-nc:end -->

The relay is not internally fused. The module limit is in [1.1 Specifications](#11-specifications).

![Relay wiring](https://www.home-master.eu/files/MicroPLC/Images/wiring_relay.svg)

*Load switched through C and NC.*

### 4.4 1-Wire sensors

The module has one 1-Wire bus. Connect the sensor to **+5V**, **D** and **Gnd**. The factory YAML reads a Dallas temperature sensor on that bus.

![1-Wire wiring](https://www.home-master.eu/files/MicroPLC/Images/wiring_1wire.svg)

*1-Wire sensor on +5V, D and Gnd.*

Wire sensors as a daisy chain. Do not use star wiring. Keep each sensor stub at 0.5 m or shorter. A DATA pull-up of 4.7 kΩ is the typical value. Use 2.2–3.3 kΩ for a long run or a heavy load. Those cable figures are the ones the datasheet states.

The factory configuration exposes one temperature entity. A second sensor needs its own entry in your YAML.

### 4.5 RS-485

<!-- hm:rs485-order:begin -->
> **Terminal order differs across the HomeMaster range.**
> Always read the silkscreen - do not wire by habit from another module.
> On this module the order is **COM-B-A**.
> Swapping A and B damages nothing but the node will not communicate.
> COM is required on every node.
<!-- hm:rs485-order:end -->

The transceiver is MAX485CSA+T. It is half-duplex. The port is not galvanically isolated: the transceiver shares the logic ground. The factory UART is `uart_modbus`. TX is GPIO17. RX is GPIO16. The baud rate is 19200.

![RS-485 wiring](https://www.home-master.eu/files/MicroPLC/Images/wiring_rs485.svg)

*A, B and COM to the next node.*

- Use one twisted pair for A and B.
- Run **COM** to every node. This is required, because the port is not isolated.
- The datasheet recommends a characteristic impedance of 120 Ω for that pair.
- No 120 Ω terminator is fitted on the board. Fit a 120 Ω resistor at the two physical ends of the bus only.
- The MCU-board schematic shows MAX485 U9 with A and B leaving the transceiver. That sheet shows no bias resistor and no terminator on A or B. The relay-board schematic pulls A to +5 V through R1 (4.7 kΩ) and pulls B to GND through R2 (4.7 kΩ). C1 (100 pF) sits between A and B. With the bus idle, A sits above B.
- Bond the cable shield to cabinet PE at one end only. Do not land a shield on A, B or COM.
- Where the bus enters another earthing system, fit an external galvanic RS-485 isolator at that boundary.

### 4.6 Cable routing and shields

Run 1-Wire and RS-485 cables away from mains wiring, relay outputs, contactors, motor cables and other power wiring. Where a signal cable must cross a power cable, cross it at 90°. Keep the run short. Do not run a signal cable parallel to a high-current conductor.

Use shielded, twisted cable. Bond each shield to the cabinet PE/EMC ground at the controller end only. Where both ends sit in cabinets with equipotential bonding, you may bond the shield at both ends. Use a 360° clamp.

## 5. Put modules on the bus

This is the MicroPLC's main job. It is the Modbus RTU master. The factory YAML already opens the bus as `uart_modbus`. You add a `modbus:` block and one entry for each module.

### Bus parameters

| Parameter | Value |
|---|---|
| Baud rate | 19200 |
| Data bits | 8 |
| Parity | none |
| Stop bits | 1 |
| Terminals | A / B / COM — order on this module is **COM-B-A** |

The factory YAML sets only `baud_rate: 19200`. ESPHome 2026.10.2 defaults the UART to 8 data bits, no parity and 1 stop bit, which is 8N1. Every module on the bus must use the same parameters. Wiring rules are in [4.5 RS-485](#45-rs-485).

### Procedure

1. **Set the module address.** A HomeMaster expansion module has a WebConfig page. Set a unique Modbus address there before you put the module on the bus. Two modules at the same address will not both answer.
2. **Wire A, B and COM.** Read the silkscreen on each board. The terminal order is not the same on every module.
3. **Power up** and read the ESPHome log. A module that answers appears there. A module that does not answer shows a timeout.

### Worked example — one DIO-430-R1

The DIO-430-R1 manual says the factory Modbus address is **3**, and that the address range is **1–247**. Its ESPHome example uses `dio_address: 4`. That value must match the address set in WebConfig.

1. Set the DIO-430-R1 address in WebConfig. The published example uses 4. The factory default is 3, so change it if you follow the example.
2. Set the DIO-430-R1 baud rate to 19200, the rate in the MicroPLC factory YAML.
3. Wire COM, B and A. On the MicroPLC the order is COM-B-A. Read the DIO silkscreen before you land the wires on that module.
4. In your MicroPLC YAML, add the package or the `modbus_controller` block that the DIO manual shows, with the address that matches WebConfig.
5. Power the bus and confirm that the DIO entities appear.

### How many modules, and how far

Two different limits apply, and the one you hit first is almost never the electrical one.

**Polling — the limit that matters.** Seven to ten modules per controller is the practical working point for a HomeMaster bus. Every module's registers are read in turn over one half-duplex line, so each module you add lengthens the cycle for all the others. Beyond ten, split the installation across more than one controller rather than lengthening the bus.

**Electrical.** RS-485 budgets a bus at **32 unit loads**. The number of devices that allows depends on each device's unit load: the MicroPLC's MAX485 is a full-unit-load transceiver, not one of the reduced-load parts, so it counts as one. Check the unit load of anything else you put on the line.

**Length.** At 19200 baud the cable is not the constraint in a building installation; termination, the COM reference and separation from power wiring are. Keep the bus to one trunk with short spurs, terminate only at the two ends, and run COM to every node.

Any standard Modbus RTU slave can be added the same way, with a `modbus_controller:` block of your own.

## 6. Change what it does

Edit your own copy of the configuration, after **Take control**. Until then the module runs the factory YAML.

### 6.1 How it leaves the factory

The factory YAML configures the digital input, the relay, the button, the status LED, the 1-Wire temperature entity and the RS-485 UART. It does not configure an Ethernet port, an analog input, an RTD input or a microSD card. Those are not fitted.

### 6.2 Where the configuration lives

The configuration that ships on the device is published beside the firmware: [microplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/site/MicroPLC/Firmware/microplc.yaml). Do not edit that file. Take a copy into your ESPHome dashboard and edit the copy.

### 6.3 What is already configured

| Entity | What it is |
|---|---|
| DI #1 | Digital input on GPIO36 |
| Relay | Relay on GPIO26 |
| Button | Front-panel button on GPIO39 |
| 1-Wire Bus 1 Temperature | Dallas sensor on the GPIO4 bus |
| ESP Status | Connection status |

The diagnostic entities are listed in [A5. Entities exposed](#a5-entities-exposed).

### 6.4 Configuring the inputs and outputs

#### Digital inputs

The factory entity is `DI #1` on GPIO36. You can rename it, invert it, or use it in an automation. Do not move it to another pin. The firmware comment and the YAML name GPIO36.

#### Relay outputs

The factory entity is `Relay` on GPIO26. The contact behaviour does not change when you rename the entity. See [4.3 Relay outputs](#43-relay-outputs).

#### User LEDs

The status LED is `status_led` on GPIO25, with `inverted: true`. The other front-panel LEDs are hardware-driven. The factory YAML does not drive them.

### 6.5 Several sensors on one 1-Wire bus

The factory YAML defines one bus, `ow_bus_1`, on GPIO4, and one temperature entity on that bus. To add a sensor, add another `dallas_temp` entry on the same bus and give each sensor its address. The factory file does not list those addresses.

### 6.6 Modbus addresses

The MicroPLC is the master. It does not take a slave address. Each expansion module keeps its own address. Set that address on the module, then use the same number in the MicroPLC YAML. The worked example is in [5. Put modules on the bus](#5-put-modules-on-the-bus).

### 6.7 Backup, and getting back to a known state

Keep a copy of the YAML you adopted, and of the API encryption key. There is no factory-reset button in the factory YAML. To return to the published configuration, adopt the device again from the published YAML, or flash it over USB. See [7.4 Recovery — USB flashing](#74-recovery--usb-flashing).

### 6.8 Installing your own firmware

After Take control, build and upload from ESPHome Device Builder, over the network or over USB-C. The board resets itself for the upload. You do not need a BOOT or RESET sequence.

### 6.9 Firmware updates

#### ESPHome updates (user-controlled)

After Take control, you can build new firmware in ESPHome and upload it over the network or over USB. You then control the configuration.

#### Managed updates (HTTP)

The factory YAML also exposes a firmware-update entity. The device reads this manifest every 6 hours:

`https://isystemsautomation.github.io/homemaster-dev/MicroPLC/Firmware/manifest.json`

To stop vendor updates, remove the `update:`, `http_request:` and `ota: platform: http_request` blocks from your YAML. Updates then use ESPHome OTA or USB only.

> ℹ️ **OTA security:** The device downloads updates over HTTPS from GitHub Pages. The firmware files are not separately signed. If you need a stricter trust model, take control and manage updates yourself.

> ⚠️ **OTA safety:** Do not interrupt a firmware update. If an update stops mid-flash, reflash over USB-C.

## 7. If it does not work

### 7.1 Common issues

| Symptom | Checks | Action |
|---|---|---|
| Device not in Home Assistant or ESPHome Device Builder | Is PWR on? Is the status LED blinking? Same subnet? Inside the 15-minute window? | Finish [3.5 Wi-Fi provisioning and adoption](#35-wi-fi-provisioning-and-adoption). Power-cycle to reopen the window. Use USB Serial if the BLE window has closed. |
| Digital input not responding | Does the DI LED follow the contact? Is the contact wired between I.1 and GND? | Wire a dry contact. Do not apply an external voltage. |
| Relay does not switch | Is the Relay entity present? | Toggle it from Home Assistant. Check the external fuse on the load. |
| 1-Wire sensor shows no value | Is the sensor on +5V, D and Gnd? Is the stub 0.5 m or shorter? | Check the wiring. Give each sensor its own address if you add a second one. |
| Modbus module not responding | Address, baud rate, A/B order, COM | Read the log for a timeout. Confirm A to A and B to B. Confirm COM at every node. |
| Firmware update fails | Can the device reach the manifest URL? | If you removed the update blocks, use ESPHome OTA or USB. |
| Wi-Fi credentials changed | — | Provision again over USB-C. The serial path does not depend on Wi-Fi. |
| Device unreachable | Did an update stop? | Reflash over USB. See [7.5 USB serial driver and port access](#75-usb-serial-driver-and-port-access). |

### 7.2 What it does when

<!-- LED behaviour during the provisioning window is not documented by upstream
     ESPHome and is not confirmed here — awaiting clarification. Do not document
     observed quirks (e.g. LED staying dark while waiting for setup) until upstream does. -->

The status LED is driven by ESPHome `status_led` on GPIO25, with `inverted: true`.

| Behaviour | Meaning |
|---|---|
| Off | Normal operation — no warning or error |
| Slow blink (~1 Hz) | Warning active. Warnings include Wi-Fi disruption and the native API being present with **no client connected** |
| Fast blink | Error found during setup |

The other front-panel LEDs are hardware-driven. This component does not control them.

The factory YAML sets no `restore_mode` on `relay1`. ESPHome 2026.10.2 defaults a GPIO switch to `ALWAYS_OFF`. The YAML does not invert pin 26. On every boot and after every restart the Relay switch starts OFF, the coil is de-energised, C–NC is closed, and the load is powered. Losing Wi-Fi or Home Assistant does not change the relay. The logic runs on the device.

### 7.3 Real-time clock battery

The module has a PCF8563 real-time clock on the I²C bus, address `0x51`. The holder is B1, a CR2032 holder. The specification says the battery is not fitted.

While the device is powered, the factory YAML can take the time from Home Assistant. The battery matters only if the clock must keep running through a power cut.

To fit a cell:

1. Power the module off and disconnect the supply.
2. The holder is on the MCU board. Release the latches on both sides and lift the top cover off.
3. Fit a CR2032 cell. Follow the polarity marked on the board.
4. Close the enclosure if you opened it, then power the module on.

### 7.4 Recovery — USB flashing

Use this when the flash has been erased, or when the unit ran other firmware and OTA alone cannot restore the factory image. The factory binary is a full image (bootloader + partition table + app) flashed at offset `0x0`.

1. In **Chrome** or **Edge**, open <https://espressif.github.io/esptool-js/>.
2. Connect a USB-C cable from the MicroPLC to the computer → **Connect** → select **CP2102N USB to UART Bridge Controller**.
3. Choose [`homemaster-microplc-firmware.factory.bin`](https://isystemsautomation.github.io/homemaster-dev/MicroPLC/Firmware/homemaster-microplc-firmware.factory.bin).
4. Set **Flash Address** to `0x0` → **Program**.
5. After reboot, provision Wi-Fi within **15 minutes** — see [3.5 Wi-Fi provisioning and adoption](#35-wi-fi-provisioning-and-adoption).

The OTA app image (`homemaster-microplc-firmware.ota.bin`) remains for managed HTTP updates and does not replace a missing bootloader or partition table.

### 7.5 USB serial driver and port access

The USB-C port uses a Silicon Labs CP2102N USB-to-UART bridge. The manifest names CP2102N-A02-GQFN28R.

- **Windows** — The CP210x driver installs through Windows Update on first connect. The port appears as `COMx`.
- **macOS** — Install the Silicon Labs CP210x VCP driver, then enable its system extension. On macOS 15 / 26, open System Settings → General → Login Items & Extensions → Extensions. On older macOS, use System Settings → Privacy & Security. Log out and back in if asked.
- **Linux** — The `cp210x` driver is in the kernel. Add your user to the `dialout` group, then log out and back in. The port appears as `/dev/ttyUSB0` or similar.

**Bluetooth (BLE Improv):** no driver is needed. Web Bluetooth works in Chrome and Edge on most platforms. On desktop Linux it is off by default. Firefox and iOS do not support Web Bluetooth. Use USB Serial there, or Chrome or Edge on Android.

## Appendix

Reference material. The job is in the sections above.

### A1. Pinout and block diagram

![MicroPLC pinout](https://www.home-master.eu/files/MicroPLC/Images/pinout.svg)

![MicroPLC block diagram](https://www.home-master.eu/files/MicroPLC/Images/block_diagram.svg)

### A2. GPIO map

Pins named in the factory YAML:

| Function | Pin |
|---|---|
| RS-485 TX | GPIO17 |
| RS-485 RX | GPIO16 |
| 1-Wire | GPIO4 |
| Digital input | GPIO36 |
| Button | GPIO39 |
| Relay | GPIO26 |
| Status LED | GPIO25 |
| I²C SDA | GPIO32 |
| I²C SCL | GPIO33 |

The button comment says SW1 pulls GPIO39 to GND, and R23 (10 kΩ) pulls it up to 3V3. GPIO39 has no internal pull resistor.

### A3. I²C addresses

| Device | Address |
|---|---|
| PCF8563 | `0x51` |

The factory YAML sets SDA to GPIO32 and SCL to GPIO33.

### A4. Front panel

The specification lists one front-panel button and six LEDs: one user LED, one status LED, RX, TX, relay and DI. The front photograph labels PWR, TX, RX, O.1 and the USB-C port, and it marks the digital input and the relay. The user button is the square button under the relay LED.

### A5. Entities exposed

| Entity | Type | Description |
|---|---|---|
| ESP Status | Binary sensor | Wi-Fi / API connection status |
| DI #1 | Binary sensor | Digital input on GPIO36 |
| 1-Wire Bus 1 Temperature | Sensor | Dallas temperature on the GPIO4 bus |
| Relay | Switch | Relay on GPIO26; the contact is closed when the relay is de-energised |
| Button | Binary sensor | Front-panel button on GPIO39, active low |
| WiFi Signal | Sensor | RSSI in dBm |
| ESP32 Temperature | Sensor | Internal chip temperature |
| ESP Uptime Human | Text sensor | Uptime |
| ESPHome Version | Text sensor | Running ESPHome version |
| ESP IP Address | Text sensor | Device IP address |
| Firmware Update | Update | Vendor update entity |

### A6. ESPHome compatibility

The factory YAML sets `min_version` to **2026.7.0**. Firmware **1.3.2** is the version in the manifest.

### A7. Files

| Resource | Link |
|---|---|
| Product page | [home-master.eu](https://www.home-master.eu/shop/esp32-microplc-56) |
| Repository | [GitHub](https://github.com/isystemsautomation/homemaster-dev/tree/site/MicroPLC) |
| Firmware YAML | [microplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/site/MicroPLC/Firmware/microplc.yaml) |
| Factory image | [homemaster-microplc-firmware.factory.bin](https://isystemsautomation.github.io/homemaster-dev/MicroPLC/Firmware/homemaster-microplc-firmware.factory.bin) |
| OTA image | [homemaster-microplc-firmware.ota.bin](https://isystemsautomation.github.io/homemaster-dev/MicroPLC/Firmware/homemaster-microplc-firmware.ota.bin) |
| Firmware changelog | [CHANGELOG.md](Firmware/CHANGELOG.md) |
| Schematics | [Schematics/](Schematics/) |

<!-- hm:documents:start -->
| Document | |
|---|---|
| User manual — online | <a href="https://www.home-master.eu/docs/microplc/user-manual" hreflang="en">EN</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-de" hreflang="de">DE</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-fr" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-ro" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-it" hreflang="it">IT</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-es" hreflang="es">ES</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-pl" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/docs/microplc/user-manual-nl" hreflang="nl">NL</a> |
| User manual — PDF | <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual.pdf" hreflang="en">EN</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_de.pdf" hreflang="de">DE</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_fr.pdf" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_ro.pdf" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_it.pdf" hreflang="it">IT</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_es.pdf" hreflang="es">ES</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_pl.pdf" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_UserManual_nl.pdf" hreflang="nl">NL</a> |
| Datasheet — PDF | <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet.pdf" hreflang="en">EN</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_de.pdf" hreflang="de">DE</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_fr.pdf" hreflang="fr">FR</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_ro.pdf" hreflang="ro">RO</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_it.pdf" hreflang="it">IT</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_es.pdf" hreflang="es">ES</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_pl.pdf" hreflang="pl">PL</a> · <a href="https://www.home-master.eu/files/MicroPLC/Manuals/MicroPLC_Datasheet_nl.pdf" hreflang="nl">NL</a> |
| EU Declaration of Conformity — PDF | <a href="https://www.home-master.eu/files/MicroPLC/Manuals/DoC_MicroPLC.pdf" hreflang="en">EN</a> |
| UK PSTI statement — PDF | <a href="https://www.home-master.eu/files/MicroPLC/Manuals/PSTI_MicroPLC.pdf" hreflang="en">EN</a> |
<!-- hm:documents:end -->

### A8. Open source and licensing

HomeMaster is published under more than one licence. The table says which licence covers what.

| What | Licence | Terms |
|---|---|---|
| Hardware design — schematics, PCB layout, BOM | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [about the licence](https://opensource.org/license/cern-ohl-w) |
| Our ESPHome configuration — `microplc.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |
| The compiled firmware images — `homemaster-microplc-firmware.factory.bin`, `homemaster-microplc-firmware.ota.bin` | GPL-3.0 | [`Firmware/LICENSE.esphome-gpl-3.0`](Firmware/LICENSE.esphome-gpl-3.0) · [full text](https://www.gnu.org/licenses/gpl-3.0.en.html) |

#### Why the firmware images are GPL-3.0 and the YAML is not

The images are built with [ESPHome](https://github.com/esphome/esphome). ESPHome's licence splits the project by language. The C++ runtime is GPL-3.0. The Python tooling is MIT.

A compiled image contains GPL-3.0 code, so we distribute it under GPL-3.0. Our own YAML is a separate work. The YAML files in `Firmware/` stay MIT.

**Corresponding source.** The images published here were built with ESPHome `2026.10.2` from the YAML in this folder. ESPHome's own source is at <https://github.com/esphome/esphome>. We hold no private patches to ESPHome. The image is stock ESPHome plus the configuration published beside it.

#### Home Assistant

Home Assistant is licensed under the [Apache License 2.0](https://home-assistant.io/developers/license/). We do not redistribute Home Assistant code. The module talks to Home Assistant over the ESPHome native API.

#### Trademarks

HomeMaster® is a registered European Union trademark of ISYSTEMS AUTOMATION S.R.L., EUTM No. 019082911. ESPHome and Home Assistant are the marks of their respective projects. Naming them describes compatibility. It claims no endorsement.

Firmware release history: [Firmware/CHANGELOG.md](Firmware/CHANGELOG.md)

### A9. Compliance and certifications

The MicroPLC is CE marked. ISYSTEMS AUTOMATION S.R.L. keeps the technical documentation, a signed EU Declaration of Conformity, and a signed UK PSTI statement.

If this list and the datasheet disagree, the signed declaration governs.

#### Applicable EU directives

- **EMC Directive 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Class B emissions), EN 55035:2017 + A11:2020 (immunity). Tested by Idvorsky Laboratories Ltd., Belgrade, Serbia (Job #1648, 20 April 2026).
- **Low Voltage Directive 2014/35/EU** — EN 62368-1:2020 + A11:2020. In-house dielectric and isolation test by ISYSTEMS AUTOMATION S.R.L.
- **RoHS Directive 2011/65/EU** — EN IEC 63000 technical documentation.

The datasheet names RED 2014/53/EU, and it names EN 61000-6-1 and EN 61000-6-3 for EMC. The EMC standards above are the ones this manual already named.

#### Trademark

**HomeMaster®** is a registered European Union trademark of ISYSTEMS AUTOMATION S.R.L., EUTM No. 019082911, registered with EUIPO on 15 January 2025.

### A10. Support

| Channel | Link |
|---|---|
| Official Support | [home-master.eu/support](https://www.home-master.eu/support) |
| YouTube | [youtube.com/@HomeMaster](https://youtube.com/@HomeMaster) |
| Reddit | [reddit.com/r/HomeMaster](https://reddit.com/r/HomeMaster) |
| Instagram | [instagram.com/home_master.eu](https://instagram.com/home_master.eu) |
| Hackster | [hackster.io/homemaster](https://hackster.io/homemaster) |
| GitHub | [isystemsautomation/homemaster-dev](https://github.com/isystemsautomation/homemaster-dev) |

### A11. Terminal position tables

Every terminal, with its position, group and function. The picture is in [4.1 Terminal map](#41-terminal-map).

**Top row** (24Vdc | DI 24Vdc | RELAY)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | +V | POWER | 24 V DC input |
| 2 | 0V | POWER | 24 V DC return |
| 3 | I.1 | DI1 | DI1 input |
| 4 | GND | DI1 | DI1 return |
| 5 | C | RELAY | Relay common |
| 6 | NC | RELAY | Relay normally closed |

**Bottom row** (RS-485 | BUS)

| Pos | Label | Group | Function |
|-----|-------|-------|----------|
| 1 | COM | RS485 | RS-485 signal reference |
| 2 | B | RS485 | RS-485 data - |
| 3 | A | RS485 | RS-485 data + |
| 4 | +5V | BUS | 1-Wire sensor supply |
| 5 | D | BUS | 1-Wire data |
| 6 | Gnd | BUS | 1-Wire ground |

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
