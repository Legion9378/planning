# Exo-Cluster Hardware-Planung

## Aktuelle Konfiguration

**Status:** In Planung
**Zweck:** Erweiterter KI-Cluster mit Hardware-Beschleunigung

### Cluster-Architektur
- **Verwalter:** Raspberry Pi 5
- **Worker:** 4 Rechner (inkl. Jasper-Lake mit Coral Dual TPU)
- **Fokus:** Hardware-Beschleunigung und verteilte Inferenz

### Hardware-Komponenten

#### Jasper-Lake Rechner
- **Prozessor:** Intel Jasper Lake N5105 (korrigiert von Alder Lake N100)
- **Beschleuniger:** Coral Dual TPU Karte (M2-E-Key)
- **Status:** Kompatibilität muss noch getestet werden

#### Weitere Worker
- **Anzahl:** 3 zusätzliche Rechner
- **Anforderung:** Kompatibel mit verteilten KI-Workloads
- **Integration:** Über Pi5 als zentraler Verwalter

### Prüfkontext Coral Dual TPU
- **Installation:** M2-E-Key-Steckplatz im Jasper-Lake-Rechner
- **Test:** TensorFlow Lite Edge TPU Kompatibilität
- **Entscheidung:** Integration in Exo-Cluster bei erfolgreichem Test

### Nächste Schritte
1. Coral Dual TPU Kompatibilitätstest durchführen
2. Performance-Benchmarks erstellen
3. Exo-Cluster-Konfiguration finalisieren
4. Worker-Integration planen