# Hardware und OS-Stand

Stand: 2026-06-27

Diese Datei sammelt den aktuellen Hardware- und Betriebssystemstand. Aeltere Chat-History-Dateien koennen Schreibfehler, alte RAM-Werte, alte Rollen oder veraltete OS-Annahmen enthalten.

## Aktuelle Arbeitsgeraete und Nodes

Aktuelle Owner-Bestätigung der Rollen und bedingte Pi-5-Zuweisung: [Hardware-Info KI-Netzwerk](hardware-info-ki-netzwerk.md). Diese kompakte Datei bei Rollenfragen zuerst laden; ältere Angaben hier nicht als neuen Live-Nachweis lesen.

### HP EliteBook 830 G6

- Aktueller Laptop, auf dem Hermes/Codex betrieben wird.
- Wurde urspruenglich mit 16 GB RAM verkauft.
- Ist mittlerweile auf 32 GB RAM aufgeruestet.
- Die interne SSD ist ausgefallen.
- Aktuelle Systemplatte: externe USB-HDD mit 2 TB.
- Calibre muss wieder installiert werden; Nutzung erfolgt als GUI-Tool.

### Pi 4 Webserver

- Rolle: Webserver.
- Owner-Review 2026-10-07: WordPress-basierte Website weiterhin geplant; Gitea kann eventuell wieder auftauchen; Nextcloud nur „vielleicht“, nicht gesetzt. „GTA“ wurde mit Björn ausdrücklich als Gitea geklärt.
- Öffentliche Erreichbarkeit/`watcion.eu`: bisherige offene Planung, in diesem Review keine neue Festlegung. Der ältere Hinweis auf einen damals ausstehenden Funnel-Test ist historisch, kein aktueller technischer Zustandsnachweis; privaten Dashboard-/Conduit-Zugang davon trennen.
- Keine KI-Instanz.

### Zweiter Pi 4 NAS

- Hostname: `nas-pi`.
- Admin/User fuer Setup: `nas`.
- Rolle: NAS, OMV-basiert.
- Review 2026-10-07: Björn bestätigt `nas-pi` als gebooteten Teil des betreuten Netzwerks; außer der Systemdisk sind noch keine Datenträger angeschlossen. Das ist Owner-Auskunft, kein neuer SSH-/Live-Check.
- Frühere Installation von OMV8 + OMV-Extras ist im Betriebs-Skill `local-agent-service-operations` dokumentiert; aktuelle Paket-/Dienstversionen vor Eingriffen live prüfen.
- Josies Auftrag umfasst Einrichtung, Pflege und Wartung als Netzwerk- und Systemadmin. Das ist keine pauschale Freigabe destruktiver Storage-, sicherheitskritischer oder produktionsrelevanter Änderungen.
- Soll spaeter USB-Festplatten zusammenfassen und fuer bestimmte Aufgaben/Freigaben bereitstellen.
- Keine aktive KI-Rolle.
- Passwoerter werden nicht in Planning/KB dokumentiert.
- Datenplatten, Pools und Freigaben erst nach Anschluss, eindeutiger Datenträgeridentifikation und abgestimmtem Storage-Plan einrichten; die Systemdisk nicht als verfügbare Datenplatte behandeln.

### RK3588-Rechner

- 8 GB RAM.
- Rolle: eigene Hermes-Agent-Instanz für CJ, ohne Modell-Backend.
- Ubuntu 22.04 bleibt installiert.
- Grund: vorinstallierte und zusätzlich installierte Tools für die Rockchip-NPU.
- NPU bleibt Prüfkontext für Spezialaufgaben, keine gesetzte LLM-Beschleunigung.

### HP EliteBook 830 G6 (Josie)

- 32 GB RAM, Xubuntu 26.04 LTS.
- Lokale Runtimes **Llama.app + Kolibri**; Default-Profil = Josie.

### Pi 5 8 GB

- Frühere Rolle: Orchestrator fuer die selbstgebaute Paperclip-Alternative mit eigenem Agentic-Layer und CJ-CEO-Struktur. Owner-Korrektur 2026-10-07 hatte die Pi-5-Rolle noch bedingt offengelassen. **Neu bestaetigt am 09.12.2026:** Pi 5 soll EXO-Cluster-Koordinator/Verwalter (Non-Worker) werden; keine Aussage ueber bereits eingerichteten oder laufenden EXO-Betrieb. Massgeblich ist [Hardware-Info KI-Netzwerk](hardware-info-ki-netzwerk.md).
- 8 GB RAM.
- Kein Modellrunner unter aktueller RAM-Regel.

