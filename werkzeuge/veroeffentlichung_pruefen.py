#!/usr/bin/env python3
"""Veröffentlichung der Testversionen auf GitHub Pages: Prüfung und automatische Verwaltung.

Regeln (Obergrenzen seit 02.12.2026, automatische Verwaltung seit 09.12.2026, verbindlich):
  * höchstens 8 gleichzeitig veröffentlichte Testversionen (Ordner mit eigener index.html)
  * höchstens 500 MB veröffentlichter Seitenumfang
  * Neue Testversionen ersetzen bevorzugt ältere Testversionen desselben Arbeitspakets (älteste zuerst).
  * Gibt es keine ersetzbare Version desselben Arbeitspakets, wird die älteste ungeschützte Testversion entfernt; bei Bedarf
    weitere, bis beide Obergrenzen eingehalten sind.
  * Verbindliche Referenzversionen (schutz „referenz“) und ausdrücklich geschützte Versionen (schutz „geschuetzt“) werden
    nie automatisch entfernt.
  * Entfernt wird nur, wenn der Quellstand der Version im privaten Entwicklungs-Repository gesichert ist (Commit in seinem
    Zweig, geprüft über die GitHub-Schnittstelle mit `gh`).
  * Entfernen = in den Zweig `archiv` verschieben und aus `main` nehmen. Es betrifft nur veröffentlichte Builds, nie den
    Quellcode oder dessen Versionsgeschichte.
  * Die neue Version muss vollständig gebaut und geprüft sein (Eintrag mit „pruefung“, version.json passt zum Build),
    bevor etwas ersetzt wird.
  * Jede Testversion enthält ui_rueckfall.pck, sonst startet sie nicht auf dem iPhone (seit 27.12.2026 geprüft).
  * Rückfrage beim Auftraggeber nur, wenn die Obergrenzen ohne Entfernen geschützter Versionen nicht einzuhalten sind
    (Rückgabe 2).

Verzeichnis der Versionen: werkzeuge/versionen.json (je veröffentlichtem Ordner: ap, datum, build, quelle {repo, zweig,
commit}, schutz, pruefung, titel; dazu die Liste der automatisch archivierten Versionen).

Aufrufe:
  python3 werkzeuge/veroeffentlichung_pruefen.py [commit]
      Prüfung genau des Stands, der veröffentlicht würde (Standard HEAD): Obergrenzen und Verzeichnis. 0 = zulässig, 1 = nicht.
      Als Git-Hook: werkzeuge/pre-push (prüft jeden Push nach main automatisch).
  python3 werkzeuge/veroeffentlichung_pruefen.py verwalten <neuer-ordner> [--anwenden]
      Neue Version (bereits in HEAD eingecheckt, Eintrag im Verzeichnis) einordnen: Plan der Entfernungen ausgeben; mit
      --anwenden ausführen (Archiv-Commit und Push in `archiv`, Commit in main ohne die entfernten Ordner, Startseite und
      Verzeichnis nachgeführt). Danach normal nach main pushen (der Hook prüft). 0 = erledigt/zulässig, 2 = Rückfrage nötig.
  python3 werkzeuge/veroeffentlichung_pruefen.py einstellen <arbeitspaket> --grund "<text>" [--anwenden]
      Eingestelltes Arbeitspaket (Auftrag des Auftraggebers, seit 09.12.2026): alle ungeschützten Versionen dieses
      Arbeitspakets auf dieselbe Weise archivieren (Quellstand muss gesichert sein; geschützte Versionen bleiben und werden
      nur gemeldet). Ohne --anwenden nur der Plan. Danach normal nach main pushen.
Der Zweig `archiv` wird ohne Dateiinhalte geladen (`git fetch --filter=blob:none`), das Repository muss dafür nicht
vollständig vorliegen.
"""
import datetime
import json
import os
import re
import subprocess
import sys

MAX_VERSIONEN = 8
MAX_BYTES = 500 * 1000 * 1000
VERZEICHNIS = "werkzeuge/versionen.json"
SCHUTZ = ("referenz", "geschuetzt")
PFLICHT = ("ap", "datum", "build", "quelle", "schutz", "titel")


def git(*args, env=None, eingabe=None) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True, env=env, input=eingabe).stdout


