# Hermes- und unterstützendes KI-Netzwerk

## Aktueller Architekturstand

- **Zentrale Hermes-Instanz:** HP EliteBook 830 G6
- **Status:** Vorläufig einzige Hermes-Installation
- **Unterstützendes Netzwerk:** Weitere vorhandene Rechner und ARM-Geräte
- **Cluster:** Ja, als unterstützendes KI-Netzwerk unterhalb der Hermes-Installation
- **Single System Image (SSI):** Nicht vorgesehen

## Begründung gegen SSI

Die beteiligten Maschinen sind unterschiedlich und teilweise älter. Ein SSI-Verbund ist daher nicht sinnvoll und wird nicht als Architekturziel weitergeführt.

## Flash-Images

Flash-Images werden nur für ARM-Geräte vorbereitet, die tatsächlich mit einem vorinstallierten Image geflasht werden.

- x86-64-Geräte: normale Installation und separate Konfiguration
- HP EliteBook: Werkzeug-/Build-Maschine, kein Cluster-Node
- ARM-Geräte: Flash-Image nur bei tatsächlichem Bedarf

## Rollenabgrenzung

Die unterstützenden Rechner liefern später je nach Eignung Rechen-, Speicher- oder Dienstfunktionen. Konkrete Rollen werden nicht aus alten SSI-/DeepBlue-Listen übernommen, sondern anhand der real vorhandenen Hardware und des jeweiligen Einsatzes festgelegt.

Die Hermes-Installation auf dem HP bleibt dabei die übergeordnete zentrale Instanz.