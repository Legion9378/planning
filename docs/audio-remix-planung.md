# Audio-Remix Planung

## Private Remix-Projekte

**Status (Owner-Entscheidung 09.12.2026): Musikbereich insgesamt stillgelegt.** Das umfasst diese private Audio-Remix-Planung und die bisherigen/aktuellen Musiktests auf dem HP: keine weiteren Tests, Modellläufe oder Umsetzung in diesem Bereich starten. Wiederaufnahme erst nach erneuter Entscheidung, wenn stärkere Hardware oder ein für die Musikaufgaben tatsächlich geeigneter Grafikbeschleuniger verfügbar ist. Die nachfolgenden Ideen sind historischer Planungsstand, **kein aktiver Umsetzungsauftrag**. Diese Dokumentation stoppt oder deaktiviert keine laufenden Dienste; bei der lesenden Prüfung am 09.12. wurden keine Prozesse mit den geprüften Musik-/Remix-Stichworten gefunden.

**Zweck:** Kreativ-Projekte zur Musikbearbeitung und Genre-Transformation

### Anwendungs-Szenarien
- **Klassische Stücke → Country-Version**
- **Klassische Stücke → Reggae-Version** 
- **Klassische Stücke → Techno-Version**
- **Ältere Lieder mit Gesang → Vocal-Ersetzung durch Instrumente**
  - Elektrische Geige
  - Dudelsack
  - Saxophon

### Technische Anforderungen
- **Stimm-Separation:** Gesang von Instrumenten trennen
- **MIDI-Transkription:** Melodien in MIDI-Format konvertieren
- **Genre-Transfer:** Stilistische Umwandlung der Musik
- **Instrument-Ersetzung:** Gesang durch gewählte Instrumente ersetzen

### Hardware-Plattform
- **Nicht mehr:** NanoCluster oder Pi5 für Audio-Workloads
- **Pi5 Rolle:** Exo-Cluster-Verwalter (nicht für Audio)
- **Coral Dual TPU:** Nicht auf Pi5 möglich (M2-GPIO-HATs ohne E-Key)
- **Alternative:** Dedizierte Audio-Workstation oder zukünftige Lösung

### Modelle und Tools
- **Stem-Separation:** Demucs oder ähnliche Modelle
- **MIDI-Transkription:** Onsets & Frames, CREPE
- **Genre-Transfer:** Spezialisierte Modelle je nach Zielgenre
- **Instrument-Synthese:** VST/Soft-Synth Integration

### Umsetzungspfad
1. Audio-Analyse und Stimm-Trennung
2. MIDI-Extraktion der Melodien
3. Genre-spezifische Bearbeitung
4. Instrument-Ersetzung und Mixing
5. Finale Audio-Produktion