def stand(commit: str) -> tuple[int, dict, set]:
    aus = git("ls-tree", "-r", "-l", commit)
    gesamt = 0
    je_ordner: dict[str, int] = {}
    versionen = set()
    for zeile in aus.splitlines():
        kopf, pfad = zeile.split("\t", 1)
        teile = kopf.split()
        groesse = int(teile[3]) if teile[3] != "-" else 0
        gesamt += groesse
        if "/" in pfad:
            ordner = pfad.split("/", 1)[0]
            je_ordner[ordner] = je_ordner.get(ordner, 0) + groesse
            if pfad == ordner + "/index.html":
                versionen.add(ordner)
    return gesamt, je_ordner, versionen


def verzeichnis_lesen(commit: str) -> dict:
    try:
        return json.loads(git("show", f"{commit}:{VERZEICHNIS}"))
    except subprocess.CalledProcessError:
        return {}


def verzeichnis_fehler(verz: dict, versionen: set) -> list:
    fehler = []
    eintraege = verz.get("versionen", {})
    for o in sorted(versionen):
        e = eintraege.get(o)
        if e is None:
            fehler.append(f"{o}: kein Eintrag in {VERZEICHNIS}")
            continue
        for k in PFLICHT:
            if k not in e:
                fehler.append(f"{o}: Feld „{k}“ fehlt im Verzeichnis")
        if e.get("schutz", "") not in ("",) + SCHUTZ:
            fehler.append(f"{o}: schutz muss leer, „referenz“ oder „geschuetzt“ sein")
    for o in sorted(eintraege):
        if o not in versionen:
            fehler.append(f"{o}: im Verzeichnis, aber nicht veröffentlicht")
    return fehler


def pruefen(commit: str = "HEAD") -> int:
    gesamt, je_ordner, versionen = stand(commit)
    print(f"Veröffentlichungsprüfung für {commit}:")
    verz = verzeichnis_lesen(commit).get("versionen", {})
    for o in sorted(versionen):
        e = verz.get(o, {})
        print(f"  {o:40s} {je_ordner[o] / 1e6:7.1f} MB  {e.get('ap', '?'):6s} {e.get('datum', '?')}  {e.get('schutz', '') or 'ungeschützt'}")
    print(f"  Testversionen: {len(versionen)} (höchstens {MAX_VERSIONEN})")
    print(f"  Seitenumfang:  {gesamt / 1e6:.1f} MB (höchstens {MAX_BYTES / 1e6:.0f} MB)")
    fehler = []
    if len(versionen) > MAX_VERSIONEN:
        fehler.append(f"zu viele Testversionen ({len(versionen)} > {MAX_VERSIONEN})")
    if gesamt > MAX_BYTES:
        fehler.append(f"Seite zu groß ({gesamt / 1e6:.1f} MB > {MAX_BYTES / 1e6:.0f} MB)")
    fehler += verzeichnis_fehler(verzeichnis_lesen(commit), versionen)
    dateien = set(git("ls-tree", "-r", "--name-only", commit).splitlines())
    for o in sorted(versionen):                      # iPhone meldet im Browser kein ASTC: ohne das Paket startet dort nichts
        if f"{o}/ui_rueckfall.pck" not in dateien:
            fehler.append(f"{o}: ui_rueckfall.pck fehlt – startet nicht auf dem iPhone")
    if fehler:
        print("NICHT ZULÄSSIG: " + "; ".join(fehler) + " – ältere Versionen mit „verwalten“ in den Zweig archiv verschieben.")
        return 1
    print("ZULÄSSIG")
    return 0


def quelle_gesichert(e: dict) -> tuple[bool, str]:
    q = e.get("quelle", {})
    repo, zweig, commit = q.get("repo", ""), q.get("zweig", ""), q.get("commit", "")
    if not (repo and zweig and commit):
        return False, "Quellstand nicht angegeben"
    r = subprocess.run(["gh", "api", f"repos/{repo}/compare/{zweig}...{commit}", "--jq", ".status"],
                       capture_output=True, text=True)
    status = r.stdout.strip()
    if r.returncode == 0 and status in ("identical", "behind"):
        return True, f"{commit} in {repo}:{zweig}"
    return False, f"{commit} nicht in {repo}:{zweig} gefunden ({status or r.stderr.strip()[:80]})"


