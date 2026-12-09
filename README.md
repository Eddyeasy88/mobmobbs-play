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

### Automatische Verwaltung (dauerhafte Regel seit 09.12.2026)

Die Obergrenzen bleiben. Die Verwaltung übernimmt das vorhandene Werkzeug `werkzeuge/veroeffentlichung_pruefen.py`
(kein zweites Werkzeug). Verzeichnis aller veröffentlichten Versionen: `werkzeuge/versionen.json` (Arbeitspaket, Datum,
Build, Quellstand im privaten Repository, Schutz, Prüfnachweis).

- Neue Testversionen ersetzen bevorzugt ältere Testversionen **desselben Arbeitspakets** (älteste zuerst).
- Gibt es keine ersetzbare Version desselben Arbeitspakets, wird die **älteste ungeschützte** Testversion entfernt; bei
  Bedarf weitere veraltete, ungeschützte Versionen, bis beide Obergrenzen eingehalten sind.
- **Verbindliche Referenzversionen** (`schutz: referenz`) und **ausdrücklich geschützte** Versionen (`schutz: geschuetzt`)
  werden nie automatisch entfernt.
- Entfernt wird nur, wenn der **Quellstand gesichert** ist (Commit im angegebenen Zweig des privaten Repositorys, geprüft
  über die GitHub-Schnittstelle).
- Entfernen betrifft nur den veröffentlichten Build: Er wird in den Zweig `archiv` verschoben und aus `main` genommen.
  Quellcode und Versionsgeschichte bleiben unberührt.
- Die neue Version muss vorher **vollständig gebaut und geprüft** sein (Prüfnachweis im Verzeichnis, `version.json` passt
  zum Build).
- **Rückfrage** beim Auftraggeber nur, wenn die Obergrenzen ohne Entfernen geschützter Versionen nicht einzuhalten sind.

Ablauf einer Veröffentlichung (nach Freigabe):

```
# neuer Ordner + Eintrag in werkzeuge/versionen.json + Startseite/README, dann einchecken
git commit …
python3 werkzeuge/veroeffentlichung_pruefen.py verwalten <neuer-ordner>              # Plan
python3 werkzeuge/veroeffentlichung_pruefen.py verwalten <neuer-ordner> --anwenden   # archiv + main
git push origin main                                                                 # Hook prüft erneut
```

## Archiv

- Automatisch archiviert am 2026-12-09: `ausweichmodus-ap22-praxistest/` (Build `c36832b3a6`, AP22, Quellstand `prototyp/ausweichmodus` `e95f605`) – ersetzt durch `ausweichmodus-ap22-vergleichstest/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-09: `ausweichmodus-grau-3/` (Build `47435df1cd`, AP22, Quellstand `prototyp/ausweichmodus` `c53f983`) – ersetzt durch `ausweichmodus-ap22-praxistest-2/` (älter, gleiches Arbeitspaket).
- Archiviert am 08.12.2026 (Zweig `archiv`): `ausweichmodus-ap22/` (Build `c1ffa9a6f0`, AP22 Schritt 2 – nicht abgenommen,
  keine Grundlage der weiteren Umsetzung). Auf Anweisung des Auftraggebers (nur eine Grauprobe online):
  `ausweichmodus-grau/` (Build `a208c64658`) und `ausweichmodus-grau-2/` (Build `e9e40f10c8`).
- Archiviert am 08.12.2026 (Zweig `archiv`, Freigabe des Auftraggebers): `spiel-sprache-ap17-4/` (bisher aktuelle
  Gesamtversion, Build `19373b3982`) und `spiel-bereinigung-ap15/` (bisher Rückfall, Build `0bb0a476a8`).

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

### Spielmodus – AP22 Ausweichmodus, Arena-Vergleichstest (09.12.2026)

Ordner `ausweichmodus-ap22-vergleichstest/` (Build `f959838ad3`, Branch `prototyp/ausweichmodus` `b117dfc`; Freigabe des Auftraggebers 09.12.2026 15:13):
Stand von Praxistest 2, dazu im Testschalter „Test“ die Arenawahl: Weltbaum-Arena (Variante A, unverändert) oder eine
echte Kugelduell-Arena – Mooslichtung, Kristallgrotte, Wolkeninsel (Variante B: Geometrie, Boden, Hindernisse,
Untergrund, Licht und Kamera wie im Duell; Insekten und Ausweichmechanik statt des Duellgegners). Der Wechsel baut den
Modus neu auf. Bekannte, vorläufig akzeptierte Einschränkungen in B: Insekten und Angriffe ignorieren die Hindernisse,
Königskäfer-Angriffe rechnen mit dem größten Radius, zeitgesteuerte Duellgefahren aus, kein Arenabefall. Startstufe,
Befall, Leistungsanzeige und Protokoll über „!“ wie bisher; eigener Test-Spielstand.
Link: https://eddyeasy88.github.io/mobmobbs-play/ausweichmodus-ap22-vergleichstest/

### Spielmodus – AP22 Ausweichmodus, iPhone-Praxistest 2 (09.12.2026)

Ordner `ausweichmodus-ap22-praxistest-2/` (Build `5fed7456df`, Branch `prototyp/ausweichmodus` `1b9b6a3`; Freigabe des Auftraggebers 09.12.2026):
Testprofil wie Praxistest 1, dazu Bewegungsgefühl wie im Kugelduell (Spielwerte, Taumeln und sichtbare Kugelgröße 1,15
aus dem Duellprofil) und physische Käfer (Kollisionskörper je Art; langsam heranrollen befreit, zu schnell prallt ab,
Panzerkäfer mit Schwung knacken; Felsenwucht/Randbrecher befreien immer). Kollisions- und Sammelwerte sind vorläufige
Testwerte. Testschalter „Test“, Leistungsanzeige, Protokoll über „!“ wie bisher. Eigener Test-Spielstand
(`user://ausweich_test/spielstand.json`, derselbe wie Praxistest 1).
Link: https://eddyeasy88.github.io/mobmobbs-play/ausweichmodus-ap22-praxistest-2/

