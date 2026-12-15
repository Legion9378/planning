# HP EliteBook 830 G6 Arbeitsplatz- und OS-Planung

## Rolle

Das HP EliteBook 830 G6 ist ein **Standalone-Arbeitsgerät** und kein Cluster-Rechner.

## Betriebssystem

- **Basis:** Xubuntu
- **Desktop:** XFCE für geringen Ressourcenverbrauch
- **Multimedia:** Ausgewählte Ubuntu-Studio-Pakete für Audio, Video, Grafik und Fotografie
- **Calibre:** Separate Installation, fest vorgesehen
- **Publishing-Metapaket:** Nicht erforderlich, da LibreOffice bereits durch Xubuntu abgedeckt ist
- **Dualboot:** Nicht vorgesehen

## Arbeitsbereiche

- Büroanwendungen
- Audiobook- und Kapitel-Video-Erstellung
- Audio-, Video- und Bildbearbeitung
- Temporäre lokale KI-Arbeiten, sofern sie benötigt werden

## Software-Leitlinie

- Snap nach Möglichkeit vermeiden; APT/.deb bevorzugen
- Docker vermeiden, wo es nur geht
- Alte LocalAGI-/Docker-Architektur aus historischen Planungen nicht als aktuelle Zielarchitektur übernehmen

## Hardware-Einordnung

Die integrierte Intel UHD 620 ist für die vorgesehenen einfachen Grafik-, Video- und Gaming-Aufgaben ausreichend. Der Laptop ist nicht als Worker oder Verwalter des künftigen EXO-Clusters eingeplant.