### BMAX B1 Pro / Gemini Lake N4000

- 8 GB RAM.
- Systemdisk: ca. 370-380 GB.
- Rolle: FalkorDB-Kandidat/-Host fuer Graph-/Vector-nahe Knowledge-/Memory-Aufgaben.
- Zur eindeutigen Abgrenzung vom BMAX B6 Pro ueber `BMAX B1 Pro` oder `Gemini Lake N4000` benennen.
- Kein Modellrunner unter aktueller RAM-Regel.
- Alte Angaben von ca. 470-480 GB Systemdisk waren eine fehlerhafte Erkennung und sind verworfen.

### Intel N5105 / Jasper-Lake-Toolserver

- 8 GB RAM.
- Rolle: Tool- und Script-Server.
- Owner-Korrektur 09.12.2026: Unter den 5000er-Rechnern kennt Bjoern nur Jasper Lake N5105; die fruehere N5109-Zuordnung war eine Verwechslung. Tool-/Script-Server ist ein bisheriger Rollenplan, keine live gepruefte CPU oder Freigabe fuer EXO-Modelllast. Coral Dual TPU im M.2-E-Key ist noch zu testen.
- Kein Modellrunner unter aktueller RAM-Regel.

### BMAX B6 Pro

- Rolle: aktuell keine feste Rolle.
- Moeglicher Kandidat: ComfyUI-CPU-Host.
- Konkrete Nutzung spaeter gegen RAM, CPU-Geschwindigkeit, Strom, Kuehlung und Wartbarkeit pruefen.

### Mac Mini Late 2012

- Kein NAS.
- Rolle: semi-autonomer Coder mit eigenem Scheduler, vielleicht OpenCode.
- RAM: 16 GB.
- Interner Speicher: vermutlich 2x 4 TB SATA SSD.
- Nicht Metal-faehig; keine Exo-/MLX-/Apple-Silicon-Rolle.

### NUC und Ryzen/Risen

- Rolle: parallel laufende Modellserver.
- Konkrete Modellzuweisungen spaeter nach Runtime, RAM, Performance und Rollenbedarf festlegen.

### iPad Air 5. Generation

- M1-Chip.
- RAM: standardmaessig 8 GB.
- Speichergoesse aktuell nicht sicher notiert.
- Relevant fuer iPad-Workflows wie GarageBand, iMovie, Dateiaustausch und mobile Arbeit.

### Coral Dual TPU

- Vorhandenes oder moeglicherweise nutzbares Zusatzmodul.
- Aktuell keine gesetzte Rolle.
- Nur als Pruefkontext fuer spaetere Spezialbeschleunigung fuehren; keine Annahme, dass LLM-, RWKV- oder RNN-Workloads damit praktisch beschleunigt werden.

## OS-Regel

- Soweit nicht anders notiert, laufen die Ubuntu-Server- und Xubuntu-Systeme auf 26.04.
- Ausnahmen:
  - RK3588-Rechner bleibt auf Ubuntu 22.04 wegen Rockchip-NPU-Tools.
  - lokaler Webserver laeuft unter YunoHost.

## Netzwerk-Grundtopologie

Stand laut Bjoern am 09.12.2026 bestaetigt, nicht vor Ort live geprueft:

- FRITZ!Box 7690: Mesh-Master, DSL-Modem/Router und DHCP-Server im Heimnetz am 175-Mbit-Anschluss; HP per WLAN daran (aktuelle Owner-Bestaetigung vom 09.12.2026).
- Heimrouter unter `fritz.box` bzw. `192.168.178.1`: am 27.11.2026 ueber die Weboberflaeche live bestaetigt; die IP am 09.12.2026 von Bjoern erneut bestaetigt, aber nicht erneut live geprueft. **Vor Netzwerkeingriffen Adresse und Zielsystem live pruefen.** Keine Router-Zugangsdaten oder daraus abgeleitete Varianten in Planung/Memory speichern.
- FRITZ!Box 7490: drahtloser Mesh-Knoten, knapp unter 10 m Luftlinie mit weitgehend freier Sicht/Holztuer zur 7690; keine LAN-Verbindung zwischen den Boxen. NAS per LAN an der 7490.
- YuLinca G082S: unmanaged Gigabit-Switch auf Standardeinstellungen; SFP bleibt frei. RJ45-Uplink zur 7490 und weitere stationaere Rechner an den acht Ports sind **geplant**, nicht als verkabelt bestaetigt.
- Verkehr zwischen HP und NAS/7490-Seite passiert die Funkstrecke. Nach Anschluss des Switches koennen Geraete auf der 7490-Seite lokal kabelgebunden kommunizieren; das ist keine bestaetigte aktuelle Verkabelung.
- Alte NanoCluster-/Storage-/Pi400-/Sipeed-Rollen aus der frueheren Grundtopologie-Quelle sind verworfen.


