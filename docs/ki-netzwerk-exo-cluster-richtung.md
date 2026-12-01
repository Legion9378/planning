# KI-Netzwerk: EXO-Cluster-Richtung, Bot-Armee und Rollen

Stand: 2026-12-01  
Status: Planungsregel (Chat-Export `Sharded-Cluster-mit-i5-und-Ryzen.md` mit Korrekturen)

## Cluster-Architektur

Der Hardware-Cluster wird aufgebaut mit **EXO** über mehrere Rechner. Stärkere Prozessoren übernehmen Worker-Arbeit unabhängig vom RAM. Der Raspberry Pi 5 ist im EXO-Verbund, aber nur als **Verwaltung / Non-Worker**.

## Lokale Runtimes

Auf dem HP EliteBook wird aktuell **Llama.app + Kolibri** genutzt. Für das KI-Netzwerk wird **EXO** eingesetzt.

## Bot-Armee statt Sub-Agent-Infrastruktur

Anstelle von Sub-Agenten für Infrastruktur-Aufgaben wird eine **Bot-Armee** über Hermes Agent genutzt. Die Delegation erfolgt über den **Hermes-eigenen Bot-Gruppenchat**.

## Rollen

- **CJ** und **Daphne** tauchen wieder auf.
- **Default-Profil** = **Josie** (aktives Profil).

## Zukünftige Hermes-Installation

Offen: Entweder Umzug dieser Hermes-Installation ins KI-Netzwerk (mehrere Bots machen zweite Hermes-Instanz unnötig) oder HP bleibt und schwere Arbeit wird auf Modellserver ausgelagert, Tools und Datenbanken auf weiteren Rechnern bereitgestellt.

## Nicht genutzt

- **OpenClaw** wird nicht genutzt (Entscheidung aus dem Chat bleibt bestehen).
- **Paperclip** wird nicht genutzt; nur als Anhaltspunkt für Company-Metapher.

## Quelle

Chat-Export `/home/work/Local-git/GPT Export/Sharded-Cluster-mit-i5-und-Ryzen.md` (verarbeitet als `content/notes/gpt-export-sharded-cluster-besprechung.md`).