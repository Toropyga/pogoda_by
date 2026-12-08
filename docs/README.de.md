# Pogoda.by für Home Assistant

[Русский](README.ru.md) | [English](../README.md) | [Polski](README.pl.md) | [Беларуская](README.be.md) | [Deutsch](README.de.md)

Eine benutzerdefinierte Integration für Home Assistant. Sie ruft die aktuelle Wetterbeobachtung von Belhydromet per RSS ab; die Liste der Länder und Stationen stammt aus einer JSON-API. Es ist kein API-Schlüssel erforderlich. Wettervorhersagen werden nicht bereitgestellt.

![License](https://img.shields.io/badge/license-MIT-brightgreen.svg)
![Version](https://img.shields.io/badge/version-v0.3.1-blue.svg)

> **Die Integration ist ausschließlich für Wetterstationen in Belarus vorgesehen.** Stationen in anderen Ländern können ebenfalls funktionieren. Ihre Unterstützung ist jedoch nicht garantiert. Pogoda.by stellt die Liste der Länder und Wetterstationen sowie die Beobachtungsdaten bereit. Der Autor der Integration übernimmt keine Verantwortung für die von Pogoda.by bereitgestellten Daten.

## Installation über Marketplace / HACS

Die Integration unterstützt die Installation über Marketplace / HACS aus dem Repository `Toropyga/pogoda_by`.

[![Installation über HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Toropyga&repository=pogoda_by&category=Integration)

### Home Assistant 2026.11 und neuer — Marketplace

Ab **Home Assistant 2026.11** ist HACS als **Marketplace** direkt in Home Assistant integriert. Eine separate HACS-Installation ist nicht erforderlich. Administratoren finden den Marketplace unter den Einstellungen. Pogoda.by befindet sich noch nicht im Standardkatalog, daher fügen Sie das Repository über einen Link hinzu.

1. Öffnen Sie **Einstellungen → Marketplace**.
2. Wählen Sie **Von Link hinzufügen / Add from link**.
3. Geben Sie `https://github.com/Toropyga/pogoda_by` ein und wählen Sie **Hinzufügen / Add**.
4. Verbinden Sie GitHub, falls dazu aufgefordert wird: Für benutzerdefinierte Repositorys ist eine Verbindung erforderlich. Wenn der Inhaltstyp nicht automatisch erkannt wird, wählen Sie **Integration**.
5. Öffnen Sie **Pogoda.by** und wählen Sie **Installieren / Install**.
6. Wählen Sie im Konfigurationsdialog eine Station aus. Falls der Marketplace einen Neustart anfordert, führen Sie ihn zuerst aus und folgen Sie dann dem Abschnitt zur Konfiguration weiter unten.

Bei der ersten Installation öffnet sich die Konfiguration möglicherweise sofort ohne Neustart. Beim Aktualisieren einer bestehenden Installation folgen Sie der Benachrichtigung des Marketplace zum Neustart.

### Home Assistant 2026.10 und älter — HACS

In älteren Versionen muss [HACS](https://www.hacs.xyz/) bereits installiert und eingerichtet sein. Fügen Sie die Integration als benutzerdefiniertes Repository hinzu:

1. Öffnen Sie **HACS** in Home Assistant.
2. Wählen Sie **⋮ → Benutzerdefinierte Repositorys / Custom repositories**.
3. Geben Sie die Adresse `https://github.com/Toropyga/pogoda_by` ein.
4. Wählen Sie den Typ **Integration** und klicken Sie auf **Hinzufügen / Add**.
5. Suchen Sie **Pogoda.by**, öffnen Sie den Eintrag und klicken Sie auf **Herunterladen / Download**.
6. Bestätigen Sie die vorgeschlagene Version. Wenn noch keine Releases veröffentlicht wurden, verwendet HACS den Standardbranch des Repositorys.
7. Starten Sie Home Assistant neu und folgen Sie den Konfigurationsschritten weiter unten.

Marketplace und HACS legen die Dateien in `/config/custom_components/pogoda_by/` ab, einschließlich der Verzeichnisse `frontend`, `brand` und `translations`. Künftig veröffentlichte Versionen können über die jeweilige Oberfläche heruntergeladen werden.

Wenn die Integration bereits manuell installiert wurde, fügen Sie dasselbe Repository zu Marketplace oder HACS hinzu und installieren Sie es über die vorhandenen Dateien. Der Eintrag Pogoda.by unter „Geräte & Dienste“ muss beim Wechsel der Installationsmethode nicht gelöscht werden.

## Manuelle Installation

1. Kopieren Sie den Ordner `custom_components/pogoda_by` aus diesem Projekt in das Konfigurationsverzeichnis von Home Assistant. Der resultierende Pfad muss `/config/custom_components/pogoda_by/manifest.json` lauten.
2. Starten Sie Home Assistant neu.
3. Folgen Sie den Konfigurationsschritten weiter unten.

## Konfiguration nach der Installation

[![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=pogoda_by)

1. Öffnen Sie **Einstellungen → Geräte & Dienste → Integration hinzufügen → Pogoda.by**.
2. Wählen Sie eine Station. Standardmäßig erscheinen nur Stationen in Belarus. Aktivieren Sie **Alle Wetterstationen anzeigen** und bestätigen Sie das Formular für den vollständigen Katalog. Der Betrieb mit Stationen außerhalb von Belarus ist nicht garantiert.
3. Warten Sie auf die erste erfolgreiche RSS-Antwort. Wenn die Station keine unterstützten Wetterdaten veröffentlicht, meldet das Formular dies und lässt Sie eine andere Station auswählen.

Um mehrere Stationen zu verwenden, fügen Sie die Integration mehrfach hinzu. Das erneute Hinzufügen derselben Station wird blockiert. Um eine Station zu wechseln, fügen Sie einen neuen Eintrag hinzu und entfernen Sie den alten, sobald er nicht mehr benötigt wird.

Dies ist eine Vorabversion. Quellcode: https://github.com/Toropyga/pogoda_by. Laden Sie für die manuelle Installation das Repository über **Code → Download ZIP** herunter und entpacken Sie es. In `custom_components` gehört nur der verschachtelte Ordner `pogoda_by`. Für die Installation über Marketplace / HACS ist kein separates GitHub-Release erforderlich. Die Vorbereitung der Veröffentlichung ist in [HACS.md](HACS.md) (auf Russisch) beschrieben.

## Oberflächensprachen

Unterstützt werden **Belarussisch (`be`), Polnisch (`pl`), Russisch (`ru`), Englisch (`en`) und Deutsch (`de`)**. Übersetzt sind die Auswahl von Land und Station, Fehlermeldungen, Aktualisierungseinstellungen und Sensornamen.

Die Sprache richtet sich automatisch nach der im Home-Assistant-Benutzerprofil ausgewählten Oberflächensprache. Ein separater Sprachumschalter in der Integration ist nicht erforderlich. Benutzerdefinierte Entitätsnamen werden nicht überschrieben.

Stationsnamen und Textwerte, die von Pogoda.by empfangen werden, bleiben im Originalzustand erhalten. So werden beispielsweise Wetterbeschreibungen, Drucktendenz und Windrichtung aus dem russischsprachigen RSS-Feed nicht automatisch übersetzt; numerische Messwerte sind in jeder Sprache identisch.

## Integrationssymbol

Die Integration enthält ein **Pogoda.by**-Symbol mit transparentem Hintergrund:

- `custom_components/pogoda_by/brand/icon.png` — 256×256 Pixel;
- `custom_components/pogoda_by/brand/icon@2x.png` — 512×512 Pixel.

Home Assistant **2026.3 und neuer** verwendet die Bilder aus dem Ordner `brand` automatisch. Zusätzliche Einstellungen in `manifest.json` sind nicht erforderlich. Kopieren Sie beim Aktualisieren einer installierten Integration den gesamten Ordner `pogoda_by`, starten Sie Home Assistant neu und aktualisieren Sie die Browserseite. Ältere Home-Assistant-Versionen unterstützen lokale Integrationsbilder auf diese Weise nicht.

Das Quellbild ist unter `assets/pogoda-by-source.png` gespeichert. Um die benötigten Größen unter Windows neu zu erzeugen, führen Sie `./tools/build_brand.ps1` aus dem Projektverzeichnis aus.

## Dashboard-Karte

**Pogoda.by Card 0.3.1** wird zusammen mit der Integration installiert und aktualisiert. Kopieren Sie bei manueller Installation das gesamte Verzeichnis `custom_components/pogoda_by`, einschließlich `frontend`, `brand` und `translations`. Ein zweites Karten-Repository oder eine separate Kopie nach `/config/www` ist nicht erforderlich.

Starten Sie nach Installation oder Aktualisierung Home Assistant neu und aktualisieren Sie die Browserseite. Wählen Sie im Dashboard-Editor **Karte hinzufügen → Pogoda.by Card** und anschließend eine konfigurierte Station. Die Karte platzieren Sie selbst auf dem gewünschten Dashboard; die JavaScript-Ressource wird bei der üblichen Ressourcenverwaltung über die Oberfläche automatisch registriert.

Die Karte zeigt Temperatur, Wetterbeschreibung, Wind, Luftdruck und Beobachtungszeit. Sie kennzeichnet veraltete Daten und unterstützt eine kompakte Ansicht, helle und dunkle Themen sowie fünf Oberflächensprachen. Luftfeuchtigkeit, Böen und Sichtweite erscheinen nur bei verfügbaren Daten. Ein Klick auf einen Messwert öffnet die Entitätsdetails. Das optionale Temperaturdiagramm nutzt Recorder/History von Home Assistant; eine Vorhersage wird nicht erzeugt.

Beispielkonfiguration — ersetzen Sie `weather.pogoda_by_minsk` durch Ihre Station oder wählen Sie diese im visuellen Editor:

```yaml
type: custom:pogoda-by-card
entity: weather.pogoda_by_minsk
show_details: true
show_graph: true
hours_to_show: 24
stale_after: 180
compact: false
language: auto
```

### YAML-Felder der Karte

| Feld | Standard | Bedeutung und zulässige Werte |
| --- | --- | --- |
| `type` | — | Erforderlich. Verwenden Sie `custom:pogoda-by-card`. |
| `entity` | — | Pogoda.by-Wetterentität `weather.*` oder diagnostischer Stationssensor `sensor.*`. Hat Vorrang vor `station`. |
| `station` | — | Stationskennung, z. B. `BY_26858`. Alternative zu `entity`. |
| `entities` | — | Zuordnung von Messgrößen zu `sensor.*`-IDs. Überschreibt die automatische Erkennung je Schlüssel. Auch allein verwendbar. |
| `name` | — | Eigener Titel (Text). Standardmäßig der Stationsname. |
| `compact` | `false` | Aktiviert die Kompaktansicht. |
| `show_details` | `true` | Zeigt Wind und Luftdruck. In der Vollansicht zusätzlich verfügbare Luftfeuchte, Böen und Sichtweite. |
| `show_graph` | `true` | Zeigt den Temperaturverlauf in der Vollansicht. Erfordert aufgezeichnete Temperaturdaten. |
| `hours_to_show` | `24` | Zeitraum des Diagramms in Stunden, ganze Zahl von 1 bis 168. |
| `show_observation` | `true` | Zeigt Datum und Uhrzeit der Beobachtung. Die Aktualitätsanzeige bleibt sichtbar. |
| `stale_after` | `180` | Altersschwelle der Karte in Minuten, ganze Zahl von 5 bis 10080. Das Abrufintervall wird separat eingestellt. |
| `language` | `auto` | Oberflächensprache: `auto` (Home Assistant), `de`, `en`, `ru`, `be`, `pl`. |

#### Sensorzuordnung unter `entities`

| Schlüssel | Zugehöriger Sensor |
| --- | --- |
| `temperature` | Lufttemperatur. Dieser Sensor liefert auch die Daten für das Verlaufsdiagramm |
| `pressure` | Luftdruck |
| `pressure_trend` | Luftdrucktendenz (steigend oder fallend) |
| `wind_speed` | Windgeschwindigkeit |
| `wind_direction` | Windrichtung |
| `condition` | Wetterbeschreibung der Station |
| `observation_time` | Zeitpunkt der Beobachtung zur Bestimmung des Datenalters |
| `station` | Diagnosesensor mit Namen und Metadaten der Station |
| `humidity` | Relative Luftfeuchtigkeit |
| `wind_gust` | Geschwindigkeit der Windböen |
| `visibility` | Horizontale Sichtweite |

### Integrierte Wetterkarte

Geben Sie die ID der Wetterentität Ihrer Station an. Die Karte zeigt die letzte Beobachtung.

```yaml
type: weather-forecast
entity: weather.pogoda_by_minsk
show_current: true
show_forecast: false
```

### Vollständige und kompakte Ansicht

Wählen Sie im visuellen Editor **Kartenansicht → Vollständige Ansicht / Kompakte Ansicht**. In YAML bleibt der boolesche Parameter `compact` erhalten: `false` wählt die vollständige Standardansicht, `true` die kompakte Ansicht.

Die vollständige Ansicht enthält ausführliche Messwerte und das optionale Temperaturdiagramm. Die kompakte Ansicht verwendet einen eigenen horizontalen Kopf mit Station, Wetter und Temperatur, eine kurze Wind-/Luftdruckzeile, Aktualitätsstatus und Beobachtungszeit. Diagramm, Luftfeuchtigkeit, Böen und Sichtweite bleiben dort ausgeblendet, auch mit `show_graph: true`; die Diagrammeinstellungen bleiben beim Wechsel zur vollständigen Ansicht erhalten.

```yaml
type: custom:pogoda-by-card
station: BY_26850
compact: true
```

### YAML-Ressourcen

Bei **YAML-verwalteten Ressourcen** (`lovelace.resource_mode: yaml`) ergänzen Sie `/pogoda_by/pogoda-by-card.js?v=0.3.1` mit `type: module` in der vorhandenen Ressourcenliste. Laden Sie danach die Ressourcen und die Browserseite neu. Ein YAML-Dashboard kann Ressourcen aus der Oberfläche verwenden; entscheidend für die automatische Registrierung ist der Ressourcenmodus.

Ergänzen Sie Folgendes in `configuration.yaml`. Führen Sie es mit den vorhandenen Abschnitten `lovelace` und `resources` zusammen und behalten Sie andere Ressourcen bei:

```yaml
lovelace:
  resource_mode: yaml
  resources:
    - url: /pogoda_by/pogoda-by-card.js?v=0.3.1
      type: module
```

Starten Sie Home Assistant nach einer Aktualisierung der Integration neu. Nach Änderungen an YAML-Ressourcen führen Sie die Aktion `lovelace.reload_resources` aus oder starten Home Assistant neu. Aktualisieren Sie den Browser mit **Strg+F5** und öffnen Sie **Karte hinzufügen** erneut.

Öffnen Sie zur Prüfung `/pogoda_by/pogoda-by-card.js?v=0.3.1` unter der Adresse Ihres Home Assistant. JavaScript sollte angezeigt werden. Prüfen Sie bei **404**, ob `/config/custom_components/pogoda_by/frontend/pogoda-by-card.js` vorhanden ist und die Integration erfolgreich gestartet wurde.

Aktualisierungen erhalten konfigurierte Stationen und aktualisieren die Ressourcen-URL. Ein vorhandener manueller Eintrag `/local/pogoda-by-card.js` wird im Storage-Modus automatisch migriert; doppelte Einträge an den bekannten lokalen Kartenpfaden werden zusammengeführt. Umbenannte entity_id-Werte der Sensoren werden unterstützt.

[Englische Kartenanleitung](CARD.md), [russische Anleitung](CARD.ru.md), [Änderungsprotokoll](../CHANGELOG.md).

## Sensoren

Ein Sensor wird erstellt, sobald das zugehörige Feld erstmals im RSS-Feed erscheint. Erscheint ein Feld später, ist kein Neustart erforderlich. Verschwindet ein zuvor verfügbares Feld, wird der Sensor nicht verfügbar; fehlende Messwerte werden nicht durch null ersetzt.

**Ausnahme für den Wettertext:** Der Sensor `condition` wird immer erstellt. Bei einer aktuellen und erfolgreich abgerufenen Beobachtung ergibt ein leerer oder fehlender Abschnitt `Погода:` einen verfügbaren Sensor mit leerer Zeichenfolge (`""`). Andere fehlende Felder bleiben nicht verfügbar. Aktualitätsprüfungen und Quellenausfälle gelten weiterhin für diesen Sensor.

| Feld | Einheit / Typ | Zusätzliche Hinweise |
| --- | --- | --- |
| Temperatur | °C | Negative Werte sowie Dezimalpunkt oder -komma werden unterstützt |
| Luftdruck | hPa | Attribut `status`: Tendenz aus dem RSS-Feed |
| Drucktendenz | Text | Zum Beispiel „fallend“ |
| Windgeschwindigkeit | m/s | `direction` und `speed_kmh`; Einheiten können in Home Assistant geändert werden |
| Windrichtung | Text | Windstille wird nicht als Nordwind dargestellt |
| Wetter | Text | Vollständige Beschreibung und Originaltext in den Attributen |
| Beobachtungszeit | Zeitstempel | `pubDate`, in UTC umgerechnet; die Oberfläche zeigt die Ortszeit an |
| Wetterstation | Diagnosetext | ID, Land, Name, Koordinaten, Zeitzone, ICAO und Link |
| Luftfeuchtigkeit | % | Nur wenn der RSS-Feed dieses Feld ausdrücklich enthält |
| Windböen | m/s | Nur wenn der RSS-Feed dieses Feld ausdrücklich enthält |
| Sichtweite | km | Nur wenn der RSS-Feed dieses Feld ausdrücklich in Kilometern enthält |

Luftfeuchtigkeit, Windböen und Sichtweite sind im Parser als optionale Felder vorgesehen, ihre Verfügbarkeit im aktuellen Dienst ist jedoch nicht bestätigt. Die Integration leitet sie nicht aus anderen Messwerten ab.

Jede Station wird durch ein eigenes Gerät dargestellt. Entitäten haben stabile unique_id-Werte, die auf Land, Stations-ID und Messwerttyp basieren. Die entity_id-Werte vergibt Home Assistant.

Das Standard-Aktualisierungsintervall beträgt **1 Stunde (60 Minuten)**. Über **Konfigurieren** am Integrationseintrag lässt sich ein Intervall von 5 bis 180 Minuten wählen. Pro Zyklus wird eine RSS-Anfrage für alle Sensoren einer Station durchgeführt. Der Katalog wird während der Konfiguration geladen; die Metadaten der gewählten Station werden im Eintrag gespeichert und müssen beim Start von Home Assistant nicht erneut heruntergeladen werden.

Nach einem Update gilt der Standardwert für Einträge ohne explizit gespeichertes Intervall. Wurde ein Intervall über **Konfigurieren** gespeichert, bleibt es erhalten; setzen Sie es für eine stündliche Aktualisierung manuell auf **60**.

Die Wartezeit lässt sich beim Hinzufügen einer Station oder später über **Konfigurieren** einstellen. Für den Empfang der vollständigen Antwort sind pro Anfrage 1 bis 120 Sekunden möglich (Standard 30 Sekunden). Läuft die Zeit beim Laden des Katalogs ab, erhöhen Sie den Wert und versuchen Sie es erneut.

## Aktualität der Beobachtung

Unter **Einstellungen → Geräte & Dienste → Pogoda.by → Konfigurieren** lässt sich das **Maximale Beobachtungsalter (Stunden)** als ganze Zahl von **1 bis 168** einstellen. Der Standard ist **6 Stunden**, auch für bestehende Einträge ohne diese Option. Station, gespeichertes Abrufintervall und bisherige unique_id bleiben erhalten; eine Migration ist nicht erforderlich.

Das Alter beruht auf der Stationszeit `observation_time` (RSS `pubDate`) in UTC, nicht auf Abrufzeit oder `last_updated`. Genau am Grenzwert ist die Beobachtung noch aktuell; danach werden alle Wettermessungen `unavailable`. Fehlende oder ungültige Daten, einschließlich Zeitangaben ohne Zeitzonenoffset, ergeben unbekannte Aktualität und nicht verfügbare Messungen. Fehlende Werte werden nie durch null ersetzt. Explizite Offsets werden in UTC umgerechnet; die Stationszeitzone dient nicht zum Erraten eines fehlenden Offsets.

Eine Zeitangabe mehr als **5 Minuten nach der Empfangszeit** ergibt ebenfalls unbekannte Aktualität. Bis zu 5 Minuten Uhrabweichung werden toleriert. Bloßes Warten bestätigt ein abgelehntes zukünftiges Datum nicht: Eine weitere erfolgreiche Antwort mit einer Zeit innerhalb der Toleranz ist erforderlich. Die ursprüngliche Stationszeit bleibt in `observation_time` sichtbar.

Ein lokaler Timer aktualisiert Aktualität und Verfügbarkeit zwischen Abrufen, auch bei Netzwerkausfällen. Ein wiederholter identischer RSS-Abruf verlängert die Aktualität nicht. Diagnoseentitäten erzeugen keine zusätzlichen HTTP-Anfragen. Die Karteneinstellung `stale_after` ist eine separate Warnung in Minuten (Standard 180) und steuert die Verfügbarkeit der Integration nicht.

Diagnosesensoren werden auch nach der ersten Antwort ohne Datum erstellt:

| Schlüssel | Zweck |
| --- | --- |
| `freshness` | Enum `fresh`, `stale`, `unknown`, von Home Assistant übersetzt. Beschreibt die letzte gelesene Beobachtung unabhängig vom Erfolg der Anfrage. Attribute: `last_request_success` und `max_observation_age_hours`. |
| `last_successful_fetch` | UTC-Zeit des abgeschlossenen Abrufs und Parsens einer unterstützten Beobachtung, auch bei wiederholten, alten oder undatierten Daten. HTTP-Fehler, Zeitüberschreitungen und ungültiges RSS ändern sie nicht. Bestätigt keine Aktualität. |
| `observation_time` | Stationszeit der Beobachtung, bei Quellenausfällen beibehalten; unbekannt, wenn die zuletzt gelesene Antwort keine gültige Zeit enthält. |

Bei Quellenausfällen sind Messungen nicht verfügbar, während die Diagnose die letzten Werte behält; die Beobachtung kann weiterhin veralten. Stationsmetadaten bleiben verfügbar. Diagnosedaten liegen während des geladenen Eintrags im Speicher; nach dem Start ist weiterhin ein erster erfolgreicher Abruf nötig. Gültiges RSS garantiert keine aktuelle Wetterlage. Die tatsächliche Aktualität der derzeitigen Quelldaten wurde bei dieser Änderung nicht untersucht.

Jede Station stellt eine `weather`-Entität mit aktuellen Beobachtungen bereit. Verwenden Sie ihre tatsächliche ID in der Pogoda.by-Karte oder in der integrierten Wetterkarte (`show_forecast: false`). Bestehende Konfigurationen mit `station` funktionieren weiterhin. Numerische Messwerte besitzen device_class, state_class und die Standardeinheiten von Home Assistant.

## Überprüfung

Offline-Tests für das Parsen von JSON/RSS verwenden die Python-Standardbibliothek:

```powershell
python -m unittest discover -s tests -v
node --check custom_components/pogoda_by/frontend/pogoda-by-card.js
node --test tests/test_card.cjs
```

Überprüfung der aktuellen Antworten der Website ohne Installation von Home Assistant:

```powershell
python tools/check_live.py --country BY --station 26851
python tools/check_live.py --country PL --station 12372
```

Das Skript liest nur öffentlich zugängliche Daten. Es ändert die Home-Assistant-Konfiguration nicht. Zur Diagnose von Meldungen der Integration können Sie vorübergehend aktivieren:

```yaml
logger:
  logs:
    custom_components.pogoda_by: debug
```

## Prüfstatus dieser Version

Für Version 0.3.1 bestehen lokal **86 Python-Tests und 28 Tests der Kartenlogik** sowie Prüfungen von Syntax, Übersetzungsschlüsseln und Leerzeichen. Die Kartentests verwenden einen minimalen DOM-Ersatz, die Koordinator-, Sensor-, Options- und Registrierungstests Nachbildungen der Home-Assistant-APIs; damit ist die Funktion im tatsächlichen Frontend noch nicht nachgewiesen.

Echte API/RSS-Antworten, Ressourcenregistrierung, Recorder-Verlaufsdiagramm und Darstellung auf Computer und Mobilgerät müssen noch geprüft werden. Einzelheiten auf Russisch: [Prüfstatus](../VALIDATION.md). Die angestrebte Mindestversion bleibt Home Assistant 2025.1; die tatsächliche Laufzeitkompatibilität ist noch nicht bestätigt.

## Quellen

- Marketplace: https://www.home-assistant.io/integrations/marketplace/
- Wechsel von HACS: https://contributors.home-assistant.io/marketplace/how-it-works/
- Katalog: https://pogoda.by/api/v2/weather-fact/all-cities
- RSS: https://pogoda.by/rss/weather?station=26851
- Home-Assistant-Dokumentation: https://contributors.home-assistant.io/core/integrations/config-entries/
- Datenabruf: https://contributors.home-assistant.io/core/integrations/fetching-data/

Die Daten werden von Belhydromet bereitgestellt. Das Projekt ist keine offizielle Integration von Belhydromet.
