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

Eingestelltes Arbeitspaket (nur auf Auftrag): `python3 werkzeuge/veroeffentlichung_pruefen.py einstellen <AP> --grund "…"
[--anwenden]` archiviert alle ungeschützten Versionen dieses Arbeitspakets auf dieselbe Weise (erstmals AP22, 09.12.2026);
Referenz- und geschützte Versionen bleiben.

## Archiv

- Automatisch archiviert am 2027-01-02: `phase1/` (Build `aadb65c699`, Untersuchung Virell, Quellstand `entwicklung/fahrten` `fea68a08`) – Untersuchung Virell eingestellt (Weltbaum-Ansichten abgenommen und im Hauptstand (01.01.2027), ersetzt durch phase2).
- Automatisch archiviert am 2026-12-29: `entwickler-labyrinth-faehigkeiten/` (Build `fbb3545de8`, AP23, Quellstand `entwicklung/faehigkeiten-testversion` `70027a4b`) – Platz für `phase1/`, vom Auftraggeber ausgewählt.
- Automatisch archiviert am 2026-12-29: `schatzwaechter-klimperich/` (Build `44661896af`, Probe B, Quellstand `entwicklung/probe-schatzwaechter` `b9dd5158`) – Platz für `phase1/`, vom Auftraggeber ausgewählt.
- Automatisch archiviert am 2026-12-28: `probe-bc-verbund/` (Build `1044099e62`, Probe B, Quellstand `entwicklung/probe-bc-verbund` `e2beaa3c`) – ersetzt durch `schatzwaechter-klimperich/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-27: `probe-b-erkundung/` (Build `3076561de0`, Probe B, Quellstand `entwicklung/probe-b-erkundung` `9dc8a0bc`) – ersetzt durch `probe-bc-verbund/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-27: `probe-d-steckbrief/` (Build `8838ebfc1c`, Probe D, Quellstand `entwicklung/probe-d-steckbrief` `e1d76327`) – Probe D eingestellt (Probe D vom Auftraggeber geprüft und als Grundlage bestätigt (27.12.2026 14:20); Platz für die Verbundprobe B und C).
- Automatisch archiviert am 2026-12-27: `probe-a-wasser/` (Build `ecafea4539`, Probe A, Quellstand `entwicklung/probe-a-wasser` `655727fa`) – Probe A eingestellt (auf dem iPhone geprüft und bestätigt 27.12.2026 14:20, Platz für Probe B; Build bleibt im Zweig archiv, Quellstand im Zweig entwicklung/probe-a-wasser).
- Automatisch archiviert am 2026-12-27: `v1-klang/` (Build `5fc769c74c`, F7b, Quellstand `entwicklung/ap21-basis` `ca92b4a6`) – ersetzt durch `entwickler-duellarena/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-27: `entwickler-labyrinth/` (Build `3a4df02f20`, AP23, Quellstand `entwicklung/entwickler-labyrinth` `be1c6b34`) – ersetzt durch `entwickler-labyrinth-faehigkeiten/` (älter, gleiches Arbeitspaket).
- Archiviert am 2026-12-26: `testzyklus2/` Build `eb8844574b` als `testzyklus2-eb8844574b/` – Inhalt ersetzt durch Build `9a02b24cfc`.
- Automatisch archiviert am 2026-12-26: `v1-zyklus1/` (Build `1467ada901`, V1-UI, Quellstand `entwicklung/ap21-basis` `0a74b464`) – ersetzt durch `testzyklus2/` (älteste ungeschützte Version).
- Archiviert am 2026-12-25: `v1-klang/` Build `ad9155ab33` (F7b, Quellstand `entwicklung/ap21-basis` `d7cb5220`) als `v1-klang-ad9155ab33/` – Inhalt ersetzt durch Build `5fc769c74c`.
- Archiviert am 2026-12-25: `v1-klang/` Build `b2f3075e65` (F7b, Quellstand `entwicklung/ap21-basis` `68a77b75`) als `v1-klang-b2f3075e65/` – Inhalt ersetzt durch Build `ad9155ab33`.
- Archiviert am 2026-12-25: `v1-klang/` Build `84438684d8` (F7b, Quellstand `entwicklung/ap21-basis` `67f5d198`) als `v1-klang-84438684d8/` – Inhalt ersetzt durch Build `b2f3075e65`.
- Archiviert am 2026-12-24: `sternenguertel-ap25/` (Build `60113b39d5`, AP25, Quellstand `prototyp/sternenorbit` `5746901`) – Auftrag des Auftraggebers 24.12.2026 15:25; Sternengürtel ist Teil des Hauptspiels.
- Automatisch archiviert am 2026-12-24: `ausweichmodus-integriert/` (Build `15dd5cb7cb`, AP22, Quellstand `entwicklung/ausweichmodus-integration` `6514f3ab`) – ersetzt durch `entwickler-labyrinth/` (älteste ungeschützte Version).
- Archiviert am 2026-12-24: `v1-zyklus1/` Build `b0d26fc639` (V1-UI, Quellstand `entwicklung/ap21-basis` `188bb918`) als `v1-zyklus1-b0d26fc639/` – Inhalt ersetzt durch Build `1467ada901`.
- Automatisch archiviert am 2026-12-24: `zuhause/` (Build `b9b442132c`, Zuhause, Quellstand `entwicklung/zuhause` `52b4a8c9`) – ersetzt durch `ausweichmodus-integriert/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-24: `ausweichlauf-ap22/` (Build `880292c7bc`, AP22, Quellstand `entwicklung/ausweichmodus` `8cff409f`) – ersetzt durch `ausweichmodus-integriert/` (älter, gleiches Arbeitspaket).
- Archiviert am 2026-12-24: `v1-zyklus1/` Build `3bcc1ee650` (V1-UI, Quellstand `entwicklung/ap21-basis` `bc0b016`) als `v1-zyklus1-3bcc1ee650/` – Inhalt ersetzt durch Build `b0d26fc639`.
- Automatisch archiviert am 2026-12-23: `sternenportal-ap21-q/` (Build `ac79b56529`, AP21, Quellstand `prototyp/sternenorbit` `e103678`) – Freigabe des Auftraggebers 22.12.2026 23:28 (Archivierung ap20-abnahme und sternenportal-ap21-q).
- Automatisch archiviert am 2026-12-23: `ap20-abnahme/` (Build `ca6d337782`, AP20, Quellstand `architektur/basis` `7cad9b4`) – Freigabe des Auftraggebers 22.12.2026 23:28 (Archivierung ap20-abnahme und sternenportal-ap21-q).
- Automatisch archiviert am 2026-12-20: `v1-gestaltung-spielweit/` (Build `72be7b9495`, V1-UI, Quellstand `entwicklung/ap21-basis` `8b37567`) – ersetzt durch `v1-zyklus1/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-19: `v1-gestaltung-insel/` (Build `736b295fc3`, V1-UI, Quellstand `entwicklung/ap21-basis` `9965d2d`) – ersetzt durch `v1-gestaltung-spielweit/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-19: `v1-referenz-insel/` (Build `c88c1d0170`, V1-UI, Quellstand `entwicklung/ap21-basis` `94a3990`) – ersetzt durch `v1-gestaltung-insel/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-19: `v1-oberflaeche/` (Build `d7f2e9569c`, V1-UI, Quellstand `entwicklung/ap21-basis` `0ddc47a`) – ersetzt durch `v1-referenz-insel/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-19: `f13-weltbaum-n7/` (Build `5367f66df7`, F13, Quellstand `entwicklung/ap21-basis` `4c31208`) – ersetzt durch `v1-oberflaeche/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-19: `f13-weltbaum/` (Build `37cca7d24b`, F13, Quellstand `entwicklung/ap21-basis` `345fb9d`) – ersetzt durch `v1-oberflaeche/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-17: `f13-weltbaum-n6/` (Build `a1f8a3afdf`, F13, Quellstand `entwicklung/ap21-basis` `616eb2b`) – ersetzt durch `f13-weltbaum-n7/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-17: `f13-weltbaum-n5/` (Build `b161a6f21c`, F13, Quellstand `entwicklung/ap21-basis` `af5554a`) – ersetzt durch `f13-weltbaum-n6/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-16: `f13-weltbaum-n4/` (Build `3fe72300ec`, F13, Quellstand `entwicklung/ap21-basis` `a80ed60`) – ersetzt durch `f13-weltbaum-n5/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-16: `f10-zentrale/` (Build `73f3e7e584`, F10, Quellstand `entwicklung/ap21-basis` `6324350`) – ersetzt durch `f13-weltbaum-n4/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-16: `f7-integriert/` (Build `1b741bddb6`, F7, Quellstand `entwicklung/ap21-basis` `c4eb8f5`) – ersetzt durch `f13-weltbaum/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-15: `f5-reserve-mooslichtung/` (Build `72da591e7f`, F5, Quellstand `entwicklung/ap21-basis` `c9d6f76`) – ersetzt durch `f10-zentrale/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-14: `f4-mooslichtung-f4-1/` (Build `6a63dcc408`, F4, Quellstand `entwicklung/ap21-basis` `ab38167`) – ersetzt durch `f7-abschluss-arenen/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-14: `f4-mooslichtung-fassung4/` (Build `746e06b769`, F4, Quellstand `entwicklung/ap21-basis` `e0a360e`) – ersetzt durch `f7-abschluss-arenen/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-13: `f4-mooslichtung-fassung3/` (Build `ae3d2c437c`, F4, Quellstand `test/f4-mooslichtung-fassung3` `20050ac`) – ersetzt durch `f5-reserve-mooslichtung/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-13: `f2a-praxistest/` (Build `3008083da9`, F2a, Quellstand `entwicklung/ap21-basis` `ae998db`) – ersetzt durch `f4-mooslichtung-f4-1/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-13: `f1-klang-stream/` (Build `7c6b29ed6c`, F1, Quellstand `entwicklung/ap21-basis` `0692d0d`) – ersetzt durch `f4-mooslichtung-fassung4/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-13: `f1-ohne-klang/` (Build `cefd9cb7b1`, F1, Quellstand `entwicklung/ap21-basis` `0692d0d`) – ersetzt durch `f4-mooslichtung-fassung4/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-12: `f1-klang-sample/` (Build `d30144ca6d`, F1, Quellstand `entwicklung/ap21-basis` `0692d0d`) – ersetzt durch `f2a-praxistest/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-11: `sternenguertel-ap25-sicherung/` (Build `06bbc91ba7`, AP25, Quellstand `prototyp/sternenorbit` `5746901`) – ersetzt durch `f1-ohne-klang/`, `f1-klang-sample/`, `f1-klang-stream/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-11: `sternenorbit-ap21/` (Build `691ee71e4b`, AP21, Quellstand `prototyp/sternenorbit` `4b84461`) – ersetzt durch `f1-ohne-klang/`, `f1-klang-sample/`, `f1-klang-stream/` (älteste ungeschützte Version).
- Automatisch archiviert am 2026-12-11 (im Archivzweig als `f1-geraetetest-41f67eee53/`): `f1-geraetetest/` (Build `41f67eee53`, F1, Quellstand `entwicklung/ap21-basis` `ffcf925`) – ersetzt durch `f1-ohne-klang/`, `f1-klang-sample/`, `f1-klang-stream/` (älter, gleiches Arbeitspaket).
- Archiviert am 2026-12-11: `f1-geraetetest/` mit Build `7b08ebb02e` (F1, Quellstand `entwicklung/ap21-basis` `b08ca40`) im Archivzweig als `f1-geraetetest-7b08ebb02e/` (Archiv-Commit `488816e`) – Inhalt ersetzt durch Build `41f67eee53` (Freigabe 11.12.2026 18:49).
- Archiviert am 2026-12-11: `f1-geraetetest/` mit Build `08a4f5923e` (F1, Quellstand `entwicklung/ap21-basis` `50915cf`) im Archivzweig als `f1-geraetetest-08a4f5923e/` (Archiv-Commit `117dc5a`) – Inhalt ersetzt durch Build `7b08ebb02e` (Freigabe 11.12.2026 17:10).
- Archiviert am 2026-12-11: `f1-geraetetest/` mit Build `919ac8cee4` (F1, Quellstand `entwicklung/ap21-basis` `f6bccea`) im Archivzweig als `f1-geraetetest-919ac8cee4/` (Archiv-Commit `14c1485`) – Inhalt ersetzt durch Build `08a4f5923e` (Freigabe 11.12.2026 14:20).
- Archiviert am 2026-12-11: `f1-geraetetest/` mit Build `2c84a1f069` (F1, Quellstand `entwicklung/ap21-basis` `a456b11`, Archiv-Commit `c0988e0`) – Inhalt des Ordners ersetzt durch Build `919ac8cee4` (Freigabe 11.12.2026 12:28).
- Automatisch archiviert am 2026-12-11: `f1-praxistest/` (Build `e9f1124e7f`, F1, Quellstand `entwicklung/ap21-basis` `97f0853`) – ersetzt durch `f1-geraetetest/` (älter, gleiches Arbeitspaket).
- Automatisch archiviert am 2026-12-09: `ausweichmodus-ap22-vergleichstest/` (Build `f959838ad3`, AP22, Quellstand `prototyp/ausweichmodus` `b117dfc`) – AP22 eingestellt (Entwicklungsabbruch und Archivierung, Auftrag 09.12.2026 18:30); Inhalt: Arena-Vergleichstest Weltbaum-Arena / echte Duellarenen über den Testschalter.
- Automatisch archiviert am 2026-12-09: `ausweichmodus-ap22-praxistest-2/` (Build `5fed7456df`, AP22, Quellstand `prototyp/ausweichmodus` `1b9b6a3`) – AP22 eingestellt (Entwicklungsabbruch und Archivierung, Auftrag 09.12.2026 18:30); Inhalt: iPhone-Praxistest 2 (Bewegungsgefühl wie im Kugelduell, physische Käfer).
- Automatisch archiviert am 2026-12-09: `ausweichmodus-ap22-praxistest/` (Build `c36832b3a6`, AP22, Quellstand `prototyp/ausweichmodus` `e95f605`) – ersetzt durch `ausweichmodus-ap22-vergleichstest/` (älter, gleiches Arbeitspaket); Inhalt: iPhone-Praxistest 1 auf der Weltbaum-Arena (Zwischenstand 3) mit Testschalter, Leistungsanzeige und Protokoll.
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

