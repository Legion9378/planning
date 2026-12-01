# YunoHost Infrastruktur-Planung

## Raspberry Pi 4 Setup

**Status:** Geplant für Neuinstallation
**Zweck:** Infrastruktur-Server (nicht KI-Netzwerk)

### Komponenten
- **YunoHost**: Als Alternative zu DietPi
- **Gitea**: Private GitHub-Lösung für Local-Git-Backups
- **WordPress**: Grund-Website (extern erreichbar)
- **Tailscale**: Dynamisches DNS-Ersatz und externe Netzwerkverbindung

### Netzwerk-Konfiguration
- **WordPress**: Extern erreichbar über Tailscale Funnel (dynamisches DNS-Ersatz)
- **Gitea**: Nur intern erreichbar über Heimnetzwerk-Adresse (kein Tailscale)
- **SSH**: Für Tailscale-Installation und Konfiguration

### Aufgaben
1. YunoHost neu aufsetzen (wegen vorheriger Konfigurationsfehler)
2. Gitea installieren und konfigurieren
3. WordPress-Grundinstallation einrichten
4. Tailscale via SSH installieren
5. Netzwerk-Konfiguration vornehmen
6. Local-Git-Ordner aufräumen (Repo-Struktur optimieren)

### Anforderungen
- Nur offizielle Repos in Gitea, keine einzelnen Projektordner
- Sichere Trennung zwischen internen und externen Diensten
- Backup-Strategie für Local-Git zu Gitea
- Tailscale nur für externe Kommunikation (HP + YunoHost)
- Internes Heimnetzwerk ohne Tailscale-Nutzung