## Zeitbasis / NTP

- Interne Standard-Zeitquelle im Heimnetz: FRITZ!Box über `fritz.box`.
- KI-/Server-Nodes sollen fuer interne Konsistenz dieselbe Zeitquelle verwenden, statt jeweils direkt unterschiedliche externe NTP-Pools zu nutzen.
- Fuer Logs, Agent-/Event-Reihenfolgen, Container-Healthchecks und Debugging ist eine konsistente interne Zeitbasis wichtiger als eine minimale konstante Abweichung zur externen UTC.
- Externe Zeitkritik separat pruefen: TLS-Zertifikate, signierte Tokens, externe APIs mit strikten Zeitfenstern und Transaktions-/Finanzsysteme.
- Quelle: Chat-History `chatgpt-unterschiede-ubuntu-22-04-24-04-2026-05-07T01-48-59-481Z.md`; nur NTP-Teil uebernommen, restliche First-Boot-/AGI-/Docker-Checkliste verworfen.

## Funkumgebung / Altbau-Notiz

- In Bjoerns Gebaeude koennen Metallputzmatten wie teilweise Faraday-Strukturen wirken.
- Besonders 2,4-GHz-Funk kann dadurch gestoert werden: Bluetooth, WLAN 2,4 GHz, Funkmaeuse/-tastaturen, Zigbee/Smart-Home und aehnliche Geraete.
- Mikrowellen und andere stoerende Funk-/Elektroquellen koennen 2,4 GHz zusaetzlich belasten.
- Wenn moeglich 5-GHz-/Mesh-WLAN bevorzugen; 2,4 GHz nur dort nutzen, wo Reichweite wichtiger ist als Stabilitaet/Durchsatz.
- Bei Headset-, Tablet-, Voice- oder Smart-Home-Problemen Funkumgebung und Bandwahl mitpruefen.

## Veraltete Annahmen

- Chat-History `chatgpt-gpu-offloading-optimierung` enthaelt aeltere Rollen-/RAM-Annahmen wie zwei 32-GB-Worker, N5105 als Chatserver, Pi400 als festes Kommunikationsgateway und LocalAI-/GPU-Offloading-Planung. Diese Angaben sind historisch und werden nicht gegen den aktuellen Hardwarestand uebernommen.
- `HP EliteBook 820` war ein laengerer Schreibfehler; gemeint ist das HP EliteBook 830 G6.
- Mac Mini als NAS ist ueberholt.
- Alte 4-GB-RAM-Angaben fuer den Mac Mini sind ueberholt.
- Xubuntu/Ubuntu-Server-24.04-Annahmen aus aelteren Chat-History-Dateien sind nicht der aktuelle Standard.
- VPS fuer dauerhaft online laufenden Hermes-Agent ist gestrichen, um Extrakosten zu sparen.

## Heimnetz-Namensaufloesung und DHCP

Quelle: Chat-History `chatgpt-lan-scanner-fur-ubuntu-2026-05-07T01-31-16-958Z.md`.

- Primaere Namensquelle im Heimnetz ist die FRITZ!Box.
- Geraete sollen sinnvolle Hostnames bekommen und im Alltag ueber `hostname.fritz.box` angesprochen werden.
- IP-Adressen sind Fallback/Diagnosewert, nicht die eigentliche Identitaet eines Nodes.
- Statische IPs werden nicht als Default erzwungen; sie kommen nur bei echtem Bedarf zum Einsatz.
- Bjoerns Wartungsstrategie gegen IP-Wechsel sind sehr lange DHCP-Leases in der FRITZ!Box.
- Korrektur: Mit FRITZ!Box 7690 und aktuellem FRITZ!OS sind nicht mehr 10000 Tage, sondern maximal 3650 Tage DHCP-Lease moeglich, also knapp 10 Jahre.
- SSH-/Service-Konfigurationen sollen bevorzugt Hostnames verwenden; konkrete IPs nur als Fallback dokumentieren.

