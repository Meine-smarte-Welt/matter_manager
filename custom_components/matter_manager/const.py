# SHA256 (Inhalt ab Zeile 2, d.h. dieser Datei ohne diese erste Zeile): 94829e2bae1f54fdd5c28f07dc9f1bb009bb7c4ce706d7e69d3fde7929fb1caf
"""Konstanten für Matter Manager."""

from datetime import timedelta

DOMAIN = "matter_manager"
VERSION = "1.3.0"

CONF_URL = "url"
CONF_SIDEBAR_ENABLED = "sidebar_enabled"
CONF_SIDEBAR_TITLE = "sidebar_title"
CONF_LOW_BATTERY = "low_battery_threshold"
CONF_CRITICAL_BATTERY = "critical_battery_threshold"
CONF_FIRE_EVENTS = "fire_events"

# Standard-Adresse des Matter-Server-Add-ons in Home Assistant OS
DEFAULT_URL = "ws://core-matter-server:5580/ws"
DEFAULT_LOW_BATTERY = 20
DEFAULT_CRITICAL_BATTERY = 10
DEFAULT_FIRE_EVENTS = True

# Eintrag in der Seitenleiste (je Integrationseintrag, Name frei wählbar)
DEFAULT_SIDEBAR_ENABLED = True
DEFAULT_SIDEBAR_TITLE = "Matter Manager"
SIDEBAR_TITLE_MAX = 40
SIDEBAR_ICON = "mdi:matter"
PANEL_ELEMENT = "matter-manager-panel"

# Statische Auslieferung der Lovelace-Karte (Ordner "www")
CARD_URL_BASE = "/matter_manager"
# Bis 1.0.1 wurde die Karte unter diesem Pfad ausgeliefert (wird beim Start migriert)
LEGACY_CARD_URL_BASE = "/matter_manager_files"
CARD_FILENAME = "matter-manager-card.js"

# Zusammenfassung mehrerer schneller Matter-Nachrichten zu einem Push
FLUSH_DELAY = 1.0

# Regelmäßiges Neuaufbauen (Signalstärke u. ä. wird nicht bei jeder Änderung gepusht)
PERIODIC_REFRESH = timedelta(seconds=60)

# Wartezeit auf die erste Verbindung beim Start der Integration (Sekunden)
FIRST_CONNECT_TIMEOUT = 20

# Abstand zwischen Update-Prüfungen bei "Alle prüfen" (Sekunden)
OTA_CHECK_SPACING = 1.0

# Dauer des Pairing-Fensters beim Freigeben eines Geräts für ein weiteres Ökosystem
COMMISSIONING_WINDOW_SECONDS = 300

# Persistenter Cache (zuletzt gesehen, Ergebnisse der Update-Prüfung)
STORAGE_VERSION = 1
STORAGE_SAVE_DELAY = 30
MAX_EVENT_LOG = 50

# Eigene Kommentare je Gerät (Zeichen)
COMMENT_MAX_LENGTH = 1000

# Mindest-Schema-Version der Matter-Server-API (Bindings, OTA und Fabrics)
MIN_SCHEMA_VERSION = 8

WS_SUBSCRIBE = f"{DOMAIN}/subscribe"
WS_ACTION = f"{DOMAIN}/action"
WS_DETAILS = f"{DOMAIN}/details"

# Eigene Home-Assistant-Events (siehe README)
EVENT_DEVICE_OFFLINE = f"{DOMAIN}_device_offline"
EVENT_DEVICE_ONLINE = f"{DOMAIN}_device_online"
EVENT_BATTERY_LOW = f"{DOMAIN}_battery_low"
EVENT_UPDATE_AVAILABLE = f"{DOMAIN}_update_available"
EVENT_DEVICE_JOINED = f"{DOMAIN}_device_joined"
EVENT_DEVICE_LEFT = f"{DOMAIN}_device_left"

SERVICE_COMMISSION = "commission"
SERVICE_CHECK_UPDATES = "check_updates"

# Prüfung auf neue Versionen der App (GitHub-Releases)
GITHUB_REPO = "Meine-smarte-Welt/matter_manager"
GITHUB_API_LATEST = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
GITHUB_API_RELEASES = f"https://api.github.com/repos/{GITHUB_REPO}/releases?per_page=5"
GITHUB_API_TAGS = f"https://api.github.com/repos/{GITHUB_REPO}/tags?per_page=30"
GITHUB_RELEASES_URL = f"https://github.com/{GITHUB_REPO}/releases"
APP_UPDATE_CHECK_INTERVAL = timedelta(hours=12)

# Links von „Meine smarte Welt“ (Einrichtung, Optionen, Karte, README)
YOUTUBE_SUBSCRIBE_URL = "https://www.youtube.com/@meinesmartewelt?sub_confirmation=1"
SUPPORT_URL = "https://meinesmartewelt.de/linktree"
FEEDBACK_URL = "https://feedback.meinesmartewelt.de/"

# Experimentelle Funktionen (seit 1.3.0, Regelwerk Teil C): noch nicht von Thorsten an echter
# Hardware bestätigt. Sie sind aktiv und tragen in der Karte das Badge „Experimentell“.
# Schlüsselgleich mit EXPERIMENTAL in der Karte und mit EXPERIMENTELL.md.
EXPERIMENTAL_FEATURES: dict[str, str] = {
    "network_map": "1.2.0",
    "functions": "1.0.3",
    "device_images": "1.0.3",
    "bindings": "1.0.1",
    "commission": "1.0.1",
    "share_fabric": "1.0.1",
    "remove_fabric": "1.0.1",
    "notification_center": "1.1.0",
    "sidebar_panel": "1.1.1",
    "serbian": "1.3.0",
}