### Spielmodus – AP22 Ausweichmodus, iPhone-Praxistest (09.12.2026)

Ordner `ausweichmodus-ap22-praxistest/` (Build `c36832b3a6`, Branch `prototyp/ausweichmodus` `e95f605` = gestalterischer
Zwischenstand 3 `adf5059` plus Messanbindung und Testschalter; Freigabe des Auftraggebers 09.12.2026): eigenständiges
Testprofil des Ausweichmodus mit eigenem Test-Spielstand (`user://ausweich_test/spielstand.json`). Erklärlevel, Stufen
1–3, Endlos-Lauf und Königskampf auf der Weltbaum-Arena (`arena_002`). Nur in diesem Build: Testschalter „Test“ auf der
Teamauswahl (Startstufe, Befall an/aus), Leistungs- und Speicheranzeige am unteren Rand (Bilder/s, längstes Bild,
Dreiecke, Zeichenaufrufe, Speicher), Fehler- und Leistungsprotokoll über „!“ (Messungen je Bereich, Laden, Betreten).
„Zurück“ auf der Teamauswahl verlässt den Modus und betritt ihn neu.
Link: https://eddyeasy88.github.io/mobmobbs-play/ausweichmodus-ap22-praxistest/

### Aktueller Entwicklungsstand – AP20 Embleme, Testversion zur praktischen Abnahme (03.12.2026)

Ordner `ap20-abnahme/` (Build `ca6d337782`, aus `architektur/basis` `7cad9b4`): Hauptspiel mit Emblemsystem (zehn Embleme
des ersten Kapitels, Katalog über den Knopf „Embleme“ rechts im Sternenhimmel des Knotens der Erkenntnis, Detailansicht,
Profilauswahl, Freischaltmomente, gemeinsame Würdigung rückwirkend erhaltener Embleme, ausstehende Würdigungen im Spielstand).
Eigener Spielstand `user://mobbmobs2/ap20_abnahme.json`, Start mit dem Testspielstand `ap19_abnahme_v4` (Kapitel
abgeschlossen); die rückwirkende Würdigung erscheint nach der ersten Rückkehr auf die Insel. Testfunktionen (u. a. Embleme
zurücksetzen, Moment je Seltenheit) über „Test“ im Reiter „Sternenstaub“ – nur in diesem Build. Leistungs- und
Speicheranzeige in jedem Spielbereich. Ersetzt `ap19-abnahme/` (archiviert im Zweig `archiv`).
Link: https://eddyeasy88.github.io/mobmobbs-play/ap20-abnahme/

### Spielmodus-Prototyp – AP21 Sternengürtel, gemeinsamer Testbuild (07.12.2026)