### Phase 2 – spielerische Grundlagen (02.01.2027)

Ordner `phase2/` (Build `c36969fcd7`, Branch `entwicklung/phase2-testversion` `98f2bf3f`): Stand von `entwicklung/phase2` mit Testinhalten aus Testzyklus 2 (nur hier). Nur Deutsch, eigene Spielstände.
Einstiege: https://eddyeasy88.github.io/mobmobbs-play/phase2/ , `?stand=insel`, `?stand=zyklus1`, `?stand=eigener` (Kopie).

### Leistungspaket auf Phase 1 (30.12.2026)

Ordner `phase1/` (Build `aadb65c699`, Branch `entwicklung/fahrten` `fea68a08`): neuer Hauptstand mit Nahansicht und Sparmaßnahmen, dazu auf Probe Trennebene an den Einrichtungen am Weltbaum.
Ersetzt am 01.01.2027 den Build `5b6114b5e6` (Quellstand `20066045`).
Einstiege: https://eddyeasy88.github.io/mobmobbs-play/phase1/ (neues Spiel), `?stand=eigener`, `?stand=alles`, Gerätetest `?praxistest=virell_fahrten&stand=alles`, selbst ansehen `?praxistest=virell_fahrten_ansehen&stand=alles`.
Ersetzt am 29.12.2026 den Build `477136cb76` (Quellstand `4d5bc6c2`): Klangspeicher in Safari wird freigegeben, Gerätetests nutzen einen Stand mit offenem Sternengürtel.

