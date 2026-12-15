# YunoHost Infrastruktur-Planung

## Raspberry Pi 4 Setup

**Status:** Geplant für Neuinstallation
**Zweck:** Infrastruktur- und Webserver (nicht KI-Netzwerk); späterer Host der öffentlichen Website

### Komponenten
- **YunoHost**: Als Alternative zu DietPi
- **Gitea**: Zentrale interne Git-Instanz auf YunoHost; keine zweite Gitea-Instanz auf dem HP
- **WordPress**: Grund-Website geplant; öffentliche Erreichbarkeit über Tailscale Funnel vorgesehen
- **Eigene Domain**: Soll auf die Tailscale-Adresse der Website zeigen
- **YunoHost-Routing**: Interne Weiterleitung der YunoHost-Dienste (z. B. Website, Gitea, Nextcloud) über YunoHost; kein zusätzlicher Caddy-Dienst vorgesehen

### Netzwerk-Konfiguration
- **WordPress**: Externe Erreichbarkeit über Tailscale Funnel; die eigene Domain wird auf die Tailscale-Adresse der Website geleitet
- **Gitea**: Falls eingerichtet, nur intern über Heimnetzwerk-Adresse vorgesehen (kein öffentlicher Funnel)
- **SSH**: Für Tailscale-Installation und Konfiguration
- **FRITZ!Box-DHCP**: Nur für das Heimnetz; nicht für die externe Domain-Erreichbarkeit
- **FRITZ!Box-Lokaldomain**: Nicht als verlässlicher Routingmechanismus einplanen

### Aufgaben
1. YunoHost neu aufsetzen (wegen vorheriger Konfigurationsfehler)
2. Gitea auf YunoHost als zentrale interne Git-Lösung installieren und konfigurieren
3. WordPress-Grundinstallation einrichten
4. Tailscale via SSH installieren und YunoHost zum Tailscale-Netz hinzufügen
5. Tailscale Funnel für die Website konfigurieren und eigene Domain darauf leiten
6. Netzwerk-Konfiguration prüfen
7. Local-Git-Ordner aufräumen (Repo-Struktur optimieren)

### Anforderungen
- Falls Gitea gewählt wird: nur offizielle Repos, keine einzelnen Projektordner
- Sichere Trennung zwischen internen und externen Diensten
- Backup-Strategie für Local-Git zu Gitea erst bei Gitea-Entscheidung
- Tailscale nur für externe Kommunikation (HP + YunoHost); internes Heimnetz ohne Tailscale-Nutzung