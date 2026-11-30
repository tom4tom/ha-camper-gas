<p align="center"><img src="custom_components/camper_gas/brand/logo.png" alt="24db Camper Gas" width="309"></p>

# Camper Gas (Mopeka)

Eigene Home-Assistant-Integration für Gasflaschen mit Mopeka-Füllstandssensor. Abgeleitet von der mitgelieferten
Integration "Mopeka" (Apache License 2.0, siehe NOTICE), ergänzt um:

- Füllstand in Prozent und Inhalt in Kilogramm
- Füllgewicht und volle Füllhöhe als Einstellung (Zahnrad)
- fertiges Dashboard mit einem Abschnitt je Flasche

Stand: Testversion 0.1.0, auf einem Home Assistant mit echtem Sensor und Dashboard getestet. Kein Angebot von
Mopeka oder Home Assistant.

## Voraussetzungen

- Home Assistant ab 2026.11 mit Bluetooth in Reichweite des Sensors
- Mopeka-Füllstandssensor (getestet mit Pro Check)

## Installieren

Mit HACS:

1. HACS, Menü oben rechts, "Benutzerdefinierte Repositories".
2. `https://github.com/tom4tom/ha-camper-gas` eintragen, Typ "Integration".
3. "Camper Gas (Mopeka)" herunterladen, Home Assistant neu starten.

Von Hand: Ordner `custom_components/camper_gas` nach `/config/custom_components/` kopieren, Home Assistant neu
starten.

## Einrichten

1. Einstellungen, Geräte & Dienste, Integration hinzufügen, "Camper Gas". Sensor, Medium, Füllgewicht und volle
   Füllhöhe angeben.
2. Die Integration "Mopeka" für denselben Sensor danach entfernen und unter "Entdeckt" ignorieren (beide melden ihn
   als gefunden).
3. Dashboard: Einstellungen, Dashboards, Dashboard hinzufügen, "Camper Gas" wählen. Alternativ ein leeres
   Dashboard anlegen und im Raw-Editor eintragen:

```yaml
strategy:
  type: custom:camper-gas
```

## Grenzen

- Prozent und Kilogramm sind linear aus der Füllhöhe gerechnet; die Wölbung der Flasche ist nicht berücksichtigt.
- Die Vorgabe von 340 mm als volle Füllhöhe der 11-kg-Flasche ist eine Schätzung. An der eigenen vollen Flasche
  ablesen und eintragen.
- Ohne brauchbare Messung (Messqualität 0) bleiben Füllhöhe, Prozent und Kilogramm unbekannt.
- Keine Sicherheitseinrichtung: Die Werte ersetzen keine Prüfung der Gasanlage.
