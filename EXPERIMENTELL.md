# Experimentelle Funktionen – Matter Manager

Stand: 09.12.2026 · Version: 1.3.0

Diese Funktionen sind **noch nicht bestätigt**. Sie sind aktiv und in der Karte mit dem Badge „Experimentell“ gekennzeichnet.
Funktioniert eine davon bei dir (oder nicht)? Fahr in der Karte mit der Maus über „Experimentell“ (am Handy antippen) und wähle ✓ oder ✕ – oder öffne bitte ein Issue: https://github.com/Meine-smarte-Welt/matter_manager/issues

Hinweis: Bis 1.2.0 wurde die ganze Integration nur mit simulierten Daten geprüft. Die Liste enthält die Funktionen, die in der README ausdrücklich als ungeprüft geführt waren, dazu die Neuerungen aus 1.3.0. Ob auch der Rest (Geräteliste, Batterie, Updates, Umbenennen, Kommentare, Ereignisse, Sensoren) als geprüft gelten soll, entscheidet Thorsten.

## Offen (noch zu prüfen)

| Funktion | Schlüssel | Seit | Warum experimentell | Was zu prüfen ist | Community-Rückmeldungen | Status |
|---|---|---|---|---|---|---|
| Netzwerkkarte (Thread, WLAN, Ethernet) | `network_map` | 1.2.0 | Struktur ist eine Näherung aus Nachbartabellen, nur mit simulierten Daten geprüft | 1. Reiter „Netzwerk“ öffnen. 2. Leader und Router stimmen mit der Thread-Ansicht des Border Routers überein. 3. WLAN-Geräte stehen beim richtigen Access Point. 4. Zoom und Ziehen am Handy funktionieren. | – | offen |
| Funktionen anzeigen und Ein/Aus schalten | `functions` | 1.0.3 | Attribute und `device_command` On/Off nur simuliert | 1. Reiter „Funktionen“: Werte (Temperatur, Helligkeit) stimmen mit den HA-Entitäten überein. 2. Eine Steckdose per Schalter ein- und ausschalten, Gerät reagiert und der Schalter zeigt den neuen Zustand. 3. Gerät hinter einer Bridge schalten. | – | offen |
| Gerätebilder (Bildbibliothek) | `device_images` | 1.0.3 | Trefferquote der Zigbee2MQTT-Bildbibliothek bei Matter-Geräten unbekannt | 1. Geräteliste ansehen: Bilder erscheinen oder das Symbol als Ersatz. 2. `show_images: false` setzen: keine Bildabrufe mehr. 3. `image_base` auf einen eigenen Ordner setzen. | – | offen |
| Bindings anlegen und lösen | `bindings` | 1.0.1 | Format von `set_acl_entry`/`set_node_binding` kann je nach Matter-Server-Version abweichen | 1. Im Geräte-Popup eines Tasters ein Binding zu einer Lampe anlegen. 2. Taster drücken: Lampe schaltet ohne Home Assistant. 3. Binding im Reiter „Bindings“ lösen. 4. Home Assistant behält den Zugriff auf beide Geräte. | – | offen |
| Gerät hinzufügen (Setup-Code) | `commission` | 1.0.1 | `commission_with_code` nur gegen simulierten Server | 1. Einstellungen → Gerät hinzufügen, Setup-Code `MT:…` oder 11-stelligen Code eingeben. 2. Gerät erscheint in der Liste. 3. Variante „nur Netzwerk“ mit einem bereits eingebundenen Gerät. | – | offen |
| Für weiteres Ökosystem freigeben (Pairing-Fenster) | `share_fabric` | 1.0.1 | `open_commissioning_window` nur simuliert | 1. Geräte-Popup → Fabrics → Freigeben. 2. Angezeigten Code in Apple Home oder Google Home eingeben. 3. Gerät erscheint dort, die neue Fabric im Reiter „Fabrics“. | – | offen |
| Fabric-Verbindung entfernen | `remove_fabric` | 1.0.1 | `remove_matter_fabric` nur simuliert | 1. Reiter „Fabrics“: fremde Fabric eines Testgeräts entfernen (Zwei-Klick-Bestätigung). 2. Gerät verschwindet im anderen Ökosystem. 3. Eigene Fabric lässt sich nicht entfernen. | – | offen |
| Meldungen an das Notification Center | `notification_center` | 1.1.0 | Nur gegen einen simulierten Ereignisbus geprüft; ab 1.3.0 standardmäßig aus, Einschalten unter Einstellungen → Notification Center | 1. Notification Center installiert: Matter Manager meldet sich an. 2. Gerät vom Strom nehmen: Meldung „Gerät offline“, schließt sich bei Rückkehr. 3. Hauptschalter aus: keine Meldungen. 4. Meldungsart abwählen: diese Art kommt nicht mehr. | – | offen |
| Eintrag in der Seitenleiste | `sidebar_panel` | 1.1.1 | Nicht an einem echten Home Assistant geprüft | 1. Konfigurieren → Seitenleiste an, Namen setzen. 2. Eintrag erscheint und öffnet die Karte. 3. Ausschalten entfernt ihn. 4. Zwei Einträge mit verschiedenen Namen. | – | offen |
| Serbisch (Latein und Kyrillisch) | `serbian` | 1.3.0 | Aus Pull Request #9 übernommen, nicht von Thorsten geprüft | 1. HA-Sprache „Српски“: Karte, Einrichtung und Optionen kyrillisch. 2. „Srpski (latinica)“: alles in Latein, nirgends Kyrillisch. 3. Notification-Center-Texte in beiden Schriften. | – | offen |

Die Rückmeldeknöpfe selbst (Badge, ✓/✕, „Rückmeldung geben“, „Wunsch vorschlagen“, „Meine smarte Welt“) sind Kanalstandard aus der Vorlage und stehen nicht in dieser Liste. Geprüft wurden sie nur im Headless-Browser gegen eine nachgebildete Feedback-Seite.

## Geprüft (Historie)

| Funktion | Geprüft am | In Version | Bestätigt von |
|---|---|---|---|
| – | – | – | – |

Bisher ist keine Funktion ausdrücklich als geprüft bestätigt.
