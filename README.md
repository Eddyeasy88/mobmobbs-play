# mobmobbs-play

Web-Testversionen von MOBMOBBS (GitHub Pages): **https://eddyeasy88.github.io/mobmobbs-play/**

Nur Testveröffentlichungen, kein offizielles Spiel. Zahlen sind Prototyp-Testwerte, keine Balance. Der Quellcode liegt
im privaten Repository `Mobmobbs`.

## Regel für Veröffentlichungen (verbindlich seit 02.12.2026)

- **Online stehen grundsätzlich nur:**
  - die aktuelle Mobbmobs-Gesamtversion
  - die vorherige freigegebene Gesamtversion als Rückfallmöglichkeit
  - der aktuelle Entwicklungsstand
  - der Erweiterungstest für zukünftige Kapitel
  - bei Bedarf separate Spielmodus-Prototypen
- **Obergrenzen, keine Zielwerte:** höchstens **8** gleichzeitig veröffentlichte Testversionen und höchstens **500 MB**
  veröffentlichter Seitenumfang.
- **Vor jeder Veröffentlichung** (Push nach `main`) läuft die Größenprüfung `python3 werkzeuge/veroeffentlichung_pruefen.py`.
  Als Git-Hook prüft `werkzeuge/pre-push` das automatisch und bricht bei Überschreitung ab
  (`cp werkzeuge/pre-push .git/hooks/pre-push && chmod +x .git/hooks/pre-push`).
- **Veröffentlicht wird nur auf ausdrückliche Anweisung** des Auftraggebers. Umsetzungsfreigabe und Veröffentlichung
  sind getrennt.
- Ältere Versionen werden nicht gelöscht, sondern in den Zweig `archiv` verschoben.

## Archiv

Der Zweig **`archiv`** (nicht veröffentlicht) enthält den vollständigen Stand vom 02.12.2026 (Commit `a0cfb5b`):
alle 177 bisherigen Testversionen, die frühere Startseite (Kampfprototyp) und die frühere, vollständige Beschreibung
aller Versionen in seiner README.

Eine Version wieder online stellen (nur mit Freigabe und innerhalb der Obergrenzen):

```
git checkout archiv -- <ordner>
python3 werkzeuge/veroeffentlichung_pruefen.py   # nach dem Commit, vor dem Push
```

Hinweis: Das Archiv verkleinert die veröffentlichte Seite, nicht aber das Repository selbst. Der Git-Verlauf mit allen
früheren Versionen bleibt erhalten (etwa 3,9 GB); er wird nicht umgeschrieben.

## Aktive Testversionen

### Aktuelle Gesamtversion – AP17.4 Sprachtest Deutsch/Englisch (01.12.2026)

Ordner `spiel-sprache-ap17-4/` (Build `19373b3982`, aus `architektur/basis` `78aa1da`, AP17 abgeschlossen): Hauptspiel
mit wählbarer Sprache (Menü → Einstellungen → Sprache). Eigener Spielstand `user://mobbmobs2/test_ap17_4.json`,
Start „Bosskampf frei“.
Link: https://eddyeasy88.github.io/mobmobbs-play/spiel-sprache-ap17-4/

### Vorherige Gesamtversion (Rückfall) – AP15.3 Bereinigung (30.11.2026)

Ordner `spiel-bereinigung-ap15/` (Build `0bb0a476a8`, aus `architektur/basis` `29b3861`, praktisch abgenommen):
Hauptspiel nach der Bereinigung AP15.3. Eigener Spielstand `user://mobbmobs2/test_ap15.json`, Start „Bosskampf frei“.
Link: https://eddyeasy88.github.io/mobmobbs-play/spiel-bereinigung-ap15/

### Aktueller Entwicklungsstand – AP19 Kosmetik, Testversion zur Gesamtabnahme (03.12.2026)

Ordner `ap19-abnahme/` (Build `021e4b70c8`, aus `architektur/basis` `c6c4bb7`): Hauptspiel mit dem vollständigen
Kosmetiksystem (55 Gegenstände, Sternenstaubsammlung, Anprobe mit Kamerabausteinen, Siegesmomente in Labyrinth, Duell und
Hüterkampf, Hüter-Siegesfoto, Erinnerungsrahmen, Sets, geheime Kombinationen, Jahreszeiten).
Eigener Spielstand `user://mobbmobs2/ap19_abnahme.json`, Start mit dem Testspielstand `ap19_abnahme_v4` (Geschichte
erlebt, alle drei Mobbmobs voll entwickelt, alle Labyrinthe, Hüter mit allen dreien besiegt, alle 55 Gegenstände,
Trophäenrahmen). Testfunktionen (Heilen, Formen, Rahmenstufen, Jahreszeit, Sets/Kombinationen, Fotos zurücksetzen) über
„Test“ im Reiter „Sternenstaub“ – nur in diesem Build. Leistungs- und Speicheranzeige in jedem Spielbereich.
Ersetzt `ap18-6-abschluss/` und `ap19-3-kosmetikprobe/` (archiviert im Zweig `archiv`).
Link: https://eddyeasy88.github.io/mobmobbs-play/ap19-abnahme/

### Erweiterungstest – AP-14, Korrektur Start 2 (30.11.2026)

Ordner `erweiterungstest-ap14-k2/` (Build `7e5355a59b`, Branch `erweiterungstest` `df26191`): technischer Folgezyklus
zum Nachweis, dass neue Kapitel ohne Codeänderung hinzukommen.
Link: https://eddyeasy88.github.io/mobmobbs-play/erweiterungstest-ap14-k2/