def plan(neu: str, verz: dict, je_ordner: dict, versionen: set, gesamt: int) -> tuple[list, list, bool]:
    eintraege = verz["versionen"]
    ap = eintraege[neu]["ap"]
    kandidaten = [o for o in versionen if o != neu and eintraege[o].get("schutz", "") not in SCHUTZ]
    gleich = sorted([o for o in kandidaten if eintraege[o]["ap"] == ap], key=lambda o: (eintraege[o]["datum"], o))
    andere = sorted([o for o in kandidaten if eintraege[o]["ap"] != ap], key=lambda o: (eintraege[o]["datum"], o))
    weg, uebersprungen = [], []
    anzahl, groesse = len(versionen), gesamt
    for o in gleich + andere:
        if anzahl <= MAX_VERSIONEN and groesse <= MAX_BYTES:
            break
        ok, grund = quelle_gesichert(eintraege[o])
        if not ok:
            uebersprungen.append((o, grund))
            continue
        weg.append((o, "älter, gleiches Arbeitspaket" if o in gleich else "älteste ungeschützte Version", grund))
        anzahl -= 1
        groesse -= je_ordner[o]
    return weg, uebersprungen, anzahl <= MAX_VERSIONEN and groesse <= MAX_BYTES


def archivieren(ordner: str, grund: str) -> str:
    """Ordner aus HEAD als neuen Commit auf den Zweig archiv legen (ohne Dateiinhalte des Archivs zu laden) und pushen."""
    git("fetch", "--depth=1", "--filter=blob:none", "origin", "archiv:refs/remotes/origin/archiv")
    alt = git("rev-parse", "refs/remotes/origin/archiv").strip()
    index = os.path.join(git("rev-parse", "--git-dir").strip(), "index.archiv")
    env = dict(os.environ, GIT_INDEX_FILE=index)
    git("read-tree", alt, env=env)
    if git("ls-files", "--", f"{ordner}/", env=env).strip():
        git("rm", "--cached", "-r", "-q", "--", ordner, env=env)
    git("read-tree", f"--prefix={ordner}/", f"HEAD:{ordner}", env=env)
    baum = git("write-tree", "--missing-ok", env=env).strip()
    neu = git("commit-tree", baum, "-p", alt, "-m", f"{ordner} ins Archiv verschoben ({grund})", env=env).strip()
    os.remove(index)
    git("-c", "push.negotiate=true", "push", "origin", f"{neu}:refs/heads/archiv")
    git("update-ref", "refs/remotes/origin/archiv", neu)
    return neu


def verwalten(neu: str, anwenden: bool) -> int:
    gesamt, je_ordner, versionen = stand("HEAD")
    verz = verzeichnis_lesen("HEAD")
    if neu not in versionen:
        print(f"ABBRUCH: {neu} ist nicht in HEAD eingecheckt (index.html fehlt).")
        return 1
    fehler = verzeichnis_fehler(verz, versionen)
    if fehler:
        print("ABBRUCH: Verzeichnis unvollständig: " + "; ".join(fehler))
        return 1
    e = verz["versionen"][neu]
    if not str(e.get("pruefung", "")).strip():
        print(f"ABBRUCH: {neu} hat keinen Prüfnachweis (Feld „pruefung“) – erst vollständig bauen und prüfen.")
        return 1
    try:
        vj = json.loads(git("show", f"HEAD:{neu}/version.json"))
    except subprocess.CalledProcessError:
        vj = {}
    if str(vj.get("build", "")) != str(e["build"]):
        print(f"ABBRUCH: {neu}/version.json ({vj.get('build')}) passt nicht zum Build im Verzeichnis ({e['build']}).")
        return 1
    weg, uebersprungen, reicht = plan(neu, verz, je_ordner, versionen, gesamt)
    print(f"Neue Version {neu} ({e['ap']}, Build {e['build']}): {len(versionen)} Versionen, {gesamt / 1e6:.1f} MB")
    for o, grund in uebersprungen:
        print(f"  nicht entfernbar: {o} – {grund}")
    for o, art, grund in weg:
        print(f"  entfernen: {o} ({je_ordner[o] / 1e6:.1f} MB, {art}; Quellstand gesichert: {grund})")
    if not reicht:
        print("RÜCKFRAGE: Die Obergrenzen sind ohne Entfernen geschützter Versionen nicht einzuhalten.")
        return 2
    if not weg:
        print("Keine Entfernung nötig – Obergrenzen eingehalten.")
        return 0
    if not anwenden:
        print("Plan (nichts geändert). Mit --anwenden ausführen.")
        return 0
    for o, art, grund in weg:
        a = aus_main_archivieren(verz, o, f"ersetzt durch {neu}, {art}", {"ersetzt_durch": neu, "grund": art},
                                 f"ersetzt durch `{neu}/` ({art})")
        print(f"  archiviert: {o} → archiv {a[:7]}")
    open(VERZEICHNIS, "w", encoding="utf-8").write(json.dumps(verz, ensure_ascii=False, indent=1) + "\n")
    git("add", VERZEICHNIS)
    git("commit", "-q", "-m", f"Veröffentlichung verwalten: {neu} – archiviert: {', '.join(o for o, _, _ in weg)}")
    return pruefen("HEAD")


