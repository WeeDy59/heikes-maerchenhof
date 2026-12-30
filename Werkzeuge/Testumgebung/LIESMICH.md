# Testumgebung ohne Unity

Führt den echten Spielcode in einer nachgebauten, einfachen Unity-Umgebung aus. Sie ersetzt keinen Test in Unity oder auf dem Handy.

Dafür eine Projektdatei außerhalb des Repositorys anlegen (.NET 8, Paket `SkiaSharp` samt `SkiaSharp.NativeAssets.Linux.NoDependencies`, Ausgabename `sim`), die `Werkzeuge/Testumgebung/*.cs` und `Assets/_Project/Scripts/**/*.cs` ohne den Ordner `Editor` einbindet. Die Umgebungsvariable `SIMDIR` bestimmt, wo die Bilder landen.

- `sim bot 200000 [Kapitel]` spielt die Geschichte durch, auf Wunsch ab einem späteren Kapitel
- `sim ui|neu|feste|land breit [gross]` öffnet Fenster und Gebiete im Format 20:9, wahlweise mit großer Schrift
- `sim alt <Ordner> [Minuten] [bild]` lädt eine `savegame.json` aus einer älteren Version, vergleicht jeden Wert, spielt weiter und meldet jeden `VERLUST`
