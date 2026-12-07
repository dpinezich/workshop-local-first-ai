"""
ANNEX · Lea gegen Reto: zwei Modelle im Streitgespräch
======================================================
Zwei lokale Modelle bekommen je eine Rolle und antworten abwechselnd auf das
letzte Argument der Gegenseite. Lea (qwen3.5:9b) will lokal, Reto (qwen3.5:4b)
will Cloud. Wer gewinnt? Und merkst du, welches das kleinere Modell ist?

  python streitgespraech.py
  python streitgespraech.py "Sollen wir unsere Sitzungen von einer KI protokollieren lassen?"

Ändern lohnt sich: andere Rollen, mehr Runden, beide Seiten mit demselben Modell,
oder eine dritte Figur (Sara vom Kantonsspital-Projekt) als Schiedsrichterin.
Nur 8 GB RAM? Beide Rollen auf qwen3.5:4b setzen.
"""
import sys
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
RUNDEN = 3
THEMA = sys.argv[1] if len(sys.argv) > 1 else \
    "Sollen wir den Support-Chat der Muster Solutions AG lokal oder in der Cloud betreiben?"

FIGUREN = [
    ("Lea", "qwen3.5:9b",
     "Du bist Lea Brunner, IT-Leiterin der Muster Solutions AG in Muri AG. Du willst KI lokal "
     "betreiben: Datenschutz, Kosten, Unabhängigkeit. Du bist freundlich, aber hartnäckig."),
    ("Reto", "qwen3.5:4b",
     "Du bist Reto Hess, CFO der Muster Solutions AG. Du findest die Cloud einfacher und günstiger "
     "und misstraust Bastellösungen. Du bist trocken und rechnest gern vor."),
]
REGEL = " Antworte auf Deutsch in höchstens zwei Sätzen und geh direkt auf das letzte Argument ein."

verlauf = []
print(f"Thema: {THEMA}\n")
for _ in range(RUNDEN):
    for name, modell, rolle in FIGUREN:
        msgs = [{"role": "system", "content": rolle + REGEL},
                {"role": "user", "content": f"Thema: {THEMA}\n\nBisher:\n" + "\n".join(verlauf)
                 + f"\n\nWas sagst du jetzt, {name}?"}]
        r = client.chat.completions.create(model=modell, messages=msgs, max_tokens=200,
                                           extra_body={"reasoning_effort": "none"})
        satz = r.choices[0].message.content.strip()
        verlauf.append(f"{name}: {satz}")
        print(f"{name} ({modell}): {satz}\n")