def aus_main_archivieren(verz: dict, o: str, archivgrund: str, felder: dict, readme_text: str) -> str:
    """Version o archivieren, aus main nehmen, Verzeichnis (archiviert), Startseite und README nachführen."""
    heute = datetime.date.today().isoformat()
    a = archivieren(o, archivgrund)
    git("rm", "-r", "-q", "--", o)
    alt = verz["versionen"].pop(o)
    alt.update({"ordner": o, "archiviert": heute, "archiv_commit": a})
    alt.update(felder)
    verz.setdefault("archiviert", []).append(alt)
    if os.path.exists("index.html"):
        s = open("index.html", encoding="utf-8").read()
        s = re.sub(r'<a class="v" href="%s/">.*?</a>\n' % re.escape(o), "", s)
        open("index.html", "w", encoding="utf-8").write(s)
        git("add", "index.html")
    if os.path.exists("README.md"):
        r = open("README.md", encoding="utf-8").read()
        zeile = (f"- Automatisch archiviert am {heute}: `{o}/` (Build `{alt['build']}`, {alt['ap']}, Quellstand "
                 f"`{alt['quelle']['zweig']}` `{alt['quelle']['commit']}`) – {readme_text}.\n")
        if "## Archiv\n\n" in r:
            r = r.replace("## Archiv\n\n", "## Archiv\n\n" + zeile, 1)
            open("README.md", "w", encoding="utf-8").write(r)
            git("add", "README.md")
    return a


def einstellen(ap: str, grund: str, anwenden: bool) -> int:
    _, je_ordner, versionen = stand("HEAD")
    verz = verzeichnis_lesen("HEAD")
    eintraege = verz["versionen"]
    betroffen = sorted([o for o in versionen if eintraege.get(o, {}).get("ap") == ap], key=lambda o: (eintraege[o]["datum"], o))
    if not betroffen:
        print(f"Keine veröffentlichte Version von {ap}.")
        return 0
    weg, fehler = [], []
    for o in betroffen:
        if eintraege[o].get("schutz", "") in SCHUTZ:
            print(f"  bleibt (geschützt: {eintraege[o]['schutz']}): {o}")
            continue
        ok, q = quelle_gesichert(eintraege[o])
        if not ok:
            fehler.append(f"{o}: {q}")
            continue
        weg.append(o)
        print(f"  archivieren: {o} ({je_ordner[o] / 1e6:.1f} MB, Build {eintraege[o]['build']}; Quellstand gesichert: {q})")
    if fehler:
        print("ABBRUCH: Quellstand nicht gesichert – " + "; ".join(fehler))
        return 1
    if not anwenden:
        print("Plan (nichts geändert). Mit --anwenden ausführen.")
        return 0
    for o in weg:
        a = aus_main_archivieren(verz, o, f"{ap} eingestellt: {grund}", {"eingestellt": grund, "grund": "Arbeitspaket eingestellt"},
                                 f"{ap} eingestellt ({grund})")
        print(f"  archiviert: {o} → archiv {a[:7]}")
    open(VERZEICHNIS, "w", encoding="utf-8").write(json.dumps(verz, ensure_ascii=False, indent=1) + "\n")
    git("add", VERZEICHNIS)
    git("commit", "-q", "-m", f"{ap} eingestellt: {', '.join(weg)} archiviert ({grund})")
    return pruefen("HEAD")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "verwalten":
        if len(a) < 2:
            print(__doc__)
            sys.exit(1)
        sys.exit(verwalten(a[1], "--anwenden" in a))
    if a and a[0] == "einstellen":
        if len(a) < 2 or "--grund" not in a or a.index("--grund") + 1 >= len(a):
            print(__doc__)
            sys.exit(1)
        sys.exit(einstellen(a[1], a[a.index("--grund") + 1], "--anwenden" in a))
    sys.exit(pruefen(a[0] if a else "HEAD"))