### Entwickler-Duellarena (27.12.2026)

Ordner `entwickler-duellarena/` (Build `e972db80c3`, Branch `entwicklung/entwickler-duellarena` `2d166739`): interne Testumgebung für 73 Duellfähigkeiten, nicht Teil des
Hauptspiels, speichert nichts. Sie lädt Engine und Schriften aus `erweiterungstest-ap14-k2/` und startet ohne diesen Ordner nicht. Unterlagen:
`design/entwickler_duellarena/` im Entwicklungs-Repository. Link: https://eddyeasy88.github.io/mobmobbs-play/entwickler-duellarena/

### Entwickler-Labyrinth – Fähigkeiten, Wirkungen und Wechselwirkungen (27.12.2026)

Ordner `entwickler-labyrinth-faehigkeiten/` (Build `fbb3545de8`, Branch `entwicklung/faehigkeiten-testversion` `70027a4b`): interne Testversion mit 67 neuen Räumen
und allen Räumen 01 bis 99, nicht Teil des Hauptspiels, speichert keinen Spielfortschritt. Beschreibung: `design/entwickler_labyrinth/faehigkeiten_baukasten.md` im
Entwicklungs-Repository. Link: https://eddyeasy88.github.io/mobmobbs-play/entwickler-labyrinth-faehigkeiten/

