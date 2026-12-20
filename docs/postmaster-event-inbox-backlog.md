# Postmaster Event Inbox - Backlog

Stand: 2026-06-23
Quelle: `/home/work/Archiv_entpackt/KI 2/Chathistory/chatgpt-pi-mono-und-openclaw-2026-05-07T02-40-14-311Z.md`

## Status

**Verworfen / nicht weiterverfolgen.**

Die Idee entstand im alten OpenClaw-/Hermes-VPS-Modell. Mit Conduit als direktem mobilen und Desktop-Interface für Hermes-Agent ist diese separate Postmaster-/Event-Inbox-Schicht nicht mehr erforderlich.

## Keine Ollama-Bindung

Ollama wird nicht als Kernpfad vermerkt, da Bjoern voraussichtlich nicht mehr auf Ollama setzen wird. Alle Loader-/Runtime-Ideen bleiben provider- und runtime-offen.

## Spaetere Architekturidee

```text
Event Source
  -> Inbox
  -> Postmaster Analyse
  -> Outbox / Routing
```

## Kategorien

- `Errors & Warnings`: sofortige oder priorisierte Meldungen
- `Events`: normale Statusmeldungen
- `Summaries`: Daily / Weekly / Monthly
- `Metrics`: nur fuer groessere Auswertungen, nicht fuer Kurzbriefings

## Gruppierung

Events werden spaeter nach Kategorie, Projekt, Job und Step gruppiert. Chronologie bleibt innerhalb eines Jobs erhalten, aber die globale Darstellung soll nicht als chaotischer Zeitstream erscheinen.

## CJ/Josie-Regel

CJ/Josie bekommt keine rohe Eventflut. Falls ein Postmaster gebaut wird, liefert er verdichtete, strukturierte Briefings.

## Offene Punkte fuer spaeter

- Event-Schema finalisieren
- Routing-Ziele definieren
- Briefing-Frequenzen definieren
- Fehler-/Warnungs-Eskalation definieren
- Integration in Hermes-Agent/KI-Netzwerk erst nach Stabilisierung
