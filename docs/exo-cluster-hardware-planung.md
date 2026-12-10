# Exo-Cluster Hardware-Planung

## Aktuelle Konfiguration

**Status:** Weiterplanung pausiert bis zum Test der Coral Dual TPU im Jasper-Lake-Rechner; danach neue Entscheidung
**Zweck:** Erweiterter KI-Cluster mit Hardware-Beschleunigung

### Cluster-Architektur
- **Verwalter:** Raspberry Pi 5
- **Worker:** Frühere Zielskizze mit 4 Rechnern; Jasper Lake ist nur ein Worker-Kandidat, keine bestätigte Zuteilung
- **Fokus:** Hardware-Beschleunigung und verteilte Inferenz

### Hardware-Komponenten

#### Jasper-Lake Rechner
- **Prozessor:** Intel Jasper Lake N5105 (korrigiert von Alder Lake N100)
- **Beschleuniger:** Coral Dual TPU Karte (M.2-E-Key) laut Björn vorhanden, im Rechner noch nicht getestet
- **Status:** Nur Worker-Kandidat; weder TPU-Kompatibilität noch EXO-Eignung nachgewiesen

#### Weitere Worker (frühere Zielskizze, noch nicht zugeteilt)
- **Anzahl:** 3 zusätzliche Rechner im früheren Entwurf
- **Anforderung:** Kompatibel mit verteilten KI-Workloads
- **Integration:** Über Pi5 als zentraler Verwalter

### Prüfkontext Coral Dual TPU
- **Steckplatz:** M.2-E-Key im Jasper-Lake-Rechner laut Björn; Einbau/Funktion nicht nachgewiesen
- **Test:** Coral Dual TPU im Jasper-Lake-Rechner steht aus
- **Entscheidung:** Erst nach Testresultat neu über weitere Planung und mögliche EXO-Integration entscheiden; kein automatischer Worker-Status
- **USB Accelerator:** Nicht vorhanden; Björn plant keinen Kauf, weil er dessen Leistung für das Vorhaben als zu gering einschätzt. Das ist eine aktuelle Geräteentscheidung, kein ausstehender USB-Test.

### Offener Prüfpunkt
- Coral Dual TPU im Jasper-Lake-Rechner testen. Bis zum Ergebnis keine weitere Planung in diesem Bereich; Benchmarks, Konfiguration und Worker-Integration sind keine freigegebenen Folgeschritte.