### Entwickler-Labyrinth, Stufe 5a (26.12.2026)

Ordner `entwickler-labyrinth/` (Build `3a4df02f20`, Branch `entwicklung/entwickler-labyrinth` `be1c6b34`): interne Testräume 01 bis 99 (acht Seiten) zum
Praxistest, nicht Teil des Hauptspiels, speichert keinen Spielfortschritt. Leitfaden: `design/entwickler_labyrinth/praxistest.md` im
Entwicklungs-Repository. Link: https://eddyeasy88.github.io/mobmobbs-play/entwickler-labyrinth/

### V1 Zyklus 1 – Hauptspielstand (24.12.2026)

Ordner `v1-zyklus1/` (Build `1467ada901`, Branch `entwicklung/ap21-basis` `0a74b464`): Hauptspielstand mit Baumhaus und
Ausweichmodus. Berichte: `design/zuhause_integrationsbericht.md`, `design/ausweichmodus_integration.md` im Entwicklungs-Repository.
Links: https://eddyeasy88.github.io/mobmobbs-play/v1-zyklus1/ und https://eddyeasy88.github.io/mobmobbs-play/v1-zyklus1/?stand=praxistest

### Aktueller Entwicklungsstand – F4.2 Abschließender iPhone-Praxistest der optimierten Mooslichtung (13.12.2026)

