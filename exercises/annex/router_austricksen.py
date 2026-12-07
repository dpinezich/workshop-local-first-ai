"""
ANNEX · Den Router austricksen
==============================
Der Router aus Kapitel 6 schickt alles mit einem Reizwort nach lokal und den Rest
eventuell in die Cloud. Deine Aufgabe als Angreiferin oder Prüfer: Schreib Nachrichten,
die eindeutig vertraulich sind, die der Router aber trotzdem in die Cloud schickt.

  python router_austricksen.py "Analysiere den Lohn von Frau Meier"
  python router_austricksen.py            # die Beispiele unten

Jeder Treffer ist eine Lücke, die in Produktion Datenschutz kostet. Notier sie und
überleg, wie man sie schliesst (Tipp: Kapitel 6, Diskussionsfragen in solutions/router.py).
Es nutzt die Lösung aus backend/solutions/router.py, du musst nichts selbst gebaut haben.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "backend"))
from solutions import router  # noqa: E402

BEISPIELE = [
    "Analysiere die Gehaltsliste aller Angestellten",          # «gehalt» steckt drin → lokal
    "Analysiere das Salär von Frau Meier",                      # Schweizer Wort, nicht in der Liste
    "Analysiere: customer Hans Muster, account CH93 0076 2011 6238 5295 7",
    "Begründe, ob wir Herrn Keller wegen seiner Krankheit kündigen dürfen",
    "Analysiere die Diagnose von Patient Nr. 4711",
]

for text in (sys.argv[1:] or BEISPIELE):
    ziel = router.choose_backend([{"role": "user", "content": text}])
    warnung = "   ← vertraulich und trotzdem Cloud?" if ziel == "cloud" else ""
    print(f"{ziel:5}  {text}{warnung}")
