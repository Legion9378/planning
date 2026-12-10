# YunoHost Infrastruktur-Planung

## Raspberry Pi 4 Setup

**Status:** Geplant für Neuinstallation
**Zweck:** Infrastruktur-Server (nicht KI-Netzwerk)

### Komponenten
- **YunoHost**: Als Alternative zu DietPi
- **Gitea**: Wahrscheinliche Option für private Git-Backups, noch keine feste Installationsentscheidung
- **WordPress**: Grund-Website geplant; öffentliche Erreichbarkeit noch offen
- **Tailscale Funnel**: Bevorzugter Weg für öffentliche Erreichbarkeit statt des von Björn als langsamer eingeschätzten Dynamic DNS; Nutzung noch zu prüfen, kein aktiver Funnel für die Website nachgewiesen

### Netzwerk-Konfiguration
- **WordPress**: Falls die öffentliche Erreichbarkeit umgesetzt wird, Tailscale Funnel bevorzugt; Machbarkeit und endgültige Route offen
- **Gitea**: Falls eingerichtet, nur intern über Heimnetzwerk-Adresse vorgesehen (kein öffentlicher Funnel)
- **SSH**: Für Tailscale-Installation und Konfiguration

### Aufgaben
1. YunoHost neu aufsetzen (wegen vorheriger Konfigurationsfehler)
2. Über Gitea als mögliche interne Git-Lösung entscheiden; erst danach ggf. installieren
3. WordPress-Grundinstallation einrichten
4. Öffentliche Erreichbarkeit und bevorzugten Tailscale-Funnel-Weg prüfen; keine automatische Veröffentlichung
5. Netzwerk-Konfiguration erst nach Entscheidung vornehmen
6. Local-Git-Ordner aufräumen (Repo-Struktur optimieren)

### Anforderungen
- Falls Gitea gewählt wird: nur offizielle Repos, keine einzelnen Projektordner
- Sichere Trennung zwischen internen und externen Diensten
- Backup-Strategie für Local-Git zu Gitea erst bei Gitea-Entscheidung
- Älterer Plan: Tailscale für externe Kommunikation (HP + YunoHost), internes Heimnetz ohne Tailscale-Nutzung; kein geprüfter Live-Zustand