`f4-mooslichtung-f4-1/` (Build `6a63dcc408`, `entwicklung/ap21-basis` `ab38167`, Freigabe 13.12.2026 12:28): Mooslichtung im Stand F4.1 (Architekturkorrektur und datengetriebene Optimierung), sonst gleiche Testbedingungen wie `f4-mooslichtung-fassung4/`: Hauptspiel ohne Klang, jede Partie im Kugelduell in der Testarena (`M2_TESTINHALTE=1 M2_DUELL_ARENA=pruefarena_912`), reguläre Duellkamera, Steuerung, Kugelphysik, Kollision, Fähigkeiten, Gegner, Mobbmob-Kugeln. Eigener Testspielstand `user://mobbmobs2/f4_mooslichtung_f4_1.json` (Start aus `data/testdaten/f2a_praxistest_v4.json`). Einstellungen → Praxistest: „F4.2“ vorgewählt (Dauertest ≥ 30 min: F4-Schritte, Serie von 10 Duellen, Laststufen, 10 Wechsel Insel ↔ Duell, F4-Schritte am Ende); „F4“ wie bei Fassung 4 ebenfalls wählbar; „Selbst beurteilen“ (Mooslichtung, Mooslichtung – Dauertest). **Abgenommen am 13.12.2026, 13:32** und ins Hauptspiel übernommen (`referenz/mooslichtung-f4-1` `36b430a`); F4 abgeschlossen (13.12.2026 14:29), nicht mehr geschützt. Fassungen 3 und 4 sind seitdem nicht mehr geschützt (Quellstände in den Zweigen `referenz/mooslichtung-f4` und `test/f4-mooslichtung-fassung3`). Anleitung: `design/f4_2_mooslichtung_praxistest.md` im privaten Repository.
Link: https://eddyeasy88.github.io/mobmobbs-play/f4-mooslichtung-f4-1/

