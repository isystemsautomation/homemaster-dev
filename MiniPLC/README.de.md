<a href="https://devices.esphome.io/devices/homemaster-miniplc/"><img src="https://media.esphome.io/made-for-esphome/made-for-esphome-black-on-white.svg" alt="Made for ESPHome" height="28"></a>

# MiniPLC — ESP32-Steuerung für die DIN-Schiene mit eigenen Ein- und Ausgängen

Die MiniPLC ist die größte HomeMaster-Steuerung. Auf der Platine: Relais, Digitaleingänge, Analogeingänge 0–10 V und ein Analogausgang, RTD-Eingänge und 1-Wire-Eingänge. Sie ist außerdem RS-485-Modbus-RTU-Master für die HomeMaster-Erweiterungsmodule. ESPHome ist vorinstalliert. Die Steuerung führt die Logik aus. Home Assistant zeigt die Dashboards und speichert den Verlauf.

Diese Seite ist eine Übersetzung. Wo sie und die englische `README.md` auseinandergehen, gilt das Englische.

![Gerät](https://config.home-master.eu/MiniPLC/Images/MiniPLC.png)

**Art.-Nr.:** MiniPLC-R1 · **Hardwareversion:** V1.0 · **Hersteller:** ISYSTEMS AUTOMATION S.R.L.

**Document:** UM-MiniPLC Rev. E · 2026-12-18

Lesen Sie die Abschnitte in dieser Reihenfolge: [was sie ist](#1-was-sie-ist) · [bevor Sie verdrahten](#2-bevor-sie-verdrahten) · [montieren und in Betrieb nehmen](#3-montieren-und-in-betrieb-nehmen) · [Verdrahtung](#4-verdrahtung) · [Module auf den Bus setzen](#5-module-auf-den-bus-setzen). Die Abschnitte danach erklären, wie Sie ändern, was die Steuerung tut. Der [Anhang](#anhang) ist Nachschlagewerk.

## 1. Was sie ist

Die Tabelle unten nennt alles, was das Modul kann. Der RS-485-Master
ist nicht galvanisch getrennt. Das zählt, wenn der Bus den
Schaltschrank verlässt. [4.8 RS-485](#48-rs-485) erklärt, was Sie dann tun.

### 1.1 Technische Daten


<!-- hm:specs:start -->
| Angabe | Wert |
|---|---|
| Mikrocontroller | ESP32-WROOM-32U-N16 (zwei Kerne) |
| Speicher | 16 MB Flash auf dem Modul; microSD-Steckplatz (SPI, geschaltete Schiene 3,3 V), von der Werksfirmware nicht genutzt |
| Versorgung | 24 V DC Nennwert oder 85–265 V AC, 47–63 Hz (L / N) |
| Leistungsaufnahme | 150 mA @ 24 V DC (≈ 3,6 W), gemessen |
| RTC | RTC (PCF8563); Halter für die Pufferbatterie, Batterie nicht eingesetzt |
| Dokumentrevision | DS-MiniPLC Rev. D · 2026-12-18 · Hardware V1.0 |
| Digitaleingänge | 4 × diskrete Eingänge 24 V DC (DIx + GNDx), Schluss eines potentialfreien Kontakts (Eingangsempfänger ISO1212 mit den Merkmalen IEC 61131-2 Typ 3; der Kanal ist von der Steuerung getrennt, die Schleife wird aber von der eigenen Schiene +24VDC_FUSED des Moduls gespeist, deshalb gibt es keine galvanische Trennung zwischen Feld und Modul); PTC-Sicherung je Kanal, TVS-Überspannungsschutz und EMI-Filter |
| Relaisausgänge | 6 × SPDT (NO / C / NC); 3 A @ 250 VAC je Kontakt (Modulgrenze) |
| Analogeingänge | 4 × 0–10 V, 16 Bit (ADS1115) |
| Analogausgänge | 1 × 0–10 V, 12 Bit (MCP4725) |
| Temperatureingänge | 2 × RTD (PT100/PT1000 über MAX31865), 2 × 1-Wire (DS18B20-kompatibel) |
| Anzeige | 128 × 64 OLED (SH1106) |
| Bedienung | 4 Tasten, 16 LEDs: PWR ×1, Benutzer ×3 (U.1–U.3; U.3 ist als Vorgabe die Status-LED, neu zuweisbar), RX/TX ×2, DI ×4, Relais ×6 |
| RS-485 | nicht getrenntes RS-485 (MAX485; der Transceiver teilt die Logikmasse); Halbduplex Modbus RTU, nicht galvanisch getrennt |
| Wi-Fi | Wi-Fi (ESP32), externe Antenne an SMA; Antenne im Lieferumfang |
| Ethernet | LAN8720 PHY und RJ45 auf jedem Gerät bestückt; in der Werksfirmware nicht eingeschaltet |
| USB | USB-C (ESD-geschützt, CC-Erkennung, Daten zum ESP32) |
| Betriebstemperatur | 0 °C bis +40 °C |
| Lagertemperatur | −10 °C bis +55 °C |
| Relative Luftfeuchte | 0–90 % RH, nicht kondensierend |
| Schutzart | IP20 (nur im Schaltschrank) |
| Einbau | Nur Schaltschrank innen; nicht für den Einbau im Freien oder an ungeschützter Stelle |
| Maximale Höhe | 2000 m |
| Verschmutzungsgrad | 2 |
| Abmessungen | 158 × 90,6 × 67,3 mm (L × W × H) |
| DIN-Breite | 9 Module (≈ 158 mm) |
| Montage | DIN-Schiene 35 mm |
| Gehäuse | Industriegehäuse PC/ABS |
| Klemmenart | Feste Schraubklemmen auf der Leiterplatte (DB129V-5.08 / DB129R-5.08), Raster 5,08 mm |
| Leiterquerschnitt | 0,5–2,5 mm² (AWG 20–14) |
| Anzugsdrehmoment | 0,5 Nm |
| Nettogewicht | 515 g |
| Bruttogewicht | 651 g |
| Packmaß | 230 × 140 × 87 mm (L × W × H) |
<!-- hm:specs:end -->

![Maßzeichnung](https://config.home-master.eu/MiniPLC/Images/dimension.png)

*Maßzeichnung: Vorder- und Seitenansicht, Maße in mm*

## 2. Bevor Sie verdrahten


> ⚠️ **Sicherheit — vor dem Einbau lesen:**
> - **Die Klemmen L / N führen gefährliche Netzspannung.** Nur Fachpersonal darf dieses Modul einbauen.
> - **Verwenden Sie nur EINEN Versorgungseingang zur Zeit:** 24 V DC an V+/0V, **oder** 85–265 V AC an L/N. Schließen Sie nie beide zugleich an.
> - **Trennen Sie jede Versorgung, bevor Sie die Verdrahtung ändern.**
> - Relaisausgänge sind **nicht intern abgesichert**. Schützen Sie jeden Kanal mit einer externen Sicherung oder einem Leitungsschutzschalter, nicht mehr als **3 A je Kanal**.
> - Teilen sich mehrere Kanäle einen Leitungsschutzschalter, addieren Sie die Kanalströme **nicht**, um ihn zu bemessen. Der gemeinsame Schalter muss jeden Kanal für sich schützen. **3 A** bleibt die Grenze.
> - Schalten Sie Lasten über 3 A über ein externes Schütz. Tun Sie dasselbe bei induktiven Lasten und bei Lasten mit hohem Einschaltstrom. Das MiniPLC-Relais führt dann nur das Steuersignal.
>
> ⚠️ **Schließen Sie Kondensatormotoren NICHT direkt an die Relaisausgänge an.** Das
> gilt für Rollläden, Jalousien, Markisen und die Rohrmotoren an Toren
> und Garagentoren.
>
> Der Grund ist dieser. Jeder Relaiskontakt trägt einen Varistor für 275 V, der
> Lichtbögen unterdrückt. Läuft der Motor in eine Richtung, hebt sein
> Phasenschieberkondensator die Spannung am offenen Kontakt der anderen Richtung
> über 330 V. Der Varistor leitet dann dauernd und brennt in Sekunden durch. Das
> geschieht bei jedem Motorstrom.
>
> Steuern Sie einen solchen Motor über ein Koppelrelais oder ein Schütz. Dessen Kontakte
> müssen für **400 V oder mehr** bemessen sein. Es darf **kein RC-Glied und keinen Varistor
> über den Kontakten** haben. Das MiniPLC-Relais schaltet dann nur die Spule dieses
> Koppelrelais.
>
> Befolgen Sie außerdem die Regeln des Motorherstellers: verwenden Sie dieselbe Phase für AUF und
> AB, schalten Sie AUF und AB nie zugleich ein, und wechseln Sie die Richtung nur
> über AUS, mit einer Pause von mindestens 0,5 s.
>
> - Bauen Sie das Modul nur in einen geschlossenen Schaltschrank ein. Schützen Sie alle Klemmen vor zufälliger Berührung.
> - Der **Eingang 24 V DC** ist SELV (Schutzkleinspannung).
> - Befolgen Sie die örtlichen Errichtungsvorschriften.

## 3. Montieren und in Betrieb nehmen
### 3.1 Was Sie brauchen

**Im Karton:** das Modul und die externe Wi-Fi-Antenne mit ihrem SMA-Stecker.
Sonst nichts. Es liegt kein Netzteil bei, keine DIN-Schiene und keine Zelle
im RTC-Halter — siehe [7.3 Batterie der Echtzeituhr](#73-batterie-der-echtzeituhr).
Alles in der Liste unten stellen Sie selbst.

- Eine DIN-Schiene 35 mm in einem geschlossenen, belüfteten Schaltschrank.
- Eine Versorgung: ein SELV-Netzteil 24 V DC, **oder** eine Netzzuleitung über einen Leitungsschutzschalter. Nie beides zugleich.
- Einen Rechner mit Chrome oder Edge für die Wi-Fi-Einrichtung, und ein USB-C-Kabel, wenn Sie über die serielle Schnittstelle einrichten.
- Home Assistant im selben Subnetz, mit installiertem ESPHome.

- Gerät und Home Assistant müssen im **selben Subnetz** sein.
- Die automatische Erkennung braucht **mDNS** im Netz. In einem VLAN setzen Sie einen mDNS-Repeater, oder Sie geben dem Gerät in seinem ESPHome-YAML eine feste IP.
- Die ESPHome-API nutzt **TCP-Port 6053**. Stellen Sie sicher, dass keine Firewall zwischen Gerät und Home Assistant diesen Port sperrt.
- Verwaltete OTA-Updates brauchen, dass das Gerät GitHub Pages über **HTTPS (Port 443)** erreicht.

### 3.2 Montage auf der DIN-Schiene


- Montieren Sie auf einer DIN-Schiene 35 mm. Das Gerät belegt 9 DIN-Module (Breite ≈ 158 mm).
- Bauen Sie es nur in einen belüfteten Schaltschrank ein.
- Der Schrank muss eine Schutzfrontplatte haben, die jede Klemme abdeckt, und eine Schutztür, die schließt.
- Nicht geeignet für den Einbau im Freien oder an ungeschützter Stelle.

### 3.3 Gehäuse öffnen


Rasten an beiden Seiten halten die weiße obere Abdeckung. Lösen Sie sie und heben Sie die Abdeckung ab. So erreichen Sie die Platine: den RTC-Batteriehalter, die RTD-Steckbrücken und den microSD-Steckplatz.

### 3.4 Versorgung


> ⚠️ **Wichtig:** Verwenden Sie genau **EINEN** Versorgungseingang zur Zeit. Schließen Sie V+/0V und L/N nie zugleich an.

| Eingang | Klemmen | Bereich |
|---|---|---|
| 24 V DC | V+ / 0V | 24 V DC nominal |
| Wechselstromnetz | L / N | 85–265 V AC, 47–63 Hz |

![Versorgungseingang](https://config.home-master.eu/MiniPLC/Images/wiring_power.png)

*24 V DC an V+ und 0V, oder 85–265 V AC an L und N. Schließen Sie nur eine Versorgung an.*

Typischer Betriebsstrom: 150 mA @ 24 V DC (≈ 3,6 W), gemessen.
Vorgeschalteter Schutz: externe Sicherung T0.5 A oder Leitungsschutzschalter 0,5 A an V+.

- Interne Servicesicherung: **1,0 A** (eingelötet).
- Der AC-Eingang läuft über ein getrenntes AC/DC-Netzteil (MYRRA 47156), das die interne 24-V-Schiene erzeugt. Dieses Modul ist bemessen mit 24 V, 220 mA, 5 W, 79 % Wirkungsgrad bei Ta +50 °C.


Der Eingang 24 V DC ist SELV. Die Netzklemmen L und N sind es nicht. Siehe
[2. Bevor Sie verdrahten](#2-bevor-sie-verdrahten).

### 3.5 Wi-Fi-Einrichtung und Übernahme


Ab Firmware **1.1.0** hat das Werksabbild eine verschlüsselte native API und ein
zeitlich begrenztes Einrichtungsfenster (EN 18031-1 / RED Art. 3(3)(d)). Die Inbetriebnahme hat
zwei Stufen. Zuerst bringen Sie das Gerät ins Netz. Dann übernehmen Sie es. Dabei
erhält dieses Gerät seinen eigenen API-Schlüssel.

Das veröffentlichte Werksabbild trägt keinen Schlüssel. Das Abbild ist für jedes
Gerät gleich und jeder kann es laden. Ein Schlüssel darin wäre öffentlich.

#### 1. Wi-Fi-Einrichtung

Richten Sie über **Bluetooth (BLE)** oder über **USB-C (Serial)** ein. Nehmen Sie, was
leichter ist. BLE passt zu einem Modul, das schon im Schaltschrank sitzt.

1. Schalten Sie das Gerät ein.
2. Öffnen Sie <https://improv-wifi.com> in Chrome oder Edge, am Rechner oder am Telefon.
3. Klicken Sie **Connect device** und wählen Sie **Bluetooth LE** oder **USB Serial**.
4. Geben Sie SSID und Passwort Ihres Wi-Fi ein und drücken Sie **Connect**.
5. Warten Sie einige Sekunden — das Gerät tritt Ihrem Wi-Fi bei.

> **Bekanntes Problem (Nov 2026):** über USB Serial öffnet improv-wifi.com manchmal den Wi-Fi-Dialog nicht. Das ist ein Fehler im Improv-SDK der Seite, nicht im Gerät. Wenn das geschieht, verwenden Sie stattdessen https://web.esphome.io in Chrome oder Edge: Gerät mit USB-C-Kabel verbinden → **Connect** → „CP2102N USB to UART Bridge Controller“ wählen → **Configure Wi-Fi**. Klicken Sie nicht auf Install.

ℹ️ Die BLE-Improv-Einrichtung bleibt offen (`authorizer: none`), bis das Gerät zum ersten Mal mit Wi-Fi verbunden ist. Richten Sie das Gerät deshalb an einem privaten Ort ein, und lassen Sie ein nicht eingerichtetes Gerät nicht eingeschaltet in BLE-Reichweite von Geräten, denen Sie nicht vertrauen.

Ändern sich die Wi-Fi-Zugangsdaten später, schalten Sie das Gerät aus und wieder ein, um
das Fenster von 15 Minuten erneut zu öffnen, und richten Sie es neu ein.

#### 2. Einrichtungsfenster (15 Minuten)

Nach dem Einschalten nimmt das Gerät **15 Minuten** lang die erste Konfiguration an. Wenn das
Fenster schließt:

- neue Clients der nativen API werden abgewiesen
- BLE Improv nimmt keine Zugangsdaten mehr an

**Schalten Sie das Gerät aus und wieder ein**, um das Fenster für weitere 15 Minuten zu öffnen. Die serielle
Einrichtung über USB arbeitet in beiden Fällen weiter, weil sie physischen
Zugang zum Gerät braucht. Die eine Ausnahme ist, wenn die RTD-Sensoren
GPIO1 und GPIO3 belegt haben — siehe [RTD-Eingänge in YAML einschalten](#65-rtd-eingänge-einschalten).

#### 3. Übernehmen

Das Gerät erscheint im ESPHome Device Builder als `homemaster-miniplc-<mac>`,
mit `homemaster.miniplc 1.2.0`. Drücken Sie **Take control**, um die volle
Konfiguration in Ihr Dashboard zu holen. Dieser Schritt erzeugt den **API-Schlüssel**
und das **OTA-Passwort** für dieses Gerät.

#### 4. Schlüssel speichern

Jedes Gerät erhält bei der Inbetriebnahme seinen eigenen Schlüssel. Speichern Sie ihn. Sie brauchen ihn, wenn
Sie das Gerät in eine andere Home-Assistant-Instanz bringen, oder wenn Sie das
Gerät entfernen und erneut hinzufügen. Sie können ihn später unter **Device info → Show
encryption key** lesen.

### 3.6 Prüfen


Wenn das Gerät versorgt und übernommen ist, prüfen Sie, dass alles Folgende zutrifft:

- **PWR** leuchtet dauernd.
- **U.3** ist aus. Langsames Blinken heißt, eine Warnung ist aktiv. Meist hat sich noch kein API-Client verbunden.
- Das Gerät steht in Home Assistant unter Einstellungen → Geräte & Dienste → ESPHome.
- Jede **DI**-LED folgt ihrem Eingang, wenn Sie den Kontakt schließen.
- Jede **R**-LED folgt ihrem Relais, wenn Sie die Schalt-Entität in Home Assistant umschalten.
- **RX** und **TX** blinken, sobald Erweiterungsmodule auf dem RS-485-Bus abgefragt werden.

Die Uhr auf der Anzeige wird jede Sekunde aktualisiert. Das ist das erste Zeichen, dass
das Gerät läuft.

Entitäten erscheinen in Home Assistant, sobald die API verbunden ist. Die ausgelieferte
Konfiguration fragt die Analogeingänge alle 60 Sekunden ab. Ein Kanal kann deshalb
bis zu einer Minute nach dem Einschalten *unknown* zeigen. Dann ist nichts falsch.

**Die RTD- und 1-Wire-Sensoren sind in der ausgelieferten Konfiguration gar nicht enthalten.** Für sie
erscheinen keine Werte, bis Sie sie selbst einschalten; siehe
[6.3 Was schon konfiguriert ist](#63-was-schon-konfiguriert-ist).

Die Prüfung auf Firmware-Updates des Herstellers läuft 10 Sekunden nach dem Netzstart.
Um einen Sensor schneller abzufragen, verkürzen Sie sein `update_interval`.

Fehlt eines davon, gehen Sie zu [7.1 Häufige Fehler](#71-häufige-fehler).

## 4. Verdrahtung

Dieser Abschnitt nimmt einen Kanal nach dem anderen. Jeder Abbildung folgen die Regeln, die die Abbildung nicht zeigt, und das Kabel, das der Kanal braucht. Die Klemmennummern sind die Positionen, die auf dem Gehäuse stehen.

### 4.1 Klemmenplan


- Klemmenart: feste Schraubklemmen auf der Leiterplatte (DB129V-5.08 / DB129R-5.08), Raster 5,08 mm — nicht steckbar.
- Leiterquerschnitt: 0,5–2,5 mm² (AWG 20–14), massiv oder feindrähtig, Kupfer, innerhalb der Bemessung der Klemme.
- Verwenden Sie Aderendhülsen bei feindrähtigem Leiter. Anzugsdrehmoment: 0,5 Nm.
- Schützen Sie jede Anschlussklemme gegen zufällige Berührung. Verwenden Sie eine isolierende Frontplatte, einen Kabelkanal oder eine Klemmenabdeckung. **Spannungsführende Klemmen dürfen nie offen bleiben.**

![Klemmenplan](https://config.home-master.eu/MiniPLC/Images/terminal_map.png)

*Beide Klemmenreihen mit Positionsnummern. Rot markiert das Netz, Blau markiert SELV,
Grau markiert Rückleiter und Bezüge.*

Jede Klemme mit ihrer Positionsnummer steht in [A13. Klemmenpositionstabellen](#a13-klemmenpositionstabellen).

### 4.2 Digitaleingänge


![Digitaleingänge](https://config.home-master.eu/MiniPLC/Images/wiring_di.png)

*Ein potentialfreier Kontakt je Eingang, oder mehrere Eingänge mit gemeinsamem Rückleiter zum Modul.*

Der ISO1212 setzt die Schaltschwellen, mit dem bestückten 1 kΩ R_THR auf dieser Platine: logisch 0 unter **8,7 V DC**, undefiniert zwischen **8,7 und 10,95 V DC**, logisch 1 über **10,95 V DC**. Das ist das Band IEC 61131-2 Typ 3. Die Eingänge liefern Strom. Verwenden Sie sie nicht, um etwas zu versorgen.

### 4.3 Relaisausgänge


> ⚠️ **Keine interne Sicherung.** Schützen Sie jeden Kanal mit einer externen Sicherung oder
> einem Leitungsschutzschalter von **3 A oder weniger**. Bemessen Sie ein gemeinsames Gerät ebenfalls auf 3 A: es muss
> jeden Kanal schützen, sein Nennwert ist also nicht die Summe der Kanäle.
> Lasten über 3 A, induktive Lasten und Lasten mit hohem Einschaltstrom gehen über ein
> externes Schütz, und das Relais steuert dessen Spule. Für Kondensatormotoren und
> die vollen Regeln siehe [2. Bevor Sie verdrahten](#2-bevor-sie-verdrahten).

![Relaisausgänge](https://config.home-master.eu/MiniPLC/Images/wiring_relay.png)

*Eine Last bis 3 A am Kontakt, oder eine Schützspule, wenn die Last größer oder induktiv ist.*

Bei induktiven Lasten und DC-Lasten setzen Sie eine Bedämpfung: ein RC-Glied, einen MOV oder eine Freilaufdiode.

Ein Metalloxid-Varistor 275 V rms sitzt über jedem Kontaktpaar. Deshalb darf ein Kondensatormotor nie direkt an ein Relais — siehe [2. Bevor Sie verdrahten](#2-bevor-sie-verdrahten).

### 4.4 Analogeingänge, 0–10 V


![Analogeingänge](https://config.home-master.eu/MiniPLC/Images/wiring_ai.png)

*Ein Sensor 0–10 V, oder mehrere Sensoren, die sich das eine GND teilen.*

- Bezug: verbinden Sie Sensor-0 V mit AI GND.
- Verwenden Sie ein verdrilltes Paar je Kanal: Signal und GND.
- Leiter: 0,5–2,5 mm², Kupfer feindrähtig. Das ist der Bereich, den die Klemme annimmt.
- Schirmung: Gesamtschirm im Schaltschrank; einzeln geschirmte Paare in Anlagen mit hoher EMV-Störung.
- Legen Sie den Schirm nur am PLC-Ende auf — siehe [4.9 Kabelführung und Schirme](#49-kabelführung-und-schirme).
- Halten Sie AI-Leitungen fern von Relaisausgängen, Netz und Motorleitungen.

### 4.5 Analogausgang, 0–10 V


![Analogausgang](https://config.home-master.eu/MiniPLC/Images/wiring_ao.png)

*Ausgang 0–10 V an einen Antrieb oder Stellantrieb, AO und GND als ein Paar.*

- Verwenden Sie ein verdrilltes Paar (AO + AO GND) bei langen Wegen.
- Halten Sie AO-Leitungen fern von Leistungsschalten und Motorleitungen.

### 4.6 RTD-Eingänge


![RTD-Eingänge](https://config.home-master.eu/MiniPLC/Images/wiring_rtd.png)

*PT100 oder PT1000 in 2-, 3- und 4-Leiter an einem Kanal.*

Sensortyp (PT100 oder PT1000) und Anschlussart (2/3/4-Leiter) wählen die Steckbrücken J-RTD/1 und J-RTD/2 auf der Platine — siehe [A14. RTD-Steckbrücken](#a14-rtd-steckbrücken).



| Eingang | Sensor | Messbereich |
|---|---|---|
| RTD #1, RTD #2 | PT100 / PT1000 (MAX31865) | −200 … +850 °C (Sensorbereich) |

MAX31865-Eingang. ADC mit 15 bit. Nominelle Auflösung 0,03125 °C. Gesamtgenauigkeit nicht schlechter als 0,5 °C (0,05 % vom Endwert) über die Betriebsbedingungen. Wandlungszeit bis 21 ms. Eingangsschutz ±45 V. Der Baustein erkennt drei Fehler: offenen Sensor, kurzgeschlossenen Sensor und Spannung außerhalb des Bereichs.



- Aufbau: geschirmt mehradrig für 2- und 3-Leiter; ein geschirmtes Paar je Leiterpaar für 4-Leiter.
- Leiter: 0,5–2,5 mm², Kupfer feindrähtig. Das ist der Bereich, den die Klemme annimmt.
- Im 2-Leiter-Betrieb addiert sich der Leitungswiderstand zur Messung: halten Sie den Weg kurz, oder verwenden Sie 3- oder 4-Leiter.
- Schirmung: Gesamtschirm; einzeln geschirmte Paare, wo die Genauigkeit zählt.

### 4.7 1-Wire-Sensoren


![1-Wire-Bus](https://config.home-master.eu/MiniPLC/Images/wiring_1wire.png)

*DS18B20-Sensoren in Daisy-Chain an einem Bus, mit Stichen von 0,5 m oder weniger.*

> ⚠️ **Ein Sensor je Bus als Vorgabe.** Die ausgelieferte Konfiguration legt keine Sensoradressen fest. Bei mehreren Sensoren am selben 1-Wire-Bus liest ESPHome den ersten Sensor, den es findet — die Zuordnung ist über Neustarts nicht bestimmt. Für mehrere Sensoren je Bus setzen Sie ausdrückliche `address:`-Werte in YAML (sichtbar in den ESPHome-Logs beim Start).



- Messbereich: −55 … +125 °C, ±0,5 °C zwischen −10 und +85 °C (Datenblatt DS18B20).
- Aufbau: geschirmt 3-adrig (+5 V / DATA / GND).
- Leiter: 0,5–2,5 mm², Kupfer feindrähtig. Das ist der Bereich, den die Klemme annimmt.
- Hohe EMV-Störung oder lange Wege: geschirmte Paare mit Gesamtschirm.
- Topologie: **nur Daisy-Chain (Bus)** — Sternverdrahtung wird nicht unterstützt.
- Halten Sie Sensorstiche ≤ **0,5 m**.
- Maximale gesamte Buslänge: **100 m** (DS18B20 mit externer Versorgung).
- Empfohlene Höchstzahl Sensoren je Bus: **10**.

### 4.8 RS-485



<!-- hm:rs485-order:begin -->
> **Die Klemmenreihenfolge ist in der HomeMaster-Reihe nicht gleich.**
> Lesen Sie immer den Aufdruck — verdrahten Sie nicht aus Gewohnheit von einem anderen Modul.
> An diesem Modul ist die Reihenfolge **COM-B-A**.
> A und B zu tauschen beschädigt nichts, aber der Teilnehmer spricht dann nicht.
> COM ist an jedem Teilnehmer Pflicht.
<!-- hm:rs485-order:end -->
Alle HomeMaster-Steuerungen und Module teilen dieselbe RS-485-Eingangsstufe.

| Punkt | Wert |
|---|---|
| Transceiver | MAX485CSA+T, Halbduplex |
| Galvanische Trennung | **Keine** — der Transceiver teilt die Logikmasse des Geräts |
| Gleichtaktbereich | −7 V … +12 V bezogen auf die eigene Masse des Geräts (Grenze des MAX485) |
| Klemmen | A / B / COM |
| Überspannungsschutz | 3 × SMAJ6.8CA TVS (A–COM, B–COM, A–B) |
| Überstrom | 2 × rückstellbare PTC, 1,5 A Haltestrom, in Reihe mit A und B |
| EMV-Filter | Gleichtaktdrossel auf dem Paar A/B; COM bezogen über 1 MΩ ∥ 4,7 nF |
| Ruhezustand | Fail-safe-Vorspannung auf der Platine — setzen Sie keine externen Vorspannungswiderstände |
| Abschluss | 120 Ω nur an den zwei physischen Enden des Busses |

**Regeln für die Busverdrahtung — gelten für jedes Gerät am Bus:**

- Ein verdrilltes Paar für A/B, Wellenwiderstand 120 Ω.
- Führen Sie **COM** zu jedem Teilnehmer. Pflicht, nicht optional: die Anschlüsse sind nicht getrennt, und COM begrenzt die Gleichtaktspannung, die die Transceiver sehen.
- Bevorzugen Sie ein Netzteil für den ganzen Bus, sternförmig verteilt. Bei getrennten Netzteilen verbinden Sie zusätzlich die 0-V-Bezüge an einem einzigen Punkt.
- Legen Sie den Kabelschirm nur an einem Ende auf die PE des Schranks. Legen Sie einen Schirm nie auf A, B oder COM.
- Setzen Sie einen externen galvanischen RS-485-Trenner überall dort, wo der Bus in eine andere elektrische Anlage mit eigenem Erdungsbezug übergeht. Ein Versorgungs- oder Abrechnungszähler, ein anderes Gebäude und das PE-System eines anderen Schranks sind solche Grenzen. Die Bauteile auf der Platine geben Schutz gegen Transienten, keine Trennung. Eine dauerhafte Differenz des Erdpotentials überstehen sie nicht.

![RS-485-Bus](https://config.home-master.eu/MiniPLC/Images/wiring_rs485.png)

*Modbus RTU auf einem verdrillten Paar plus COM, mit 120 Ω nur an den zwei Enden des Busses.*



**Kabelanforderung:**

- Leiter: 0,5 mm² oder größer, Kupfer feindrähtig.
- Schirmung: Gesamtschirm in Schaltschränken; einzeln geschirmte Paare plus Gesamtschirm in Anlagen mit hoher EMV-Störung.
- Das Kabel muss EN 50290-2-23 oder einer gleichwertigen Datenkabelnorm entsprechen.

### 4.9 Kabelführung und Schirme

Das gilt für jeden Kanal mit kleinem Signal oben.



- Führen Sie Signalkabel mit kleinem Pegel (Analog / RTD / 1-Wire / RS-485) getrennt von Netz, Relaisausgängen, Schützen, Motorleitungen von Frequenzumrichtern und Leistungsleitungen.
- Ist das Kreuzen von Leistungsleitungen unvermeidbar, kreuzen Sie im Winkel von **90°**.
- Halten Sie Kabelwege so kurz wie praktikabel und vermeiden Sie parallele Führung mit Leitern hohen Stroms.



- Vorgabe: Kabelschirme nur am PLC-Ende auf die **PE/EMV-Erde des Schranks** legen (einseitige Auflage).
- Verbinden Sie Schirme nicht mit Signalklemmen (AI / AO / RTD / 1-Wire / RS-485 A/B/COM).
- Liegen beide Enden in Schränken mit Potentialausgleich, ist die Auflage an beiden Enden mit geeigneten 360°-Schellen zulässig.

## 5. Module auf den Bus setzen


Das ist die Hauptaufgabe der MiniPLC: sie ist der Modbus-RTU-**Master** für die
Erweiterungsreihe. Der Bus ist in der ausgelieferten Firmware schon als `uart_modbus` verdrahtet; was
Sie ergänzen, ist ein Block `modbus:` und ein Paket je Modul.

### Busparameter

| Parameter | Wert |
|---|---|
| Baudrate | 19200 |
| Datenbits | 8 |
| Parität | Keine |
| Stoppbits | 1 |
| Klemmen | A / B / COM — die Reihenfolge an diesem Modul ist **COM-B-A** |
| Abschluss | 120 Ω nur an den zwei physischen Enden des Busses |

Jedes Modul am Bus muss dieselben Parameter verwenden. Die Verdrahtungsregeln stehen in
[RS-485 / Modbus RTU](#48-rs-485).

### Ablauf

1. **Setzen Sie die Adresse des Moduls.** Erweiterungsmodule tragen eine WebConfig-Seite; setzen Sie dort eine
   eindeutige Modbus-Adresse, bevor Sie das Modul auf den Bus setzen. Zwei Module
   mit derselben Adresse antworten nicht beide.
2. **Verdrahten Sie A, B und COM** zum Modul, und beachten Sie den Aufdruck auf jeder Platine —
   die Klemmenreihenfolge ist in der Reihe nicht gleich.
3. **Setzen Sie 120 Ω** an den zwei Enden des Busses, und nirgends sonst.
4. **Schalten Sie ein** und prüfen Sie das ESPHome-Log. Ein Modul, das antwortet, erscheint im
   Verkehr `[modbus]`; eines, das nicht antwortet, meldet einen Timeout.
5. **Holen Sie das Paket des Moduls** in Ihr YAML, wie unten, und installieren Sie.

### Durchgerechnetes Beispiel — ein DIO-430-R1 an Adresse 4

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

Für ein zweites Modul verdoppeln Sie den Block `dio1:` als `dio2:` mit eigener
`dio_id`, eigenem `dio_prefix` und eigener `dio_address`. Die README jedes Moduls trägt
seinen Paketpfad, seine Registerkarte und ein Beispiel für die Zuordnung von Hand, wenn Sie
die Entitäten lieber selbst schreiben.

> ⚠️ **Setzen Sie `turnaround_time` und `send_wait_time` ausdrücklich.** ESPHome
> **2026.7.0** hat die Vorgaben des Modbus-Clients auf 600 ms und 2000 ms angehoben. Bei diesen
> Werten trägt der Bus etwa **1,5 Transaktionen je Sekunde**, unabhängig von der Baudrate,
> weil die Steuerung nach jeder Antwort 600 ms schweigt. Zwei
> Module an einem Bus werden träge; bei drei oder mehr kann ein Modul ganz aus der
> Abfrage fallen — ohne Timeout und ohne CRC-Fehler im Log. Die MiniPLC
> verlangt ESPHome 2026.7.0 oder neuer, das gilt also für jede Anlage. Die
> zwei Zeilen im Beispiel stellen das frühere Verhalten wieder her.

### Wie viele Module, und wie weit

Zwei verschiedene Grenzen gelten, und die, die Sie zuerst erreichen, ist fast nie die
elektrische.

**Abfrage — die Grenze, die zählt.** Sieben bis zehn Module je Steuerung ist der
praktische Arbeitspunkt für einen HomeMaster-Bus. Die Register jedes Moduls werden
nacheinander über eine Halbduplex-Leitung gelesen. Jedes Modul, das Sie ergänzen, verlängert den Zyklus für
alle anderen. Über zehn teilen Sie die Anlage auf mehr als eine
Steuerung, statt den Bus zu verlängern.

**Elektrisch.** RS-485 bemisst einen Bus mit **32 Einheitslasten**. Wie viele Geräte
das erlaubt, hängt von der Einheitslast jedes Geräts ab: der MAX485 der MiniPLC ist ein
Transceiver mit voller Einheitslast, nicht einer der Teile mit verringerter Last, und zählt deshalb als
eins. Prüfen Sie die Einheitslast von allem anderen, das Sie auf die Leitung setzen.

**Länge.** Bei 19200 Baud ist das Kabel in einer Gebäudeanlage nicht die Grenze; Abschluss, der COM-Bezug und der Abstand zu Leistungsleitungen
sind es. Halten Sie den Bus bei einem Stamm mit kurzen Stichen, schließen Sie nur an den zwei Enden ab,
und führen Sie COM zu jedem Teilnehmer.

Jeder übliche Modbus-RTU-Slave lässt sich auf dieselbe Weise ergänzen, mit einem
eigenen Block `modbus_controller:`.

## 6. Ändern, was sie tut

Alles hier bearbeiten Sie in Ihrer eigenen Kopie der Konfiguration, nach **Take control**. Bis dahin arbeitet das Modul so, wie es das Werk verlassen hat.

### 6.1 Wie sie das Werk verlässt

Vier Dinge sind in der Hardware vorhanden und in der ausgelieferten Firmware bewusst still. Wer sie jetzt kennt, findet sie nicht erst, wenn der Schrank zu ist.

| | |
|---|---|
| **RTD-Eingänge** | Aus. Ihre Chip-Selects sind GPIO1 und GPIO3, und das ist UART0 — RTD einzuschalten nimmt den USB-Seriellogger und Improv Serial mit. |
| **Ethernet** | PHY und RJ45 auf jedem Gerät bestückt, nicht eingeschaltet. Wi-Fi wird als Vorgabe genutzt. |
| **microSD** | Steckplatz an SPI, Chip-Select auf GPIO15. Die Werksfirmware hat keine SD-Komponente und braucht keine Karte. |
| **Summer** | Vorhanden an GPIO2 und still. Er ertönt nur, wenn Sie den Schalter **Buzzer** einschalten. |

Die Anzeige ist an und zeigt zwei Dinge: **HOMEMASTER** und die Zeit der Uhr auf der Platine, einmal je Sekunde aktualisiert. Die vier Tasten navigieren sie nicht. In der Werksfirmware ist nichts an sie gebunden: sie erscheinen in Home Assistant als Binärsensoren, frei für Ihre eigenen Automationen.

### 6.2 Wo die Konfiguration liegt


Die Konfiguration, die auf dem Gerät ausgeliefert wird, ist neben der Firmware veröffentlicht:
[miniplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/MiniPLC/Firmware/miniplc.yaml).
Diese Datei bearbeiten Sie nicht. Sie holen eine Kopie in Ihr eigenes ESPHome-Dashboard
und bearbeiten die Kopie:

1. Schließen Sie die [Inbetriebnahme](#35-wi-fi-einrichtung-und-übernahme) ab, damit das Gerät übernommen ist.
2. Drücken Sie im ESPHome Device Builder **Take control**. Die volle Konfiguration wird
   als `homemaster-miniplc-<mac>.yaml` in Ihr Dashboard geholt.
3. Bearbeiten Sie diese Datei, drücken Sie **Install**, und wählen Sie OTA.

> ⚠️ `import_full_config: true` im Block `dashboard_import:` überschreibt Ihre
> lokalen Änderungen bei jedem Import ins Dashboard. Setzen Sie es nach dem ersten erfolgreichen Import
> auf `false`, oder entfernen Sie den Block `dashboard_import:`, wenn Sie Ihre
> Änderungen behalten wollen.

> ⚠️ Behalten Sie die Blöcke `http_request:`, `ota: platform: http_request` und `update:`,
> wenn die vom Hersteller verwalteten Updates weiterlaufen sollen. Entfernen Sie sie, und das Gerät
> aktualisiert sich nur über ESPHome-OTA oder USB.

### 6.3 Was schon konfiguriert ist


Die ausgelieferte Konfiguration bringt die Hardware hoch, damit Sie es nicht müssen:

| Block | Was er einrichtet |
|---|---|
| `esp32:` | ESP32, Framework ESP-IDF |
| `wifi:` + `esp32_improv:` + `improv_serial:` | Wi-Fi und Improv-Einrichtung über BLE und USB |
| `api:` mit `encryption:` und `provisioning:` | Verschlüsselte native API, Einrichtungsfenster 15 Minuten |
| `i2c:` | `bus_a` an GPIO32 / GPIO33 mit 400 kHz, mit `scan: true` |
| `spi:` | MISO GPIO12, MOSI GPIO13, CLK GPIO14 |
| `uart:` | `uart_modbus` an GPIO17 / GPIO16 mit 19200 Baud |
| `pcf8574:` ×2, `ads1115:`, `mcp4725`, `pcf8563`, `display:` | Alle Peripheriegeräte auf der Platine |
| `binary_sensor:`, `switch:`, `sensor:`, `fan:`, `output:` | DI ×4, Tasten ×4, Relais ×6, Benutzer-LEDs, Summer, AI ×4, AO |
| `status_led:` | U.3 an PCF8574 #A Pin P7 |

Analogeingänge werden als Vorgabe alle **60 s** abgefragt (`update_interval: 60s` an jedem
Sensor `ads1115`). Brauchen Sie schnellere Werte, senken Sie das in Ihrem eigenen YAML.

Optionale Funktionen werden **auskommentiert** ausgeliefert — 1-Wire-Sensoren, RTD-Eingänge MAX31865 und
der Block `ethernet:`. Entfernen Sie die Kommentarzeichen und passen Sie an, um sie einzuschalten. Siehe
[6.5 RTD-Eingänge einschalten](#65-rtd-eingänge-einschalten),
[6.6 Mehrere Sensoren an einem 1-Wire-Bus](#66-mehrere-sensoren-an-einem-1-wire-bus) und
[A5. Ethernet](#a5-ethernet).

### 6.4 Eingänge und Ausgänge konfigurieren


Alles unten bearbeiten Sie in **Ihrer** Kopie der Konfiguration, nach
**Take control**. Die ausgelieferte `miniplc.yaml` ist der Ausgangspunkt, nicht die Datei,
die Sie bearbeiten.

#### Digitaleingänge

Die vier Eingänge sind einfache Einträge `binary_sensor` an GPIO36, GPIO39, GPIO34 und
GPIO35. Zwei Dinge werden meist gebraucht:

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

`inverted: true` kehrt den Sinn des Kontakts um. Die Filter `delayed_on` / `delayed_off`
sind die Entprellung: erhöhen Sie sie, wenn ein verschlissener Kontakt prellt, aber halten Sie sie
unter dem kürzesten Impuls, den Sie erfassen müssen.

#### Relaisausgänge

Die sechs Relais sind GPIO-Schalter an den zwei PCF8574-Erweiterungen. Was das Relais
beim Einschalten tut, setzt `restore_mode`:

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

| `restore_mode` | Nach einem Netzausfall kommt das Relais zurück |
|---|---|
| `RESTORE_DEFAULT_OFF` | im vorherigen Zustand; beim allerersten Mal aus |
| `RESTORE_DEFAULT_ON` | im vorherigen Zustand; beim allerersten Mal ein |
| `ALWAYS_OFF` | immer aus, gleich was es war |
| `ALWAYS_ON` | immer ein, gleich was es war |

Die ausgelieferte Konfiguration setzt keinen dieser Werte. Es gilt die ESPHome-Vorgabe, und
die Relais kommen **aus** hoch. Wählen Sie bewusst für alles, was sicher ausfallen muss.

#### Analogeingänge

Jeder Eingang ist ein Sensor `ads1115`. Der `multiplexer` und der Filter `× 3` bilden die
Klemme 0–10 V auf den Eingangsbereich des Bausteins ab — lassen Sie beide unverändert. Die zwei Dinge,
die sich zu ändern lohnen, sind, wie oft er liest und wie stark er glättet:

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

**Das ausgelieferte `update_interval` ist 60 s.** Ein Sensor, der zu träge wirkt, ist meist
das und nicht die Verdrahtung.

#### Analogausgang

Der Ausgang 0–10 V ist ein MCP4725, der als `fan` erscheint, damit er in Home
Assistant mit einem Prozentregler auftaucht. Um ihn aus einer Automation zu steuern, setzen Sie die Lüfterdrehzahl;
100 % ist 10 V.

#### Benutzer-LEDs und der Summer

U.1, U.2 und U.3 sind GPIO-Schalter an den Erweiterungen. **U.3 ist als Vorgabe die Status-LED** — weisen Sie `status_led:` einem anderen Pin zu, bevor Sie U.3 für Ihren eigenen
Zweck nutzen, sonst schreibt die Firmware weiter darauf.

Der Summer ist ein Template-Schalter an GPIO2. Schalten Sie ihn aus einer Automation ein, für ein
hörbares Signal; sonst ist er still.

### 6.5 RTD-Eingänge einschalten


RTD-Eingänge sind **in der Werksfirmware aus**. Die Chip-Select-Leitungen des MAX31865 liegen an **GPIO1** und **GPIO3**. Das sind die TX- und RX-Pins von UART0 des ESP32, und der USB-Seriellogger und die Improv-Serial-Einrichtung nutzen sie beide.

> ⚠️ **Abwägung:** RTD-Sensoren einzuschalten schaltet den USB-Seriellogger und Improv Serial aus. Nach dieser Änderung lässt sich das Gerät nur noch über OTA flashen (Wi-Fi oder Ethernet).
>
> Serial Improv ist der **einzige** Einrichtungsweg, der offen bleibt, nachdem das
> Einrichtungsfenster von 15 Minuten abgelaufen ist. Ist RTD eingeschaltet (Serial Improv entfernt),
> ist der einzige Weg, die Einrichtung wieder zu öffnen, **aus- und wieder einzuschalten** und **BLE Improv**
> im neuen Fenster von 15 Minuten zu nutzen.

Um RTD-Sensoren einzuschalten, nachdem Sie das Gerät übernommen haben:

1. Schalten Sie den seriellen Logger aus:

```yaml
   logger:
     baud_rate: 0
```

2. Entfernen Sie den Block `improv_serial:`.

3. Ergänzen Sie den SPI-Bus und die MAX31865-Sensoren:

```yaml
   spi:
     miso_pin: GPIO12
     mosi_pin: GPIO13
     clk_pin: GPIO14

   sensor:
     - platform: max31865
       id: rtd_1
       name: "RTD Temperature 1"
       cs_pin: GPIO3            # terminal block RTD/1
       reference_resistance: 400 Ω
       rtd_nominal_resistance: 100 Ω
       rtd_wires: 2
       update_interval: 60s
     - platform: max31865
       id: rtd_2
       name: "RTD Temperature 2"
       cs_pin: GPIO1            # terminal block RTD/2
       reference_resistance: 400 Ω
       rtd_nominal_resistance: 100 Ω
       rtd_wires: 2
       update_interval: 60s
```

4. Gleichen Sie YAML an die Steckbrücken an — siehe [A14. RTD-Steckbrücken](#a14-rtd-steckbrücken). Für PT1000 setzen Sie `rtd_nominal_resistance: 1000 Ω` **und** `reference_resistance: 4000 Ω` (nicht 400 Ω). Setzen Sie `rtd_wires` auf `2`, `3` oder `4` — es heißt `rtd_wires`, nicht `wires`, und ESPHome setzt als Vorgabe `4`, während die Werks-Steckbrücken 2-Leiter sind.

### 6.6 Mehrere Sensoren an einem 1-Wire-Bus


Die zwei 1-Wire-Busse (GPIO5 und GPIO4) sind in der Werksfirmware vordeklariert, aber kein DS18B20 wird gelesen, bis er im YAML steht.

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

Verdrahten Sie mehr als einen Sensor an denselben Bus, setzen Sie für jeden Eintrag eine ausdrückliche `address:` — gefundene Adressen stehen in den ESPHome-Logs beim Start.

### 6.7 Modbus-Adressen


Jedes Modul am Bus braucht seine eigene Adresse. Bringen Sie das vor dem Verdrahten in Ordnung, und
führen Sie eine schriftliche Liste — ein Adresskonflikt meldet sich nicht, er heißt nur,
dass ein Modul nie antwortet.

| | |
|---|---|
| Gültiger Bereich | **1 – 247** |
| Werksadresse | **3** an jedem Erweiterungsmodul |
| Baudraten | 9600, 19200, 38400, 57600, 115200 — der Bus der MiniPLC läuft mit **19200** |
| Rahmen | 8 Datenbits, keine Parität, 1 Stoppbit |

**Jedes Modul wird mit Adresse 3 ausgeliefert.** Zwei Module ohne gesetzte Adresse an einem Bus
versuchen beide zu antworten. Adressieren Sie sie einzeln, bevor sie auf die Leitung gehen.

#### Eine Adresse setzen

Über USB-C, auf der eigenen WebConfig-Seite des Moduls — so tun Sie es bei einem
Modul, das Sie in der Hand haben. Verbinden Sie das Modul mit einem Rechner, öffnen Sie WebConfig,
setzen Sie Modbus-Adresse und Baudrate, speichern Sie.

Über Modbus, für ein Modul, das schon eingebaut und erreichbar ist: schreiben Sie Halteregister
**3** (`MB_ADDR`) und, wenn nötig, Halteregister **4** (`MB_BAUD`).
Die Änderung gilt sofort. Die aktuelle Verbindung fällt, und Sie
verbinden sich unter der neuen Adresse neu. Pulsen Sie Spule **6** (`SAVE_CFG`), um sie zu speichern, und Spule
**7** (`REBOOT`), wenn das Modul neu starten muss. Die README jedes Moduls trägt
seine Registerkarte.

#### Den Plan behalten

Schreiben Sie die Adressen zur Anlage, nicht nur ins YAML. Eine nützliche
Gewohnheit ist, Lücken zu lassen — 11, 12, 13 für Licht, 21, 22 für Rollläden — damit ein
später ergänztes Modul keine neue Nummerierung erzwingt.

| Adresse | Modul | Ort |
|---|---|---|
| 11 | DIO-430-R1 | Schrank im Flur |
| 12 | DIM-420-R1 | Schrank im Flur |
| 21 | STR-3221-R1 | Treppenhaus |

### 6.8 Sicherung, und zurück zu einem bekannten Stand


#### Wovon Sie eine Kopie behalten

- **Ihr YAML.** Das ist die eigentliche Sicherung: damit ist ein Ersatzgerät ein Flash
  und eine Installation entfernt. Bewahren Sie es dort auf, wo Ihre Home-Assistant-Konfiguration
  gesichert wird, oder in der Versionsverwaltung.
- **Den API-Schlüssel**, für dieses Gerät bei Take control erzeugt. Sie brauchen
  ihn, um das Gerät einer anderen Home-Assistant-Instanz hinzuzufügen, oder um es nach dem
  Entfernen erneut hinzuzufügen. Er lässt sich später von der Geräteseite in Home Assistant lesen,
  unter **Device info → Show encryption key**, solange das Gerät noch übernommen ist.
- **Das OTA-Passwort**, zur selben Zeit erzeugt.
- **Die Moduladressen** am RS-485-Bus, wie oben.

Eine Home-Assistant-Sicherung deckt das ESPHome-Dashboard und damit Ihr YAML, wenn
ESPHome als Home-Assistant-Add-on läuft. Läuft ESPHome woanders, sichern Sie es
selbst.

#### Es gibt keine Taste für den Werksreset

Die MiniPLC hat keine Reset-Kombination und keine Reset-Entität: nichts am Gerät
löscht seine Konfiguration. Stattdessen können Sie:

- **Das Wi-Fi-Netz wechseln** — richten Sie jederzeit über USB-C mit Improv neu ein.
  Der serielle Weg arbeitet unabhängig vom Zustand des Geräts.
- **Das Gerät in ein anderes Home Assistant bringen** — fügen Sie es dort mit seinem
  Schlüssel hinzu; ein Reset ist nicht nötig.
- **Es auf das Werksabbild zurücksetzen** — flashen Sie über USB-C neu. Das löscht, was
  darauf war. Siehe [7.4 Wiederherstellung](#74-wiederherstellung--usb-flashen-des-werksabbilds).

### 6.9 Eigene Firmware installieren


Das ist der übliche Weg, und er braucht kein USB-Kabel. Das Gerät kommt schon
geflasht an; im normalen Gebrauch öffnen Sie überhaupt kein Flash-Werkzeug.

1. **ESPHome muss laufen.** Als Home-Assistant-Add-on oder eigenständig — beides
   ist in Ordnung, solange es im selben Netz wie das Gerät ist.
2. **Schließen Sie die Inbetriebnahme ab** ([3. Montieren und in Betrieb nehmen](#3-montieren-und-in-betrieb-nehmen)). Das
   Gerät erscheint dann von selbst im ESPHome Device Builder.
3. **Drücken Sie Take control.** Die ausgelieferte Konfiguration wird als Ihre eigene Datei
   in Ihr Dashboard geholt.
4. **Bearbeiten Sie diese Datei** — siehe [6.4 Eingänge und
   Ausgänge konfigurieren](#64-eingänge-und-ausgänge-konfigurieren).
5. **Drücken Sie Install.** Die nützliche Wahl ist **Wirelessly** (OTA): das Gerät wird
   neu gebaut und über das Netz aktualisiert. **Plug into this computer** und
   **Manual download** sind da, wenn der Netzweg nicht verfügbar ist.

> ⚠️ Sobald Sie Ihren eigenen Build installieren, gelten vom Hersteller verwaltete Updates für
> dieses Gerät nicht mehr, außer Sie behalten die Blöcke `update:`, `http_request:` und
> `ota: platform: http_request` in Ihrem YAML. Das ist meist, was Sie
> wollen — Sie entscheiden jetzt, wann es sich aktualisiert — aber es ist eine Wahl, also
> treffen Sie sie bewusst.

### 6.10 Firmware-Updates


Das Gerät unterstützt zwei Wege für Firmware-Updates:

#### ESPHome-Updates (vom Benutzer gesteuert)

Nach der Übernahme im ESPHome-Dashboard lässt sich die Firmware von Hand aktualisieren:

- Neue Firmware aus ESPHome bauen.
- Über OTA oder USB hochladen.
- Volle Kontrolle über die Konfiguration.

#### Verwaltete Updates (HTTP)

Das Gerät unterstützt auch Firmware-Updates des Herstellers. Eine Entität `Firmware Update` erscheint in Home Assistant. Das Gerät kann damit nach neuen Firmwareständen suchen und Updates direkt installieren.

Dieser Weg nutzt die Komponente `update.http_request` mit einem bereitgestellten Firmware-Manifest und lädt Updates über HTTPS direkt auf das Gerät.

Das Gerät fragt das Firmware-Manifest alle 6 Stunden ab (`update_interval: 6h`). Um vom Hersteller verwaltetes OTA abzuschalten, entfernen Sie die Blöcke `update:`, `http_request:` und `ota: platform: http_request` aus Ihrem YAML. Updates sind dann nur noch über ESPHome-OTA oder USB möglich.

> ℹ️ **OTA-Sicherheit:** OTA-Updates werden über HTTPS von GitHub Pages geladen. Das Vertrauen hängt an der Sicherheit des HomeMaster-GitHub-Kontos; die Firmware-Dateien sind nicht gesondert signiert. Brauchen Sie ein strengeres Vertrauensmodell, übernehmen Sie das Gerät im ESPHome-Dashboard und verwalten Sie Updates selbst.

> ⚠️ **OTA-Sicherheit beim Ablauf:** Unterbrechen Sie ein Firmware-Update nicht, sobald es begonnen hat. Wird ein OTA-Update mitten im Flash unterbrochen, startet das Gerät möglicherweise nicht. Wenn das geschieht, flashen Sie über USB-C mit ESPHome oder dem ESP-Flash-Werkzeug neu. Der ESPHome-Sicherheitsmodus ist nach einem fehlgeschlagenen OTA für die ersten 10 Startversuche aktiv — verbinden Sie sich über USB und flashen Sie neu, um wiederherzustellen.

## 7. Wenn es nicht funktioniert
### 7.1 Häufige Fehler


| Symptom | Prüfungen | Maßnahme |
|---|---|---|
| Gerät nicht in HA oder im ESPHome-Dashboard | PWR-LED dauernd AN? U.3 blinkt langsam (Warnung)? Dasselbe Subnetz wie HA? Innerhalb von 15 min nach dem Einschalten? | Wi-Fi / Ethernet prüfen. Langsam blinkendes U.3 ist eine `status_led`-Warnung (dazu gehört: kein API-Client). [Inbetriebnahme](#35-wi-fi-einrichtung-und-übernahme) abschließen. Aus- und wieder einschalten, um das Fenster von 15 Minuten zu öffnen; USB Serial Improv nutzen, wenn das BLE-Fenster zu ist. |
| Digitaleingang reagiert nicht | DI-LED an der Front AN, wenn der Eingang aktiv ist? Verdrahtung nutzt potentialfreien Kontakt nach GND (nicht den Rückleiter 0V der Versorgung)? | Kontakt zwischen der DI-Klemme und ihrem GND-Rückleiter verdrahten; keine externe Spannung anlegen. Prüfen, dass der Eingang in YAML nicht invertiert ist und die Entprellung nicht zu hoch ist. |
| Relais schaltet nicht | Schalt-Entität `RELAY #n` in HA vorhanden? | Von HA aus umschalten. Externe Sicherung / Leitungsschutzschalter im Lastkreis prüfen. Hinweis: die Last braucht ihre eigene Versorgung — Relais sind potentialfreie Kontakte. |
| Analogeingang liest 0 V | Sensor-0 V mit AI GND verbunden? Sensor versorgt? | Sensorbezug mit AI GND verbinden. Prüfen, dass der Sensorausgang wirklich im Bereich 0–10 V liegt (manche Sensoren geben 4–20 mA aus — die brauchen einen eigenen Widerstand 250 Ω oder ein Modul für 4–20 mA). |
| RTD liest `nan` mit `FORCE- open` / `0xFFFF` | Passt `cs_pin` zu dem Block, an dem der Sensor hängt? Block **RTD/1** ist **GPIO3**, Block **RTD/2** ist **GPIO1**. | Die übliche Ursache ist ein Sensor an RTD/1, konfiguriert mit `cs_pin: GPIO1`, der den leeren Kanal liest. Die zwei `cs_pin`-Werte tauschen. |
| RTD liest `NaN` oder konstant −242 °C | Steckbrücken J-RTD/1 und J-RTD/2 richtig für Sensortyp und Anschlussart gesetzt? YAML `rtd_nominal_resistance` und `rtd_wires` passend? | Steckbrückentabelle oben gegen die Sensorverdrahtung prüfen. Verwechslung von PT100 und PT1000 ist die häufigste Ursache. |
| 1-Wire-Sensor zeigt unknown / keinen Wert | Sensor richtig verdrahtet (+5 V / DATA / Gnd)? Stiche ≤ 0,5 m? Daisy-Chain? | Bei mehreren Sensoren an einem Bus ausdrückliche Adressen in YAML setzen. |
| OLED-Anzeige leer | I²C-Bus in Ordnung? | ESPHome-Logs auf die I²C-Suche beim Start ansehen. Prüfen, dass 0x3C erscheint. |
| Modbus-Slave antwortet nicht | Adresse auf der WebConfig des Slave richtig? Dieselbe Baudrate / Parität? A/B nicht vertauscht? | ESPHome-Logs auf `[modbus]`-Timeouts prüfen. A→A und B→B bestätigen (nicht gekreuzt). Bestätigen, dass COM zwischen allen Teilnehmern verbunden ist. |
| Firmware-Update schlägt fehl | Hat das Gerät Internetzugang? | Prüfen, dass die Manifest-URL erreichbar ist: `https://isystemsautomation.github.io/homemaster-dev/MiniPLC/Firmware/manifest.json`. Sind die Blöcke `http_request` / `update` aus dem YAML entfernt, stattdessen ESPHome-OTA nutzen. |
| Wi-Fi-Zugangsdaten geändert, Gerät nicht erreichbar | — | Wi-Fi über USB-C Serial Improv neu einrichten unter <https://improv-wifi.com>. Der serielle Weg arbeitet immer, unabhängig vom Wi-Fi-Zustand. Scheitert USB auf improv-wifi.com, web.esphome.io nutzen → Connect → Configure Wi-Fi. |
| Gerät ganz unerreichbar | Startschleife? OTA unterbrochen? | Über USB neu flashen. Brücke CP2102N — Linux automatisch (Benutzer in dialout aufnehmen), Windows automatisch über Windows Update, macOS braucht den CP210x-VCP-Treiber mit eingeschalteter Erweiterung (siehe den Abschnitt USB-Serielltreiber und Portzugang). <https://web.esphome.io> nutzen (Chrome/Edge) oder ESPHome-Dashboard → Install → Plug into computer. |

### 7.2 Was sie wann tut


| Bedingung | Relais | DI / AI / RTD / 1-Wire | Modbus / RS-485 |
|---|---|---|---|
| Normalbetrieb | Von HA gesteuert | An HA gemeldet | Master fragt Slaves ab |
| Wi-Fi verloren | Letzten Zustand halten | Lokal weiter lesen | Weiter abfragen |
| HA getrennt | Letzten Zustand halten | Lokal weiter lesen | Weiter abfragen |
| ESP-Neustart | Wiederherstellen AUS (Relais offen) | — | Abfrage startet neu |
| Modbus-Slave offline | Unbeeinflusst | Unbeeinflusst | Meldet Timeout |

> ⚠️ Nach einem Neustart gehen alle Relais auf AUS (offen). Prüfen Sie vor dem Einsatz, dass das für Ihre Anlage sicher ist.

### 7.3 Batterie der Echtzeituhr


Die MiniPLC enthält einen Echtzeituhr-Baustein **PCF8563** am I²C-Bus (Adresse `0x51`), mit einem **Knopfzellenhalter** auf der Platine, der die Zeit bei Netzausfall hält.

> ℹ️ **Die Batterie ist als Vorgabe NICHT eingesetzt.** Das Gerät wird ohne Knopfzelle im Halter ausgeliefert. RTC und Zeitführung arbeiten normal, solange das Gerät versorgt ist; setzen Sie eine Batterie nur ein, wenn die Uhr nach einem Netzausfall weiterlaufen soll.

Um eine Pufferbatterie einzusetzen (Halter auf der Platine; Zelle nicht eingesetzt):

1. MiniPLC ausschalten und alle Eingänge trennen.
2. Gehäuse öffnen (siehe [Gehäuse öffnen](#33-gehäuse-öffnen)); der RTC-Batteriehalter sitzt auf der MCU-Platine.
3. Eine frische Knopfzelle in den Halter setzen und die auf der Leiterplatte markierte Polarität beachten.
4. Wieder zusammenbauen und einschalten.

Der PCF8563 zieht im Bereitschaftsbetrieb vernachlässigbaren Strom aus der Batterie — eine typische Knopfzelle der CR-Reihe hält Jahre.

Im Normalbetrieb holt die MiniPLC die Zeit bei jeder Wi-Fi-Verbindung von Home Assistant (siehe `time: platform: homeassistant` in der Vorgabe-Firmware). Die Zeitführung arbeitet deshalb ohne Batterie, solange das Netz erreichbar ist. Die Batterie zählt nur bei einem Netzausfall, und nur wenn Sie richtige Zeitstempel auf der OLED-Anzeige und in lokalen zeitbasierten Automationen wollen.

### 7.4 Wiederherstellung — USB-Flashen des Werksabbilds


Nutzen Sie das, wenn der Flash gelöscht wurde, oder wenn das Gerät andere Firmware lief und OTA allein das Werksabbild nicht wiederherstellen kann. Das Werksabbild ist ein volles Abbild (Bootloader + Partitionstabelle + Anwendung), geflasht bei Offset `0x0`.

1. In **Chrome** oder **Edge** <https://espressif.github.io/esptool-js/> öffnen.
2. Ein USB-C-Kabel von der MiniPLC zum Rechner verbinden → **Connect** → **CP2102N USB to UART Bridge Controller** wählen.
3. [`homemaster-miniplc-firmware.factory.bin`](https://isystemsautomation.github.io/homemaster-dev/MiniPLC/Firmware/homemaster-miniplc-firmware.factory.bin) wählen.
4. **Flash Address** auf `0x0` setzen → **Program**.
5. Nach dem Neustart Wi-Fi mit Improv einrichten (BLE oder USB) innerhalb von **15 Minuten** — siehe [Wi-Fi-Einrichtung und Übernahme](#35-wi-fi-einrichtung-und-übernahme).

Das OTA-Anwendungsabbild (`homemaster-miniplc-firmware.ota.bin`) bleibt für verwaltete HTTP-Updates und ersetzt keinen fehlenden Bootloader und keine fehlende Partitionstabelle.

### 7.5 USB-Serielltreiber und Portzugang


Der USB-Type-C-Anschluss nutzt eine USB-UART-Brücke **Silicon Labs CP2102N** für die serielle Konsole, die Improv-Wi-Fi-Einrichtung über USB Serial und das USB-Flashen mit ESPHome.

- **Windows** — Der CP210x-Treiber installiert sich beim ersten Verbinden automatisch über **Windows Update**. Der Port erscheint im Geräte-Manager als `COMx`.
- **macOS** — Installieren Sie den **Silicon Labs CP210x VCP driver**. Schalten Sie dann **seine Systemerweiterung ein**. Unter **macOS 15 / 26** öffnen Sie **Systemeinstellungen → Allgemein → Anmeldeobjekte & Erweiterungen → Erweiterungen**. Unter älterem macOS öffnen Sie **Systemeinstellungen → Datenschutz & Sicherheit** und erlauben die Silicon-Labs-Erweiterung. Melden Sie sich ab und wieder an, oder starten Sie neu, wenn Sie dazu aufgefordert werden.
- **Linux** — Die Unterstützung ist **im Kernel** (`cp210x`). Nehmen Sie Ihren Benutzer in die Gruppe **`dialout`** auf (`sudo usermod -aG dialout $USER`), dann ab- und wieder anmelden. Der Port erscheint als `/dev/ttyUSB0` oder ähnlich.

**Bluetooth (BLE Improv):** kein Treiber nötig. **Web Bluetooth** arbeitet in Chrome und Edge auf den meisten Plattformen. Auf **Desktop-Linux** ist es **als Vorgabe aus**: nutzen Sie USB Serial, oder schalten Sie das Browser-Flag ein. **Firefox** und **iOS** unterstützen Web Bluetooth überhaupt nicht. Für die BLE-Einrichtung dort nutzen Sie USB Serial, oder Chrome oder Edge auf Android.

## Anhang

Nachschlagewerk. Nichts hier ist nötig, um das Modul einzubauen oder in Betrieb zu nehmen.

### A1. Anschlussbelegung und Blockschaltbild


![Anschlussbelegung](https://config.home-master.eu/MiniPLC/Images/pinout.png)

*Anschlussbelegung des Moduls — alle 39 Pins des ESP32-WROOM-32U.*

![System-Blockschaltbild](https://config.home-master.eu/MiniPLC/Images/block_diagram.png)

*System-Blockschaltbild — was jede Klemme verbindet, und über welchen Bus.*

### A2. GPIO-Karte


Alle von der Hardware belegten GPIOs stehen unten. Weisen Sie reservierte GPIOs in eigenem ESPHome-YAML nicht neu zu.

| GPIO | Funktion | Vom Benutzer änderbar |
|---|---|---|
| GPIO36 | Digitaleingang #1 (24 V DC, vom Modul gespeist) | Nein — reserviert |
| GPIO39 | Digitaleingang #2 (24 V DC, vom Modul gespeist) | Nein — reserviert |
| GPIO34 | Digitaleingang #3 (24 V DC, vom Modul gespeist) | Nein — reserviert |
| GPIO35 | Digitaleingang #4 (24 V DC, vom Modul gespeist) | Nein — reserviert |
| GPIO32 | I²C SDA — OLED, RTC, ADC, DAC, PCF8574 | Nein — reserviert |
| GPIO33 | I²C SCL — OLED, RTC, ADC, DAC, PCF8574 | Nein — reserviert |
| GPIO17 | RS-485 UART TX | Nein — reserviert |
| GPIO16 | RS-485 UART RX | Nein — reserviert |
| GPIO5 | 1-Wire-Bus 1 (Klemme D1) — Strapping-Pin, muss beim Start HIGH sein | Nein — reserviert |
| GPIO4 | 1-Wire-Bus 2 (Klemme D2) | Nein — reserviert |
| GPIO2 | Summer (PWM über LEDC) — Strapping-Pin | Nein — reserviert |
| GPIO12 | SPI MISO — microSD + MAX31865 RTD | Nein — reserviert |
| GPIO13 | SPI MOSI — microSD + MAX31865 RTD | Nein — reserviert |
| GPIO14 | SPI SCLK — microSD + MAX31865 RTD | Nein — reserviert |
| GPIO15 | SPI CS — microSD | Nein — reserviert |
| GPIO1 | SPI CS — MAX31865 an Klemmenblock **RTD/2** (TXD0 / Netz `CS_RTD1`) | Nein — reserviert |
| GPIO3 | SPI CS — MAX31865 an Klemmenblock **RTD/1** (RXD0 / Netz `CS_RTD2`) | Nein — reserviert |
| GPIO23 | RMII MDC (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO18 | RMII MDIO (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO19 | RMII TXD0 (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO22 | RMII TXD1 (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO21 | RMII TXEN (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO26 | RMII RXD0 (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO25 | RMII RXD1 (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO27 | RMII CRS_DV (Ethernet) | Nein — reserviert (Ethernet) |
| GPIO0 | RMII 50 MHz REF (Ethernet) — Strapping-Pin | Nein — reserviert (Ethernet) |

#### PCF8574-Zuordnung

**PCF8574 #A (I²C 0x20)** — Tasten, Benutzer-LEDs und Status-LED

| Pin | Signal | Funktion |
|---|---|---|
| P0 | BTN1 | Taste #1 |
| P1 | BTN2 | Taste #2 |
| P2 | BTN3 | Taste #3 |
| P3 | BTN4 | Taste #4 |
| P4 | LED1 | Benutzer-LED #1 (Steuerung Relais #6 in der Vorgabe-Firmware) |
| P5 | LED2 | Benutzer-LED #2 (Steuerung Relais #5 in der Vorgabe-Firmware) |
| P6 | LED3 | Benutzer-LED #3 (Steuerung Relais #4 in der Vorgabe-Firmware) |
| P7 | LED_STATUS | Benutzer-LED U.3 (als Vorgabe Status, neu zuweisbar) |

**PCF8574 #B (I²C 0x21)** — Relais #1–#3 und Benutzer-LEDs

| Pin | Signal | Funktion |
|---|---|---|
| P0 | Relay #3 | SPDT-Relaisausgang |
| P1 | Relay #2 | SPDT-Relaisausgang |
| P2 | Relay #1 | SPDT-Relaisausgang |
| P3 | LED #2 | Benutzer-LED |
| P4 | LED #3 | Benutzer-LED |

> ℹ️ Die Relais #4, #5 und #6 teilen die Pins P6, P5 und P4 von PCF8574 #A mit den Benutzer-LEDs, die auf dem Aufdruck U.3, U.2 und U.1 heißen. Das sind dieselben physischen Signalleitungen: jede Leitung steuert sowohl die Relaisspule als auch die Relais-Status-LED an der Front.

### A3. I²C-Adressen


| Adresse | Gerät |
|---|---|
| 0x20 | PCF8574 #A — Tasten, Benutzer-LEDs, Status-LED, Relais #4–#6 |
| 0x21 | PCF8574 #B — Relais #1–#3, Benutzer-LEDs |
| 0x3C | SH1106 128 × 64 OLED |
| 0x48 | ADS1115 — Analogeingänge |
| 0x51 | PCF8563 — Echtzeituhr |
| 0x60 | MCP4725 — Analogausgang |

Der Bus läuft mit 400 kHz und `scan: true`, deshalb erscheint jede Adresse oben beim
Start im ESPHome-Log. Fehlt dort eine Zeile, ist das ein Hardwarefehler, kein
Konfigurationsfehler.

### A4. Front





Das Gerät hat insgesamt 16 LEDs an der Front: **PWR**, **U.1–U.3** (Benutzer; U.3 ist als Vorgabe die Status-LED, neu zuweisbar), **RX**, **TX**, **DI×4** und **R×6**.

| LED | Verhalten | Bedeutung |
|---|---|---|
| PWR | Dauernd AN | Gerät ist versorgt |
| RX / TX | Aktivität | Verkehr RS-485 / Modbus |
| DI 1–4 | Dauernd AN, wenn der Eingang aktiv ist | Spiegel des Digitaleingangs |
| R 1–6 | Dauernd AN, wenn das Relais angezogen ist | Spiegel des Relaisausgangs |
| U.1, U.2, U.3 | Von der Firmware gesteuert | Über ESPHome-YAML zuweisbar. U.3 ist als Vorgabe die Status-LED, neu zuweisbar |
| U.3 (Vorgabe) | Aus | Normalbetrieb — keine Warnung und kein Fehler |
| U.3 (Vorgabe) | Langsames Blinken (~1 Hz) | Warnung aktiv. Zu den Warnungen gehören eine Wi-Fi-Störung und die native API **ohne verbundenen Client** |
| U.3 (Vorgabe) | Schnelles Blinken | Fehler beim Einrichten gefunden |
| U.3 (Vorgabe) | Blinkmuster | OTA-Update läuft |

> U.3 ist eine Benutzer-LED. Die Vorgabe-Firmware nutzt sie als ESPHome-`status_led` an
> PCF8574 #A Pin **P7**; sie lässt sich neu zuweisen. Die Vorgabemuster folgen der
> ESPHome-Komponente `status_led` (aus = in Ordnung, langsames Blinken = Warnung, schnelles Blinken =
> Einrichtungsfehler).



Die 4 Tasten an der Front erscheinen in ESPHome als Binärsensoren (`button_1` bis `button_4`). Vorgabe: nur lesender Eingang — jeder Druck löst den zugehörigen Binärsensor aus.

Sie können in ESPHome oder Home Assistant Automationen ergänzen, um Aktionen zuzuweisen (zum Beispiel ein Relais umschalten, das Gerät neu starten, eine Szene auslösen).

### A5. Ethernet


Der LAN8720-PHY und die RJ45-Buchse sind auf jeder MiniPLC bestückt. „Optional“ meint die Firmware, nicht die Hardware. Ethernet ist **in der Werksfirmware nicht eingeschaltet**: Wi-Fi wird als Vorgabe genutzt, und der Block `ethernet:` wird in `miniplc.yaml` auskommentiert ausgeliefert.

ESPHome erlaubt nicht, `wifi:` und `ethernet:` zugleich einzuschalten. Auf Ethernet umzustellen heißt deshalb, die Wi-Fi-Einrichtung zu **ersetzen**, nicht sie zu ergänzen.

Um Ethernet einzuschalten, nachdem Sie das Gerät übernommen haben:

1. Den Block `ethernet:` ergänzen:

```yaml
   ethernet:
     type: LAN8720
     id: eth_phy
     mdc_pin: GPIO23
     mdio_pin: GPIO18
     clk_mode: GPIO0_OUT
     phy_addr: 1
```

2. Alle Wi-Fi-bezogenen Blöcke entfernen (oder auskommentieren):
   - `wifi:`
   - `improv_serial:`
   - `esp32_improv:`
   - Sensor `wifi_signal` unter `sensor:`
   - Textsensor `wifi_info` unter `text_sensor:`

Die Komponenten `api:`, `ota:`, `update:`, `dashboard_import:` und alle anderen, die nicht zu Wi-Fi gehören,
arbeiten über Ethernet ohne Änderung weiter. (Werksfirmware
**1.1.0** enthält `web_server:` nicht mehr — siehe Changelog.)

> **Ethernet und Einrichtung (1.1.0):** eine arbeitende Ethernet-Verbindung erfüllt die
> Netzseite der Einrichtung. Auf der Ethernet-Werksvariante (`config-eth.yaml`) gibt es keinen Schritt BLE / Serial Improv. Das Gerät gilt als
> eingerichtet, sobald es Netzverbindung hat und der API-Schlüssel
> steht (Take control / Übernahme). Das Fenster von **15 Minuten** und das Verhalten
> **aus- und wieder einschalten zum erneuten Öffnen** sind dieselben wie bei Wi-Fi.

> ⚠️ Nach dem Umstellen auf Ethernet verlieren Sie die Wi-Fi-Einrichtung über Improv. Um zurückzugehen, stellen Sie die Wi-Fi-Blöcke wieder her und entfernen Sie den Block `ethernet:`.

### A6. Bereitgestellte Entitäten


<details>
<summary>Zum Aufklappen der vollen Entitätentabelle klicken</summary>

| Entität | Typ | Vorgabe | Beschreibung |
|---|---|---|---|
| ESP Status | Binary Sensor | Eingeschaltet | Verbindungsstatus Wi-Fi / API |
| DI #1 – DI #4 | Binary Sensor | Eingeschaltet | Digitaleingänge 24 V DC (GPIO36/39/34/35) |
| Button #1 – Button #4 | Binary Sensor | Eingeschaltet | Tasten an der Front (PCF8574 #A Pins 0–3) |
| RELAY #1 – RELAY #6 | Switch | Eingeschaltet | SPDT-Relaisausgänge (PCF8574-Pins) |
| LED #2, LED #3 | Switch | Eingeschaltet | Benutzer-LEDs |
| Buzzer | Switch | Eingeschaltet | Piezo-Summer an der Front (PWM, GPIO2) |
| AI 1 – AI 4 | Sensor | Eingeschaltet | Analogeingänge 0–10 V (ADS1115-Kanäle A3 / A2 / A1 / A0) |
| DAC 0-10V | Fan / Output | Eingeschaltet | Analogausgang 0–10 V (MCP4725) |
| 1-Wire Bus 1 Temperature | Sensor | Als Vorgabe aus | DS18B20 an GPIO5 — in YAML Kommentarzeichen entfernen, ausdrückliche Adresse setzen |
| 1-Wire Bus 2 Temperature | Sensor | Als Vorgabe aus | DS18B20 an GPIO4 — in YAML Kommentarzeichen entfernen, ausdrückliche Adresse setzen |
| RTD Temperature 1 | Sensor | Als Vorgabe aus | MAX31865 PT100/PT1000 — in YAML einschalten, Steckbrücken J-RTD/1 setzen |
| RTD Temperature 2 | Sensor | Als Vorgabe aus | MAX31865 PT100/PT1000 — in YAML einschalten, Steckbrücken J-RTD/2 setzen |
| Uptime | Sensor | Eingeschaltet (Diagnose) | Laufzeit des Geräts in Sekunden |
| WiFi Signal | Sensor | Eingeschaltet (Diagnose) | RSSI in dBm |
| ESP32 Temperature | Sensor | Eingeschaltet (Diagnose) | Interne Chiptemperatur |
| Current Time | Text Sensor | Eingeschaltet (Diagnose) | Formatierte RTC-Zeit |
| ESPHome Version | Text Sensor | Eingeschaltet (Diagnose) | Laufende ESPHome-Version |
| IP Address | Text Sensor | Eingeschaltet (Diagnose) | IP-Adresse des Geräts |
| Firmware Update | Update | Eingeschaltet | Entität für Hersteller-OTA (HTTP) |

</details>

### A7. ESPHome-Kompatibilität


- Kleinste ESPHome-Version für Firmware **1.2.0**: **2026.7.0** (`esphome.min_version`)

### A8. Dateien


| Ressource | Link |
|---|---|
| 🛒 Produktseite | [home-master.eu](https://www.home-master.eu/shop/esp32-miniplc-55) |
| 📁 Repository | [GitHub](https://github.com/isystemsautomation/homemaster-dev/tree/site/MiniPLC) |
| 📄 Datenblatt (PDF) | [MiniPLC_Datasheet.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_Datasheet.pdf) |
| 📘 Benutzerhandbuch (PDF) | [MiniPLC_UserManual.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_UserManual.pdf) |
| 📄 UK-PSTI-Erklärung (PDF) | [MiniPLC_PSTI.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_PSTI.pdf) |
| ⚙️ Vorgabe-Firmware (YAML) | [miniplc.yaml](https://github.com/isystemsautomation/homemaster-dev/blob/main/MiniPLC/Firmware/miniplc.yaml) |
| 📝 Changelog | [CHANGELOG.md](Firmware/CHANGELOG.md) |
| 🔧 Schaltpläne | [Schematics/](https://github.com/isystemsautomation/homemaster-dev/tree/site/MiniPLC/Schematics) |
| 🏠 Hersteller | [home-master.eu](https://www.home-master.eu/) |

### A9. Open Source und Lizenzen


HomeMaster wird unter mehr als einer Lizenz veröffentlicht, weil die Teile
verschiedene Herkunft haben. Die Tabelle sagt, welche Lizenz was abdeckt und wo die Bedingungen
stehen.

| Was | Lizenz | Bedingungen |
|---|---|---|
| Hardwareentwurf — Schaltpläne, Leiterplattenlayout, Stückliste | CERN-OHL-W v2 | [`Schematics/LICENSE`](Schematics/LICENSE) · [über die Lizenz](https://opensource.org/license/cern-ohl-w) |
| Unsere ESPHome-Konfiguration — `miniplc.yaml`, `config-eth.yaml` | MIT | [`Firmware/LICENSE`](Firmware/LICENSE) |
| Die kompilierten Firmware-Abbilder — `homemaster-miniplc-firmware.factory.bin`, `homemaster-miniplc-firmware.ota.bin` | GPL-3.0 | [`Firmware/LICENSE.esphome-gpl-3.0`](Firmware/LICENSE.esphome-gpl-3.0) · [voller Text](https://www.gnu.org/licenses/gpl-3.0.en.html) |

#### Warum die Firmware-Abbilder GPL-3.0 sind und das YAML nicht

Die Abbilder werden mit [ESPHome](https://github.com/esphome/esphome) gebaut.
[Die Lizenz von ESPHome](https://github.com/esphome/esphome/blob/dev/LICENSE) teilt
das Projekt nach Sprache: die C++-Laufzeit — der Code, der in das
Abbild kompiliert wird — ist GPL-3.0, die Python-Werkzeuge sind MIT.

Ein kompiliertes Abbild enthält deshalb GPL-3.0-Code, und wir geben es unter
GPL-3.0 weiter. Unsere eigene Konfiguration ist ein eigenes Werk: die YAML-Dateien in
`Firmware/` bleiben MIT, und Sie dürfen sie nehmen, ändern und auf diesen Bedingungen
Ihr eigenes Abbild bauen.

**Zugehöriger Quelltext.** Die hier veröffentlichten Abbilder wurden mit ESPHome
`2026.7.0` aus dem YAML in diesem Ordner gebaut. Der Quelltext von ESPHome selbst liegt unter
<https://github.com/esphome/esphome>. Wir halten keine privaten Patches an ESPHome —
das Abbild ist unverändertes ESPHome plus die daneben veröffentlichte Konfiguration.

#### Home Assistant

Home Assistant steht unter der
[Apache License 2.0](https://home-assistant.io/developers/license/). Wir geben keinen
Home-Assistant-Code weiter. Das Modul spricht mit Home Assistant über
die native ESPHome-API, und das ist eine Schnittstelle, keine Kopie.

ESPHome und Home Assistant sind die Marken ihrer jeweiligen Projekte;
sie hier zu nennen beschreibt die Kompatibilität und beansprucht keine Billigung.

Firmware-Historie: [Firmware/CHANGELOG.md](Firmware/CHANGELOG.md)

### A10. Konformität und Zertifizierung


Das Modul MiniPLC ist CE-gekennzeichnet. **ISYSTEMS AUTOMATION S.R.L.** (Marke HomeMaster®) führt die technische Dokumentation, eine unterzeichnete EU-Konformitätserklärung (DoC) und eine unterzeichnete UK-PSTI-Konformitätserklärung für Großbritannien.

#### Geltende EU-Richtlinien

- **EMV-Richtlinie 2014/30/EU** — EN 55032:2015 + AC:2016-07 + A11:2020 + A1:2020 (Störaussendung Klasse B), EN 55035:2017 + A11:2020 (Störfestigkeit); geprüft von Idvorsky Laboratories Ltd., Belgrad, Serbien.
- **Niederspannungsrichtlinie 2014/35/EU** — EN 62368-1:2020 + A11:2020; Prüfung von Spannungsfestigkeit und Isolation im eigenen Konformitätslabor von ISYSTEMS AUTOMATION S.R.L.
- **RED-Richtlinie 2014/53/EU** — Vorzertifizierung des Funkmoduls (ESP32-Modul) plus EMV auf Produktebene und Prüfung nach EN 300 328.
- **RoHS-Richtlinie 2011/65/EU** — technische Dokumentation nach EN IEC 63000.

#### Konformitätsdokumente

| Dokument | Datei |
|---|---|
| EU-Konformitätserklärung (DoC) | [MiniPLC_DoC.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_DoC.pdf) |
| UK-PSTI-Konformitätserklärung | [MiniPLC_PSTI.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_PSTI.pdf) |
| Datenblatt | [MiniPLC_Datasheet.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_Datasheet.pdf) |
| Benutzerhandbuch | [MiniPLC_UserManual.pdf](https://config.home-master.eu/MiniPLC/Manuals/MiniPLC_UserManual.pdf) |

#### Marke

**HomeMaster®** ist eine eingetragene Unionsmarke von ISYSTEMS AUTOMATION S.R.L., EUTM Nr. 019082911, eingetragen beim EUIPO am 15. Januar 2025.

### A11. Support


| Kanal | Link |
|---|---|
| 🛠️ Offizieller Support | [home-master.eu/support](https://www.home-master.eu/support) |
| 📺 YouTube | [youtube.com/@HomeMaster](https://youtube.com/@HomeMaster) |
| 🛡️ Reddit | [reddit.com/r/HomeMaster](https://reddit.com/r/HomeMaster) |
| 📷 Instagram | [instagram.com/home_master.eu](https://instagram.com/home_master.eu) |
| 🔬 Hackster | [hackster.io/homemaster](https://hackster.io/homemaster) |
| 🐙 GitHub | [isystemsautomation/homemaster-dev](https://github.com/isystemsautomation/homemaster-dev) |

### A13. Klemmenpositionstabellen


Jede Klemme beider Reihen, mit Positionsnummer, Gruppe und Funktion.
Das Bild dazu steht in [4.1 Klemmenplan](#41-klemmenplan).

<details>
<summary>Zum Aufklappen der Klemmenpositionstabellen klicken</summary>

<!-- hm:terminal-map:begin -->

**Obere Reihe** (220Vac | 24Vdc | 1-WIRE/1 | 1-WIRE/2 | RELAY1-6)

| Pos. | Bezeichnung | Gruppe | Funktion |
|-----|-------|-------|----------|
| 1 | L | POWER_AC | AC-Außenleiter (NETZ) |
| 2 | N | POWER_AC | AC-Neutralleiter (NETZ) |
| 3 | V+ | POWER_DC | Eingang 24 V DC |
| 4 | 0V | POWER_DC | Rückleiter 24 V DC |
| 5 | +5V | BUS1 | Versorgung 1-Wire-Bus 1 |
| 6 | D | BUS1 | Daten 1-Wire-Bus 1 |
| 7 | Gnd | BUS1 | Masse 1-Wire-Bus 1 |
| 8 | +5V | BUS2 | Versorgung 1-Wire-Bus 2 |
| 9 | D | BUS2 | Daten 1-Wire-Bus 2 |
| 10 | Gnd | BUS2 | Masse 1-Wire-Bus 2 |
| 11 | NO | RELAY1 | Relais 1 Schließer |
| 12 | C | RELAY1 | Relais 1 gemeinsamer Kontakt |
| 13 | NC | RELAY1 | Relais 1 Öffner |
| 14 | NO | RELAY2 | Relais 2 Schließer |
| 15 | C | RELAY2 | Relais 2 gemeinsamer Kontakt |
| 16 | NC | RELAY2 | Relais 2 Öffner |
| 17 | NO | RELAY3 | Relais 3 Schließer |
| 18 | C | RELAY3 | Relais 3 gemeinsamer Kontakt |
| 19 | NC | RELAY3 | Relais 3 Öffner |
| 20 | NO | RELAY4 | Relais 4 Schließer |
| 21 | C | RELAY4 | Relais 4 gemeinsamer Kontakt |
| 22 | NC | RELAY4 | Relais 4 Öffner |
| 23 | NO | RELAY5 | Relais 5 Schließer |
| 24 | C | RELAY5 | Relais 5 gemeinsamer Kontakt |
| 25 | NC | RELAY5 | Relais 5 Öffner |
| 26 | NO | RELAY6 | Relais 6 Schließer |
| 27 | C | RELAY6 | Relais 6 gemeinsamer Kontakt |
| 28 | NC | RELAY6 | Relais 6 Öffner |

**Untere Reihe** (AI 0-10V | AO 0-10V | RTD/1 | RTD/2 | DI 24Vdc | RS-485)

| Pos. | Bezeichnung | Gruppe | Funktion |
|-----|-------|-------|----------|
| 1 | GND | ANALOG_INPUT | Gemeinsamer Rückleiter für AI1-AI4 |
| 2 | AI1 | ANALOG_INPUT | Analogeingang 1, 0-10 V |
| 3 | AI2 | ANALOG_INPUT | Analogeingang 2, 0-10 V |
| 4 | AI3 | ANALOG_INPUT | Analogeingang 3, 0-10 V |
| 5 | AI4 | ANALOG_INPUT | Analogeingang 4, 0-10 V |
| 6 | AO | ANALOG_OUTPUT | Analogausgang, 0-10 V |
| 7 | GND | ANALOG_OUTPUT | Rückleiter Analogausgang |
| 8 | 1 | RTD1 | RTD 1 Klemme 1 |
| 9 | 2 | RTD1 | RTD 1 Klemme 2 |
| 10 | 3 | RTD1 | RTD 1 Klemme 3 |
| 11 | 4 | RTD1 | RTD 1 Klemme 4 |
| 12 | 1 | RTD2 | RTD 2 Klemme 1 |
| 13 | 2 | RTD2 | RTD 2 Klemme 2 |
| 14 | 3 | RTD2 | RTD 2 Klemme 3 |
| 15 | 4 | RTD2 | RTD 2 Klemme 4 |
| 16 | GND | DI1 | Rückleiter DI1 |
| 17 | I.1 | DI1 | Eingang DI1 |
| 18 | GND | DI2 | Rückleiter DI2 |
| 19 | I.2 | DI2 | Eingang DI2 |
| 20 | GND | DI3 | Rückleiter DI3 |
| 21 | I.3 | DI3 | Eingang DI3 |
| 22 | GND | DI4 | Rückleiter DI4 |
| 23 | I.4 | DI4 | Eingang DI4 |
| 24 | COM | RS485 | Signalbezug RS-485 |
| 25 | B | RS485 | RS-485 Daten - |
| 26 | A | RS485 | RS-485 Daten + |

**Anschlüsse und Serviceschnittstellen**

| Id | Type | Note |
|----|------|------|
| ETHERNET | RJ45 |  |
| SD card |  |  |
| USB-C |  |  |
| ANTENNA | SMA |  |
| DISPLAY |  | Anzeige auf der Platine; vier Tasten, in der Werksfirmware an nichts gebunden |

**Hinweise zum Gehäuse**

- Analogeingänge teilen ein GND, zuerst aufgedruckt.
- EIN Analogausgang (AO + GND), nicht zwei.
- Zwei 1-Wire-Busse auf getrennten Blöcken, 1-WIRE/1 und 1-WIRE/2.
- Zwei Versorgungen, 230 V AC oder 24 V DC.
- Einziges Modul der Reihe mit Ethernet.

<!-- hm:terminal-map:end -->

</details>


### A14. RTD-Steckbrücken


Sensortyp (PT100 oder PT1000) und Anschlussart (2-, 3- oder 4-Leiter) setzen
die Steckbrücken J-RTD/1 und J-RTD/2 auf der Platine. Den Sensor selbst zu verdrahten ist
[4.6 RTD-Eingänge](#46-rtd-eingänge); die Kanäle in YAML einzuschalten ist
[6.5 RTD-Eingänge einschalten](#65-rtd-eingänge-einschalten).

<details>
<summary>Zum Aufklappen der Steckbrückentabellen klicken</summary>

> **Chip-Select folgt der Beschriftung auf dem Gehäuse, nicht dem Netznamen.** Klemmenblock **RTD/1**, mit Steckbrückenblock **J - RTD/1**, antwortet auf **GPIO3**. Klemmenblock **RTD/2**, mit **J - RTD/2**, antwortet auf **GPIO1**. Die Netze im Schaltplan heißen `CS_RTD1` (GPIO1) und `CS_RTD2` (GPIO3) — umgekehrt zum Aufdruck. Richten Sie sich nach der Beschriftung auf dem Gehäuse. Beide Kanäle werden als **PT100, 2-Leiter** ausgeliefert.
>
> **Korrektur (2026-12-16).** Frühere Fassungen dieser Seite, und die ESPHome-Beispiele darin, setzten `rtd_1` auf GPIO1 und `rtd_2` auf GPIO3. Mit dieser Einstellung liest ein Sensor an RTD/1, konfiguriert mit `cs_pin: GPIO1`, den anderen Kanal, an dem nichts hängt. Das Log zeigt dann `RTDIN- < 0.85 x V_BIAS (FORCE- open)`, `REFIN- > 0.85 x V_BIAS`, `RTD High Threshold` und `0xFFFF`, und die Temperatur ist `nan`. Haben Sie ein früheres Beispiel kopiert, tauschen Sie die zwei `cs_pin`-Werte und ergänzen Sie `rtd_wires: 2`.

Die MiniPLC enthält **zwei RTD-Schnittstellenbausteine MAX31865** zum direkten Anschluss von **Sensoren PT100 und PT1000** in **2-, 3- oder 4-Leiter**.

Die RTD-Steckbrücken sitzen auf der **Feld-/RTD-Eingangsstufe** jedes Kanals (**J - RTD/1**, **J - RTD/2**). Jeder Block hat acht Positionen **J1–J8**. Werksvorgabe ist **PT100** und **2-Leiter** an beiden Kanälen. Nutzen Sie die Tabelle unten, wenn Sie Sensortyp oder Anschlussart ändern.

![RTD-Steckbrückenblöcke](https://config.home-master.eu/MiniPLC/Images/jumpers.png)

*RTD-Steckbrückenblöcke.*

##### Werkskonfiguration (wie ausgeliefert)

Beide Kanäle: **PT100, 2-Leiter**.

| Steckbrücke | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Zustand | **ON** | **ON** | **OFF** | **OFF** | **ON** | **ON** | **OFF** | **ON** |

##### Steckbrückenlogik (je Kanal, J-RTD/1 und J-RTD/2)

| Modus | J1 | J2 | J3 | J4 | J5 | J6 | J7 | J8 |
|---|---|---|---|---|---|---|---|---|
| **PT100** | — | ON | OFF | — | — | ON | OFF | — |
| **PT1000** | — | OFF | ON | — | — | OFF | ON | — |
| **2-Leiter** | ON | — | — | OFF | ON | — | — | ON |
| **3-Leiter** | OFF | — | — | ON | OFF | — | — | ON |
| **4-Leiter** | OFF | — | — | OFF | ON | — | — | OFF |

Die Steckbrücken **J1, J4–J5 und J8** wählen die Anschlussart. Die Steckbrücken **J2–J3 und J6–J7** wählen den Sensortyp. Das volle Muster muss zusammenpassen.

##### Klemmenzuordnung (je RTD-Block)

| Klemme | Signal | Genutzt von |
|---|---|---|
| 1 | FORCE− | nur 4-Leiter |
| 2 | RTDIN− | jede Art |
| 3 | RTDIN+ | jede Art |
| 4 | FORCE+ | 3- und 4-Leiter |

##### Welche Klemmen Sie nutzen

| Art | Klemmen | Wie der Sensor darauf liegt |
|---|---|---|
| 2-Leiter | **2 und 3** | Ein Leiter an jede. J1 und J8 verbinden die FORCE-Pins auf der Platine mit den RTDIN-Pins, deshalb bleiben die Klemmen 1 und 4 leer. |
| 3-Leiter | **2, 3 und 4** | Die zwei Leiter an einem Ende des Sensors gehen an **3 und 4**; der einzelne Leiter am anderen Ende geht an **2**. Klemme 1 bleibt leer — J8 verbindet sie weiter mit Klemme 2. |
| 4-Leiter | **1, 2, 3 und 4** | Zwei Leiter an jedem Ende: ein Ende an **1 und 2**, das andere an **3 und 4**. |

> **Korrektur (2026-12-17).** Bis zu dieser Revision lief die Tabelle oben
> andersherum — Klemme 1 als FORCE+ — und die Abbildung zeigte einen
> 3-Leiter-Sensor an den Klemmen 1, 2 und 3. Die Reihenfolge wurde aus
> der Fertigungsnetzliste zurückgelesen: Klemme 1 ist Pin 9 des Bausteins und Klemme 4
> sein Pin 5, und der Steckbrückenblock bestätigt, welches Paar welches ist, weil
> J8 die Klemmen 1 und 2 überbrückt und die Steckbrücke ist, die bei
> 3-Leiter gesteckt bleibt. Ein 2-Leiter-Sensor ist nicht betroffen: er nutzt die mittleren zwei
> Klemmen so oder so, deshalb blieb das unbemerkt. Haben Sie einen
> 3- oder 4-Leiter-Sensor nach einer früheren Fassung dieser Seite verdrahtet, setzen Sie ihn um.

##### Sensortyp oder Anschlussart ändern

1. MiniPLC ausschalten.
2. Steckbrücken J1–J8 nach der Logiktabelle oben setzen.
3. ESPHome-YAML für Sensortyp und Referenzwiderstand aktualisieren, und `rtd_wires` setzen (2, 3 oder 4):
   - **PT100** (Werks-Steckbrücken): `rtd_nominal_resistance: 100 Ω` und `reference_resistance: 400 Ω`.
   - **PT1000** (J2/J3 und J6/J7): die Steckbrücken legen 3,6 kΩ in Reihe mit dem Referenzwiderstand 400 Ω — R1 400 Ω plus R2 3,6 kΩ für Kanal 1, R3 und R4 für Kanal 2. Setzen Sie `rtd_nominal_resistance: 1000 Ω` **und** `reference_resistance: 4000 Ω`.
4. Einschalten und die Temperaturwerte prüfen.

**Durch die Hardware festgelegt:** Baustein MAX31865, SPI-Pins, CS-Pins (Block RTD/1 = GPIO3, Block RTD/2 = GPIO1), Netz der Referenzwiderstände, Klemmenreihenfolge.

**In YAML einstellbar:** Sensortyp (`rtd_nominal_resistance` + passendes `reference_resistance`), Anschlussart (`rtd_wires: 2/3/4`), Abfrageintervall, Filter, Alarmschwellen.

</details>


---

## Hersteller

<!-- hm:manufacturer:start -->
**ISYSTEMS AUTOMATION S.R.L.** (Marke HomeMaster®)  
**Sitz:** Str. Domnisori, Nr. 81, Bl. 62, Scara A, Etaj 3, Ap. 12, 100284 Ploiesti, Jud. Prahova, Romania  
**Büro / Kontaktadresse:** Str. Diligentei 18, 100575 Ploiesti, Jud. Prahova, Romania  
**CUI / USt-IdNr.:** RO 21537032  
**EUID:** ROONRC.J2007000919293  
**Tel.:** +40 747 757 798  
**Website:** [https://www.home-master.eu](https://www.home-master.eu)
<!-- hm:manufacturer:end -->
