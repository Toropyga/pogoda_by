# Pogoda.by Card — 0.3.1

[Полная инструкция на русском](CARD.ru.md)

A dependency-free custom dashboard card for the Pogoda.by integration. Displays observed weather, sensor units, wind, pressure and observation time; optional humidity, gusts and visibility only appear when available. Includes an optional Home Assistant temperature history graph, a station picker, five interface languages (EN/RU/BE/PL/DE), theme support and compact mode.

## Install

Starting with **integration version 0.2.0**, the card is bundled in `custom_components/pogoda_by/frontend/pogoda-by-card.js` and installed/updated with the integration.

1. Install or update Pogoda.by and restart Home Assistant. For a manual install, copy the entire `custom_components/pogoda_by` folder to `/config/custom_components/`.
2. Add a station if this is your first installation. Existing station entries are retained on updates.
3. Refresh your browser; add **Pogoda.by Card** from the dashboard card picker and select your station.

The integration automatically serves and registers `/pogoda_by/pogoda-by-card.js?v=0.3.1` as a module when resources are managed in storage (the normal UI mode). No separate copy to `www` or second HACS repository is needed. Registration runs once for the whole integration, before station data is fetched. Updates change the resource URL's version without creating duplicates. Adding the card to a dashboard is still a user action.

Existing manual resource records at `/local/pogoda-by-card.js` (including query strings) are migrated to the bundled URL. Duplicate records at these two known local paths are consolidated; unrelated resources and the old file on disk are retained.

### YAML-managed resources

For `lovelace.resource_mode: yaml`, add the following to your existing configuration; the integration does not modify user YAML:

```yaml
lovelace:
  resource_mode: yaml
  resources:
    - url: /pogoda_by/pogoda-by-card.js?v=0.3.1
      type: module
```

Before Home Assistant 2026.2, retain the existing `mode: yaml` instead of `resource_mode`. Do not switch a dashboard's mode solely for this card. Reload resources or restart HA, then refresh the browser. Update the URL version manually after upgrades. YAML dashboard definitions can still use storage-managed resources; it is the resource collection's mode that matters.

If automatic registration fails, check the integration log and register the same URL manually as a JavaScript module in Settings → Dashboards → Resources.

Select the station in the editor or set `entity` to its actual Pogoda.by weather entity (example below). The station diagnostic sensor is also accepted. Existing `station: BY_26851` configurations still work. If both keys are present, `entity` takes precedence. The same weather entity works in the standard `weather-forecast` card with `show_forecast: false` for current observations.

```yaml
type: custom:pogoda-by-card
entity: weather.pogoda_by_minsk
show_graph: true
show_details: true
show_observation: true
hours_to_show: 24
stale_after: 180
compact: false
language: auto
```

`station` uses `COUNTRY_STATION_ID`. Sensor discovery uses the entity registry's stable unique IDs, so renamed entity IDs are supported. `name` overrides the title. `hours_to_show` accepts 1–168; `stale_after` accepts 5–10080 minutes. `language`: `auto`, `en`, `ru`, `be`, `pl`, `de`. Existing Lovelace visibility/grid options are retained by the editor. Provider descriptions are not translated.

If registry access is unavailable, an optional `entities` mapping can explicitly set any of `temperature`, `pressure`, `pressure_trend`, `wind_speed`, `wind_direction`, `condition`, `observation_time`, `station`, `humidity`, `wind_gust`, `visibility` to real sensor entity IDs. With explicit mappings, `station` is optional.

## YAML card options

| Field | Default | Meaning and accepted values |
| --- | --- | --- |
| `type` | — | Required. Use `custom:pogoda-by-card`. |
| `entity` | — | Pogoda.by `weather.*` entity or diagnostic station `sensor.*`. Takes precedence over `station`. |
| `station` | — | Station key such as `BY_26858`. Alternative to `entity`. |
| `entities` | — | Mapping of measurement keys to actual `sensor.*` IDs. Overrides automatic discovery per key. Can also be used alone. `temperature` `pressure` `pressure_trend` `wind_speed` `wind_direction` `condition` `observation_time` `station` `humidity` `wind_gust` `visibility`. |
| `name` | — | Custom title (text). Defaults to the station name. |
| `compact` | `false` | Boolean. Enable for the compact layout. |
| `show_details` | `true` | Boolean. Show wind and pressure. The full view also shows available humidity, gust and visibility readings. |
| `show_graph` | `true` | Boolean. Show temperature history in full view. Requires recorded temperature data. |
| `hours_to_show` | `24` | History length in hours, integer 1–168. Applies when the graph is visible. |
| `show_observation` | `true` | Boolean. Show the observation date and time. The freshness indicator remains visible when disabled. |
| `stale_after` | `180` | Age threshold in minutes for the card’s stale indicator, integer 5–10080. The integration polling interval is configured separately. |
| `language` | `auto` | Interface language: `auto` (Home Assistant), `en`, `ru`, `be`, `pl`, `de`. |

## Full and compact views

In the visual editor, select **Card view → Full view / Compact view**. The existing boolean YAML option is retained: `compact: false` selects the default full view; `compact: true` selects a separate compact layout.

| Content | Full view | Compact view |
| --- | --- | --- |
| Station, icon, temperature, conditions | Large weather block | Horizontal header; long text is truncated with a tooltip |
| Wind and pressure | Detailed blocks | Short row with direction/trend also available in tooltips |
| Humidity, gusts, visibility | When available | Hidden |
| Freshness and observation time | Status and footer | Status and a short time row |
| Temperature history | If `show_graph: true` | Hidden |
| Default Sections width | 12 columns | 6 columns |

```yaml
type: custom:pogoda-by-card
station: BY_26850
compact: true
```

`show_graph` and `hours_to_show` are ignored in compact view, but their values are retained for returning to full view. History controls are disabled in the compact editor. `show_details: false` hides the wind/pressure row; `show_observation: false` hides the observation time. The freshness indicator stays visible.

Freshness uses the actual observation timestamp. Missing or invalid timestamps are never marked fresh. Units come directly from Home Assistant sensors. No forecast or missing measurements are synthesized. The history graph uses the built-in `history-graph` through `loadCardHelpers` and requires Recorder/History with recorded temperature data. The card does not poll the weather service.

For updates, replace/update the whole integration, restart Home Assistant and refresh the browser. Storage-managed resource URLs update automatically; update the version manually for YAML-managed resources. Run `node --test tests/test_card.cjs` for logic tests in a minimal simulated DOM (Node.js 22+). For local browser tests, run `node tools/test_card.cjs` (Node.js 22+, Chrome; override its path with `CHROME_BIN`). A local demo is in `tools/card-preview.html`; serve the repository over HTTP. Its data and graph are illustrative. Tests with a simulated host do not substitute for verification in a running Home Assistant instance.