### F4 Zwischenprüfung der Mooslichtung (13.12.2026) – Referenzfassungen

`f4-mooslichtung-fassung4/` (Build `746e06b769`, `entwicklung/ap21-basis` `e0a360e`) und zum Vergleich `f4-mooslichtung-fassung3/` (Build `ae3d2c437c`, `test/f4-mooslichtung-fassung3` `20050ac` = 3. Fassung `bc43983` mit derselben Testausstattung). Freigabe der Bereitstellung 13.12.2026 06:36. Seit 13.12.2026 08:21 ist die 4. Fassung gestalterischer Referenzstand (Schutz „referenz“, keine technische Abnahme, keine reguläre Spielfassung); die 3. Fassung bleibt bis zur ausdrücklichen Entscheidung geschützt. Hauptspiel wie `f2a-praxistest/`, ohne Klang (`M2_KLANGWIEDERGABE=aus`); jede Partie im Kugelduell läuft in der Testarena (`M2_TESTINHALTE=1 M2_DUELL_ARENA=pruefarena_912`), sonst unverändert: Duellkamera, Steuerung, Kugelphysik, Kollision, Fähigkeiten, Gegner, Mobbmob-Kugeln. Eigene Testspielstände `user://mobbmobs2/f4_mooslichtung_fassung4.json` bzw. `…fassung3.json` (Start aus `data/testdaten/f2a_praxistest_v4.json`). Einstellungen → Praxistest: automatischer Lauf „F4“ (Partie, Zerfall dicht hintereinander, Zerfall mit gleichzeitig eingesetzten Fähigkeiten; Bildrate, Bildzeiten, Zeichenaufrufe, Dreiecke, Speicher, Laden) und „Selbst beurteilen“ (Abschnitt Mooslichtung). Anleitung: `design/f4_mooslichtung_testversion.md` im privaten Repository.
Links: https://eddyeasy88.github.io/mobmobbs-play/f4-mooslichtung-fassung4/ · https://eddyeasy88.github.io/mobmobbs-play/f4-mooslichtung-fassung3/

### F2a Praxistest (12.12.2026)

`f2a-praxistest/` (Build `3008083da9`, `entwicklung/ap21-basis` `ae998db`, Freigabe 12.12.2026 13:02): gemeinsamer iPhone-Praxistest der Gestaltungsschicht F2a.1–F2a.5, ohne Klang (`M2_KLANGWIEDERGABE=aus`, Entscheidung des Auftraggebers), eigener Testspielstand `user://mobbmobs2/f2a_praxistest.json` (Start aus `data/testdaten/f2a_praxistest_v4.json`). Einstellungen → Praxistest: automatischer Lauf „F2a“ (fortsetzbar, Abschnitte einzeln startbar, auch über `?praxistest=einzeln:<abschnitt>`) und „Selbst beurteilen“; ein Knopf teilt alle Ergebnisse dieser Version. Anleitung: `design/f2a_praxistest.md` im privaten Repository.
Link: https://eddyeasy88.github.io/mobmobbs-play/f2a-praxistest/