Ordner `sternenguertel-ap25-sicherung/` (Build `06bbc91ba7`, Branch `prototyp/sternenorbit` `5746901`) – Prüfbuild der
Sicherung vom 08.12.2026: derselbe Sternengürtel-Zugang wie `60113b39d5`, gebaut aus dem wiederhergestellten und im
Repository gesicherten Quellcode (Spieldateien byte- bzw. token-gleich). Gleicher Testspielstand-Pfad wie
`sternenguertel-ap25/` (`user://mobbmobs2/sternenguertel_virell.json`) – ein dort begonnener Spielstand wird
weiterverwendet. Link: https://eddyeasy88.github.io/mobmobbs-play/sternenguertel-ap25-sicherung/

Ordner `sternenguertel-ap25/` (Build `60113b39d5`, Branch `prototyp/sternenorbit` `05d58f3`) – AP25 vorgezogen:
Sternengürtel-Zugang auf Virell. Hauptspiel mit eigenem Testspielstand (`user://mobbmobs2/sternenguertel_virell.json`,
Start aus `data/testdaten/sternenguertel_virell_v4.json`: erster Zyklus, drei eigene Mobbmobs, 40 Kristalle). Stern am
Weltbaum → Sternengürtel (AP21-Stand ac79b56529) → Lauf → Ergebnis → „Zum Weltbaum“. Vorschau einer gewachsenen
Spirale: `?sternenguertel_zyklen=3`. Link: https://eddyeasy88.github.io/mobmobbs-play/sternenguertel-ap25/

Ordner `sternenportal-ap21-q/` (Build `ac79b56529`, Branch `prototyp/sternenorbit` `e103678`) – Korrekturbuild zum
iPhone-Praxistest: Teamauswahl ohne waagrechten Überlauf (Teamplätze aus den Arten, höchstens ein Exemplar je Art;
Spalten nach Bildschirmbreite; Herzen und Name unter dem Porträt), Browser-Neigungsfreigabe nur über den eigenen Knopf
„Neigung aktivieren“ (Geschwindigkeitsknopf ändert nur das Tempo). Sonst wie 578063ed04.
Link: https://eddyeasy88.github.io/mobmobbs-play/sternenportal-ap21-q/

Ordner `sternenportal-ap21-q/` (Build `578063ed04`, Branch `prototyp/sternenorbit` `f4969c9`) – abschließender
iPhone-Praxistest: individuelle Mobbmob-Exemplare (Form, Grundoptik, Name, Lebenszustand, ausgerüstete Aura und Spur
aus dem zentralen Spielstand) in Stamm, Hüterwelt und allen Bonusleveln; schlichter Schatten ohne Farbring;
automatische Heilherzen bei 4000 und 8000 Laufpunkten (Testwerte, höchstens 2 je Lauf) mit Darstellung im
Gewinnfenster und Abschnitt „Heilung“ im Ergebnis. Isolierter Test-Spielstand im Hauptspielformat (sechs
Testexemplare, mehrere verletzt). Link: https://eddyeasy88.github.io/mobmobbs-play/sternenportal-ap21-q/

Ordner `sternenportal-ap21-q/` (Build `69bff210e0`, Branch `prototyp/sternenorbit` `38eb06d`) – Praxistest, mobile
UI-Optimierung: Fruchtfenster passt ohne Scrollen auf iPhone-Höhen (Navigation fest unten, größere Frucht, schwarzes
Rechteck hinter der Frucht behoben, Bild unter der Ernteinfo entfernt, nach der Ernte nur geernteter Gegenstand und
Wartezeit); Hüterwelt ohne großen Titel und Hüterporträt, Fruchtfortschritt als kleine Plakette, Kamerarahmen nutzt
die frei gewordene Fläche; Diagnoseknopf zeigt echte Fehler (rot) getrennt von Leistungshinweisen (blau).
Eigener Test-Spielstand. Link: https://eddyeasy88.github.io/mobmobbs-play/sternenportal-ap21-q/

