# NAS-Zugriffsplanung

## Mobile NAS-Integration

**Status:** Geplant für nach KI-Infrastruktur-Fertigstellung
**Zweck:** Zugriff auf generierte Dateien vom Handy aus

### Aktuelle Situation
- **Samba Cloud:** Teilverworfen (ursprüngliche Planung)
- **Neue Lösung:** Raspberry-Pi-NAS mit OpenMediaVault (OMV) als Ersatz
- **Storage-Technik:** MergerFS
- **Freigaben/Zugriff:** Über die von OMV bereitgestellten NAS-Dienste
- **Nextcloud:** Nicht als NAS-Lösung vorgesehen; OMV hat hierfür weniger Overhead
- **Timing:** Erst nach KI-Netzwerk-Aufbau und Webserver-Installation

### Geplante Nutzung
- **Zugriff vom Handy:** Mobile Dateiverwaltung
- **Generierte Dateien:** KI-Ergebnisse und Outputs
- **Dateitypen:** Verschiedene Formate aus KI-Prozessen

### Infrastruktur-Abhängigkeiten
1. **KI-Netzwerk steht:** Vollständige Infrastruktur operational
2. **Webserver läuft:** WordPress und andere Dienste aktiv
3. **NAS bereit:** Raspberry-Pi mit OMV und MergerFS konfiguriert
4. **Netzwerk-Integration:** Stabile Verbindung gewährleistet

### Implementierungs-Reihenfolge
1. KI-Infrastruktur fertigstellen
2. Webserver (WordPress) installieren
3. Raspberry-Pi-NAS mit OMV und MergerFS einrichten
4. Mobile Zugriffs-Apps konfigurieren
5. Datei-Synchronisation einrichten

### Technische Anforderungen
- **OMV-Freigaben:** Zugriff über die von OMV bereitgestellten Dienste, kompatibel mit den benötigten mobilen Clients
- **MergerFS:** Bündelung der vorgesehenen Storage-Laufwerke ohne Nextcloud als NAS-Schicht
- **Sicherheit:** Zugriffskontrolle und Authentifizierung
- **Performance:** Schneller Dateizugriff über Netzwerk
- **Backup:** Redundante Speicherung der generierten Dateien