### F1 Absturzdiagnose Klang (11.12.2026) – zurückgestellt; `f1-ohne-klang/` und `f1-klang-stream/` ungeschützt (Entscheidung 12.12.2026 13:43): sie bleiben online, solange Platz ist, und werden bei Bedarf wie jede ungeschützte Version ins Archiv verschoben (wiederherstellbar)

Drei technisch gleiche Builds aus `entwicklung/ap21-basis` `0692d0d`; einziger Unterschied ist die Klangwiedergabe im Browser (Build-Schalter `M2_KLANGWIEDERGABE`): `f1-ohne-klang/` (Build `cefd9cb7b1`, Audiotreiber Dummy – keine Wiedergabe, kein Audio-Kontext, keine Klangpuffer, keine Worklets), `f1-klang-sample/` (Build `d30144ca6d`, Godot-Standard Sample) und `f1-klang-stream/` (Build `7c6b29ed6c`, Stream). Gleicher Spielstand und Praxistest wie `f1-geraetetest/` (Build `41f67eee53`, archiviert); Laufprotokolle der Vorversionen bleiben lesbar (gleicher Speicherort), jeder Lauf nennt den Build, jede Messzeile den Klangmodus. Erster Gerätetest nur ohne Klang. Bericht: `design/f1_fortsetzung_bericht.md` (Abschnitte 12–14).
Links: https://eddyeasy88.github.io/mobmobbs-play/f1-ohne-klang/ (`f1-klang-sample/` am 12.12.2026 archiviert, Auswahl des Auftraggebers) · https://eddyeasy88.github.io/mobmobbs-play/f1-klang-stream/

### Aktueller Entwicklungsstand – F1 Geräte-Praxistest nach vollständiger HUD-Umsetzung R10 (11.12.2026)

Ordner `f1-geraetetest/` (Build `41f67eee53`, Zweig `entwicklung/ap21-basis` `ffcf925`, HUD-Anzeigen vollständig nach
Regel R10 in Zeichenebenen, Optik unverändert bis auf 4 Bildpunkte am Lichtpunkt): Hauptspiel mit dem
automatischen Geräte-Praxistest im Einstellungsmenü (Abschnitt „Praxistest“, nur in dieser Testversion): Schnelltest,
vollständiger Test, nur Langzeit (mit „Hauptfeld lang“, 20 Minuten) und Einzelner Abschnitt (bis zum Teilschritt); Fortsetzen nach Absturz, Absturzschleifen
werden übersprungen (nicht vollständig geprüft); Puls- und Messpunkte mit WebGL-Zählern; Protokoll jederzeit, auch ohne
Spielstart über das Fehlerprotokoll („!“). Eigener Spielstand `user://mobbmobs2/f1_geraetetest.json` (Start aus
`data/testdaten/f1_praxistest_v4.json`); der Test selbst läuft auf einem isolierten Prüfspielstand. Laufprotokolle der
Vorversion bleiben lesbar und teilbar (gleicher Speicherort), werden aber nicht fortgesetzt. Vorversionen Build `2c84a1f069`,
`919ac8cee4`, `08a4f5923e` (vor der HUD-Korrektur) und `7b08ebb02e` (bisherige Korrektur) im Zweig `archiv`. Bericht:
`design/f1_fortsetzung_bericht.md` (Abschnitte 8–11) im privaten Repository.
Link: https://eddyeasy88.github.io/mobmobbs-play/f1-geraetetest/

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

(Seit 24.12.2026 im Archiv.) Ordner `sternenguertel-ap25/` (Build `60113b39d5`, Branch `prototyp/sternenorbit` `05d58f3`) – AP25 vorgezogen:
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
