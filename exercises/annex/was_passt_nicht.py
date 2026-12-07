"""
ANNEX · Was passt nicht? Ein Ratespiel mit Embeddings
=====================================================
Vier Wörter, eines passt nicht. Das Embedding-Modell rechnet für jedes Wort aus,
wie ähnlich es den anderen drei ist (Kosinus, wie in Kapitel 5). Das unähnlichste
ist sein Tipp. Rate zuerst selbst, dann lass das Modell raten.

  python was_passt_nicht.py                      # die Runden unten
  python was_passt_nicht.py Bern Zürich Basel Wien   # eigene Runde

Spannend sind die Runden, in denen das Modell danebenliegt: Es kennt Bedeutung
nur aus Statistik, nicht aus Wissen.
"""
import sys
import numpy as np
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODELL = "embeddinggemma"
# Für Wort-gegen-Wort nimmt embeddinggemma ein anderes Task-Präfix als für die Suche
PRAEFIX = "task: sentence similarity | query: "

RUNDEN = [
    ["Ferien", "Urlaub", "Vacances", "Kündigung"],
    ["Drucker", "Monitor", "Tastatur", "Spesen"],
    ["Bern", "Zürich", "Basel", "Paris"],
    ["Rösti", "Fondue", "Raclette", "Sushi"],
    ["Firewall", "VPN", "Passwort", "Kaffeemaschine"],
    ["Lea", "Reto", "Sara", "Montag"],
    ["Chuchichäschtli", "Küchenschrank", "Kühlschrank", "Fahrrad"],
    ["Bank", "Fluss", "Ufer", "Konto"],          # Fangfrage: «Bank» hat zwei Bedeutungen
]


def vektoren(woerter):
    r = client.embeddings.create(model=MODELL, input=[PRAEFIX + w for w in woerter])
    v = np.array([d.embedding for d in r.data])
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def runde(woerter):
    v = vektoren(woerter)
    sim = v @ v.T                                   # alle Kosinus-Werte auf einmal
    schnitt = (sim.sum(axis=1) - 1) / (len(woerter) - 1)   # Ähnlichkeit zu den anderen
    tipp = int(np.argmin(schnitt))
    print("  " + "  ".join(f"{w} {s:.2f}" for w, s in zip(woerter, schnitt)))
    print(f"  → passt nicht: {woerter[tipp]}\n")


if __name__ == "__main__":
    for r in ([sys.argv[1:]] if len(sys.argv) > 2 else RUNDEN):
        print(" · ".join(r))
        runde(r)
