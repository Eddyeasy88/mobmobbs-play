#!/usr/bin/env python3
"""Größenprüfung vor jeder Veröffentlichung auf GitHub Pages (Regel vom 02.12.2026, verbindlich).

Obergrenzen (keine Zielwerte):
  * höchstens 8 gleichzeitig veröffentlichte Testversionen (Ordner mit eigener index.html)
  * höchstens 500 MB veröffentlichter Seitenumfang

Geprüft wird genau der Stand, der veröffentlicht würde (ein Commit, Standard HEAD), nicht der Arbeitsordner.
Aufruf:  python3 werkzeuge/veroeffentlichung_pruefen.py [commit]
Rückgabe 0 = zulässig, 1 = Obergrenze überschritten (dann nicht nach main pushen).
Als Git-Hook: werkzeuge/pre-push (prüft jeden Push nach main automatisch).
"""
import subprocess
import sys

MAX_VERSIONEN = 8
MAX_BYTES = 500 * 1000 * 1000


def pruefen(commit: str = "HEAD") -> int:
    aus = subprocess.run(["git", "ls-tree", "-r", "-l", commit], capture_output=True, text=True, check=True).stdout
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
    print(f"Veröffentlichungsprüfung für {commit}:")
    for o in sorted(versionen):
        print(f"  {o:40s} {je_ordner[o] / 1e6:7.1f} MB")
    print(f"  Testversionen: {len(versionen)} (höchstens {MAX_VERSIONEN})")
    print(f"  Seitenumfang:  {gesamt / 1e6:.1f} MB (höchstens {MAX_BYTES / 1e6:.0f} MB)")
    fehler = []
    if len(versionen) > MAX_VERSIONEN:
        fehler.append(f"zu viele Testversionen ({len(versionen)} > {MAX_VERSIONEN})")
    if gesamt > MAX_BYTES:
        fehler.append(f"Seite zu groß ({gesamt / 1e6:.1f} MB > {MAX_BYTES / 1e6:.0f} MB)")
    if fehler:
        print("NICHT ZULÄSSIG: " + "; ".join(fehler) + " – ältere Versionen erst in den Zweig archiv verschieben.")
        return 1
    print("ZULÄSSIG")
    return 0


if __name__ == "__main__":
    sys.exit(pruefen(sys.argv[1] if len(sys.argv) > 1 else "HEAD"))
