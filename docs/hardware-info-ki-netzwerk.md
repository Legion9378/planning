# Hardware-Info KI-Netzwerk

Stand: 2026-12-09; Owner-Bestätigungen vom 2026-10-07 und 2026-12-09 im gemeinsamen Memory-Review.

## Zweck und Nachweisgrenze

Diese Datei ist der zentrale, bei Bedarf zu ladende Kurzverweis für die bestätigte Hardware-Rollenplanung des KI-Netzwerks. Sie ergänzt [Hardware und OS-Stand](hardware-und-os-stand.md) und [Node-Rollen und Architekturregeln](ki-netzwerk-node-rollen.md). Bei abweichenden älteren Rollenangaben gilt diese Owner-Bestätigung.

Eine bestätigte Rolle ist keine Behauptung, dass das Gerät eingerichtet, erreichbar oder sein Dienst produktiv in Betrieb ist. Vor Eingriffen Hostname/IP, OS, SSH-Zugang, Dienste und Datenträger live prüfen. Nicht das Betriebssystem aus einem Gerätenamen ableiten. Historische Modell-/Softwarekandidaten nicht ohne Prüfung installieren.

## Bestätigte Rollen

| Gerät | Rolle / Planungsstand | Einschränkung |
| --- | --- | --- |
| Pi 4 Webserver | Webserver | Rolle bestätigt; Dienste und Erreichbarkeit hier nicht neu geprüft. |
| Zweiter Pi 4 / `nas-pi` | NAS; Adminuser `nas` | Frühere OMV8-/OMV-Extras-Installation im Betriebs-Skill dokumentiert. Laut Björn gebootet; ausschließlich Systemdisk angeschlossen, zusätzliche Datenplatten fehlen noch. |
| RK3588 | Eigene Hermes-Agent-Instanz für CJ | Kein allgemeines Modell-Backend auf diesem Node aus der Rolle ableiten. |
| Pi 5 / 8 GB | EXO-Cluster-Koordinator / Verwalter, kein Modell-Worker | Rolle am 09.12.2026 von Björn bestätigt; **keine Behauptung, dass EXO auf dem Pi bereits eingerichtet oder in Betrieb ist**. Die frühere bedingte Offenheit der Pi-5-Rolle ist damit überholt. Nicht für Audio-Workloads vorgesehen. Der PCIe-Anschluss ist durch ein Dual-NVMe-Board belegt; PCIe-HAT-/Beschleunigeroptionen daher nicht als frei verfügbar annehmen. |
| BMAX B1 Pro / Gemini Lake N4000 | FalkorDB bei Bedarf | Bedarfs-/Planungskandidat, kein Installationszwang oder Nachweis eines laufenden FalkorDB-Dienstes. |
| Jasper Lake N5105 / Toolserver | Tool-/Script-Server als bisheriger Rollenplan | Björn kennt unter den 5000er-Rechnern nur den N5105; die ältere N5109-Angabe ist eine Verwechslung. Konkrete CPU und Rolle bei Zugriff prüfen; EXO-/Coral-Testkontext ist noch keine Worker-Freigabe. |
| BMAX B6 Pro | Rolle offen | ComfyUI-CPU ist nur eine Möglichkeit, kein beschlossener Auftrag. |
| Mac Mini | Semi-autonomer Coder | Kein NAS; eigenes Scheduling und eventuell OpenCode sind Planungsbestandteile, keine hier nachgewiesene Umsetzung. |
| NUC und Ryzen | Modellserver | Laut Björns älterer Angabe ist der NUC mit einem i3-8109U ausgestattet; keine aktuelle Live-Prüfung dieses Geräts. Modelle, Runtime und Kapazität anhand der realen Geräte prüfen; kein neu bestätigter Inferenz-/Betriebsnachweis. |

## Administration und physische Ausstattung

- Josie ist als Netzwerk-/Systemadmin mit Einrichtung, Pflege und Wartung beauftragt; `nas-pi` gehört ausdrücklich zum Netzwerk.
- Außer Laptop und mobilen Geräten sind keine zusätzlichen Bildschirme/Tastaturen für die übrigen Rechner vorhanden: SSH/headless-first und real verfügbaren Recovery-Weg prüfen.
- Adminauftrag ersetzt nicht die konkrete Freigabe destruktiver, sicherheitskritischer oder produktionsrelevanter Änderungen.
- Für NAS-Datenplatten zuerst Anschluss, Modell/Seriennummer/Größe und Storage-Plan klären; Systemdisk nicht als freie Datenplatte behandeln.
- Passwörter nicht in Hardware-/Wiki-Dateien speichern.
- Diese Datei wird bei Netzwerk-/Hardwareaufgaben referenziert; die vollständige Rollenliste gehört nicht zusätzlich in das globale Prompt-Memory.

## Quellen und verwandter Kontext

- Björns Bestätigung im Memory-Review am 2026-10-07: „Wenn CJ als Company erstellt wird, wäre der Pi5 auch offen. Der Rest stimmt soweit!“; Freigabe zur eigenen Hardware-Info-Datei. Diese damalige Pi-5-Bedingung wurde am 09.12.2026 durch Björns ausdrückliche Bestätigung der EXO-Koordinatorrolle ersetzt.
- Björns Korrektur im Memory-Review am 09.12.2026: unter den 5000er-Rechnern nur Jasper Lake N5105, kein ihm bekannter N5109. Die NUC-Angabe i3-8109U stammt aus seiner älteren Aussage in `GPT Export/all_conversations_extracted/112_Z-Image Turbo Erklärung__69965d96.md` (User-Beitrag, Zeile 233); auf dem lokalen HP `work` wurde am 09.12.2026 ein i7-8565U live gelesen. Die NUC-CPU wurde nicht live abgefragt.
- [Hardware und OS-Stand](hardware-und-os-stand.md): weitere Spezifikationen, OS-/Netzwerk-/NAS-Hinweise mit ihrem jeweiligen Nachweisstand.
- [KI-Netzwerk Node-Rollen](ki-netzwerk-node-rollen.md): weitere Architektur- und historische Abgrenzungsregeln.
- [Headless-Betrieb in der LLM-Wiki](../../llm-wiki/kb/lokale-agent-services-und-jobflow-templates.md).

Keine Geräte, Dienste oder Datenträger wurden bei Erstellung dieser Datei verändert. Keine neue SSH-/Live-Prüfung ausgeführt.
