# Changelog — HomeMaster OpenTherm Gateway

Firmware release history. OTA binaries and `manifest.json` live in this folder.

### v1.3.0 — current

- Project version bumped to **1.3.0**.
- Heating schedule on the device: weekday and weekend comfort windows. Inside the window the flow follows the weather curve, or **Fixed Flow Setpoint** when compensation is off or no outside temperature is available. Outside the window the flow is **Eco Flow Setpoint** and central heating stays enabled. **Heating Automatic** off leaves **Boiler CH Setpoint** and **Boiler CH Enable** under manual control.
- Weather compensation from an outside temperature. Default source order: boiler OpenTherm, then 1-Wire (D2, then D1), then a value written from Home Assistant. The Home Assistant value expires after 30 minutes. **Boiler Outside Temperature** is shown by default.
- D1 can be an external dry contact (**D1 External Contact**). A closed contact disables central heating and domestic hot water on the device, including at boot and with no Wi-Fi. D2 is unchanged. The contact state is filtered by 5 seconds.
- Clock: Home Assistant supplies the UTC time while connected; SNTP otherwise. The time zone is **UTC Offset** and **Summer Time** on the device. Home Assistant does not replace the zone, because the Home Assistant time platform has its own timezone set. Factory default is UTC+1 with the Europe daylight-saving rule.

### v1.2.0

- Project version bumped to **1.2.0**.
- Removed the Wi-Fi fallback access point (`wifi.ap` / SSID `HomeMaster OT Fallback`) and `captive_portal:` for RED Art. 3(3)(d) / EN 18031-1.

### v1.1.0


- EN 18031-1 / RED Art. 3(3)(d): require ESPHome ≥ **2026.7.0**; enable `api.encryption` **without** a baked-in key (per-device key set at adoption) and add `provisioning:` (**15 min** window after power-on; power-cycle to reopen).
- Project version bumped from 1.0.7 to 1.1.0 (OTA downgrade protection uses this value).
- **LED:** until Home Assistant connects with the encryption key there is no API client, so status LED **U.2 slow-blinks** from boot until adoption (expected; not a fault). On 1.0.7 the unencrypted API usually cleared the LED sooner.

### v1.0.7 — documentation update

- **Documentation:** trademark attribution added; version sync.

## v1.0.7 — 2026-06-08

- Added `id:` to all named entities to satisfy the "Made for ESPHome"
  requirement that every entity/component must have an id:
  - text_sensor, platform: version  ("ESPHome Version")      → id: esphome_version
  - text_sensor, platform: wifi_info → ip_address ("ESP IP Address") → id: esp_ip_address
- Updated device documentation wording in index.md per maintainer review.
- Firmware recompiled with ESPHome 2026.5.3; new OTA binary published.

### v1.0.6 — documentation update

- **Safety:** Added relay output use-restriction warning to comply with the Basic-insulation rating between mains primary (L/N) and relay output (C, NC) tracks on the Relay board, REV1.0. Update (DoC-OTGW-R1-V1.3, 07.12.2026): there is no REV2. The L/N ↔ relay PCB slots were enlarged from serial OTGW-R1-2627 onwards (hardware V1.0); those units are Reinforced. The restriction applies only to serials OTGW-R1-2618-xxxx.

### v1.0.6

- Initial public firmware release for OTGW-R1 hardware V1.0.