Ordner `sternenportal-ap21-q/` (Build `1674023724`, Branch `prototyp/sternenorbit` `fb156c3`) – Abschlussbuild zum
Praxistest: verbindliche Puzzlesammlung (Moosfunken, Kreidestrich, Runenkreis, Blütenregen, Meisterpuzzle
Regenbogenbrücke), Wochenfrüchte Sternenlampion, Mondwiege und Frostzapfen mit eigenen Pools (6 Epic, 5 Mythic),
aufbewahrte reife Frucht beim Wochenwechsel, Ausschluss besessener Kosmetik bei der Ernte, Ersatzbelohnung (Testwerte),
neun nachgeschärfte Kosmetiken, lesbare Siegessprüche, Testfunktionen für alle Ernte- und Wochenzustände (Zahnrad →
Belohnungstest). Enthält die Korrekturen K01–K08. Weiterhin enthalten: Belohnungssystem B1–B11,
Puzzlesammlung mit Meisterpuzzle, Gewinnausschüttung mit Gewinnbühne, Qualitätsüberarbeitung aller 58 Kosmetiken mit
gemeinsamer Kosmetikarchitektur und echten Vorschauen, Kosmetik-Galerie (Zahnrad → Kosmetik), Fantasy-Sternfrüchte
(Sternenlampion, Mondwiege, Frostzapfen) mit Sternvollendung und Ernte, ausgerüstete Auren und Spuren an den Kugeln
(Anlegen im Detailblatt vollständiger Puzzles), Geschwindigkeitsstufen ×1/×1,5/×2 mit festem Physiktakt.
Eigener Test-Spielstand. Link: https://eddyeasy88.github.io/mobmobbs-play/sternenportal-ap21-q/

### Spielmodus-Prototyp – AP21 Sternenportal, Qualitätsrunde (06.12.2026, im selben Ordner ersetzt)

Ordner `sternenportal-ap21-q/` (Build `f123e4e3a0`, Branch `prototyp/sternenorbit` `0322bd4`): alle Verbesserungen der
Qualitätsrunde – Sternbild-Oberfläche auf allen Flächen des Sternenportals, Kamera-Einführung beim ersten Besuch
(Neigen · Wischen · Fest), Werkstatt-Materialien, Effekte, Hüterwelt-Gestaltung, Pilze, Stationsfassungen, Wurzelschleuder,
Sternfrucht; Hüterwelt wird erst bei Bedarf (Portal füllt sich) im Spiel geladen und im Portalflug vorgewärmt; weniger Ringe in der Rinde; adaptive 3D-Auflösung im Hauptfeld (100–85 % der Grundauflösung). Kosmetik-Vorschau über die Adresse, z. B. `?kosmetik=weltenkern,sonnenkorona,phoenixglut;komet`.
Automatischer Schnelltest über das Zahnrad → „Leistung“ (Bericht mit Kopierfunktion). Eigener Test-Spielstand,
Hauptspiel unberührt. Die bisherige Fassung `sternenorbit-ap21/` bleibt zum Vergleich.

Link: https://eddyeasy88.github.io/mobmobbs-play/sternenportal-ap21-q/

### Spielmodus-Prototyp – AP21 Sternenportal, Fassung 3 (04.12.2026)

Ordner `sternenorbit-ap21/` (Build `691ee71e4b`, Branch `prototyp/sternenorbit` `4b84461`): drei Mobbmobs in Reihenfolge wählen →
Hauptfeld Weltbaumstamm (halb dreidimensional: Kamera immer von vorne, Kugeln wandern auch um den Stamm herum; Wurzelschleuder,
Pilzkonsolen, Blüten, Kristalle, Ranken, Astloch-Tunnel; Fähigkeiten verändern den Stamm) → Portal lädt sich durch Treffer →
wer hineinfliegt, öffnet sein Level: die Sternenwerk-Schale mit Fähigkeiten, je Form verwandelt; die erspielten Punkte
bestimmen die Zahl der Kugeln (in Reihenfolge). Bis zu drei Portale je Lauf, jeder Mobbmob einmal. Eigener Test-Spielstand
`user://sternenportal_test/stand.json`, Hauptspiel und Spielstand unberührt. Testwerkzeuge über das Zahnrad. Beispielwerte.

Link: https://eddyeasy88.github.io/mobmobbs-play/sternenorbit-ap21/

### Erweiterungstest – AP-14, Korrektur Start 2 (30.11.2026)

Ordner `erweiterungstest-ap14-k2/` (Build `7e5355a59b`, Branch `erweiterungstest` `df26191`): technischer Folgezyklus
zum Nachweis, dass neue Kapitel ohne Codeänderung hinzukommen.
Link: https://eddyeasy88.github.io/mobmobbs-play/erweiterungstest-ap14-k2/
