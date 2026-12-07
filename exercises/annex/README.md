# Annex · Für danach: zwölf Dinge zum Ausprobieren

Der Stack läuft auf deinem Laptop und bleibt da. Hier ist Futter für die nächsten Wochen:
kurze Experimente, ein paar Spiele, nichts davon braucht Internet oder einen API-Key.
Jedes dauert 5 bis 20 Minuten. Reihenfolge egal.

Voraussetzung ist nur, dass Ollama läuft und `qwen3.5:9b` und `embeddinggemma` da sind
(`ollama list`). Die Python-Skripte brauchen die `.venv` aus dem Setup:
`source .venv/bin/activate` (Windows: `.venv\Scripts\activate`), dann `cd exercises/annex`.
Nur 8 GB RAM? Überall `qwen3.5:4b` statt `qwen3.5:9b`.

---

## Spielen

### 1 · Was passt nicht? · `was_passt_nicht.py` · 5 min

Vier Wörter, eines passt nicht. Rate zuerst selbst, dann rechnet das Embedding-Modell
aus Kapitel 5, welches Wort den anderen am wenigsten ähnlich ist.

```bash
python was_passt_nicht.py
python was_passt_nicht.py Matterhorn Eiger Jungfrau Rigi
```

**Schau auf die Fehlgriffe.** Bei «Chuchichäschtli · Küchenschrank · Kühlschrank · Fahrrad»
tippt das Modell auf das Chuchichäschtli, nicht auf das Fahrrad. Dialekt kennt es kaum,
das Wort sieht für es aus wie Rauschen. Und bei «Bank · Fluss · Ufer · Konto»: Welche Bank
hat es gemeint? Erfinde fünf eigene Runden, bei denen es danebenliegt. Was haben sie gemeinsam?

### 2 · Lea gegen Reto · `streitgespraech.py` · 5 min

Zwei lokale Modelle streiten sich: Lea (qwen3.5:9b) will lokal, Reto (qwen3.5:4b) will Cloud.

```bash
python streitgespraech.py
python streitgespraech.py "Sollen wir Sitzungen von einer KI protokollieren lassen?"
```

Achte auf drei Dinge: Wer erfindet Zahlen? In welcher Währung rechnet Reto, obwohl die
Firma in Muri AG sitzt? Und welche Wörter gibt es gar nicht? (Beim Testen sagte der 4B
«zwiebelnweit» und «Zettelkreide-Diktum».) Danach: Gib beiden dasselbe Modell und
vergleiche. Oder bau eine dritte Figur ein, die am Schluss entscheidet.

### 3 · Den Router austricksen · `router_austricksen.py` · 15 min

Der Router aus Kapitel 6 hält Vertrauliches lokal, solange ein Reizwort drinsteht.
Deine Rolle: Angreiferin. Schreib Nachrichten, die eindeutig vertraulich sind und trotzdem
in die Cloud gehen.

```bash
python router_austricksen.py
python router_austricksen.py "Analysiere das Salär von Frau Meier"
```

Drei der fünf Beispiele rutschen schon durch (Salär statt Lohn, Englisch, Krankheit statt
Diagnose). Sammle zehn weitere Lücken. Dann die eigentliche Frage: Wie schliesst man sie,
ohne dass am Ende alles lokal läuft? Tipp: Ein kleines lokales Modell als Türsteher, nicht
eine längere Liste.

### 4 · Dein eigenes Blind-Quiz · 15 min, zu zweit

Das Quiz vom Kurs, mit deinen Fragen. Eine Person stellt fünf Fragen je an
`qwen3.5:9b` und `qwen3.5:4b` (oder an ein Modell, das ihr zusätzlich gepullt habt),
kopiert die Antworten ohne Namen nebeneinander, die andere rät. Wie oft liegt ihr richtig?
Bei welcher Art Aufgabe ist es Zufall? (Kapitel 7: Erkennen, Umformen, Schlussfolgern.)

---

## Ausprobieren

### 5 · Persönlichkeit per System-Prompt · 10 min

In `exercises/kapitel3_api/03_system_prompt.py` den System-Prompt ändern. Versuche:

- Bergführer aus dem Wallis, der jede Antwort mit einer Wetterwarnung beendet
- Support auf Berndeutsch, dann auf Züritüütsch: Merkt man den Unterschied?
- Ein Assistent, der nur in Fragen antworten darf
- Leas Ticket-Klassifikator, aber er muss jedes Ticket als Haiku begründen

Wo bricht das Modell aus der Rolle aus? Meist nach drei, vier Nachrichten, oder wenn du
es direkt danach fragst.

### 6 · Halluzinations-Jagd · 10 min

Frag nach Dingen, die es nicht geben kann, und schau, wie überzeugt die Antwort klingt:

```bash
ollama run qwen3.5:9b --think=false "Wer war 1987 Gemeindepräsident von Muri AG?"
ollama run qwen3.5:9b --think=false "Fasse das Buch «Die Rösti-Verschwörung» von Lea Brunner zusammen."
```

Dann dieselbe Art Frage im UI unter «📚 Dokumente fragen» (Kapitel 5): «Wie heisst der CEO?»
Mit RAG sagt es «steht nicht in den Dokumenten». Was ist der Unterschied?

### 7 · Temperatur-Roulette · 5 min

In `03_system_prompt.py` dieselbe Bitte («Schreib einen Werbespruch für Muster Solutions»)
fünfmal mit `temperature=0`, dann fünfmal mit `1.0`, dann mit `1.8`. Ab wann wird es
kreativ, ab wann Unsinn? Für welche Aufgaben bei dir wäre 0 richtig?

### 8 · Kühlschrank, Whiteboard, Quittung · 10 min

Das Chat-Modell sieht. Ein Bild geht auch direkt im Terminal, einfach den Pfad in den Text:

```bash
ollama run qwen3.5:9b --think=false "Was kann ich mit diesem Inhalt heute Abend kochen? ./kuehlschrank.jpg"
ollama run qwen3.5:9b --think=false "Mach aus diesem Whiteboard ein Protokoll mit Pendenzen. ./whiteboard.jpg"
```

Fotos vom iPhone sind oft HEIC: vorher als JPEG exportieren. Was liest es zuverlässig,
wo rät es? (Handschrift, Preise auf Quittungen, Mengen im Kühlschrank.)

### 9 · Dem Modell beim Denken zuschauen · 5 min

Im Kurs war das Denken immer aus. Schalte es ein und stell eine Knobelaufgabe:

```bash
ollama run qwen3.5:9b --think=true --verbose \
  "Lea fährt um 8:12 in Muri ab, 21 Minuten bis Wohlen, 6 Minuten Umsteigen, dann 26 Minuten nach Zürich. Wann ist sie da?"
```

Lies die Gedanken mit. Wie viele Tokens denkt es, bevor die Antwort kommt? Lohnt sich das
für diese Frage? Und für «Klassifiziere: Mein Drucker druckt nicht»?

### 10 · Wie schnell ist dein Laptop wirklich? · 5 min

```bash
ollama run qwen3.5:9b --think=false --verbose "Erkläre in fünf Sätzen, was ein Router ist."
```

`eval rate` sind die Tokens pro Sekunde. Miss dreimal: am Strom, auf Akku, und während
nebenher ein Video läuft. Vergleiche mit `qwen3.5:4b`. Und mit `ollama ps`: Steht dort
«100% GPU»?

---

## Bauen

### 11 · Dein eigenes Wiki · 30 min

Challenge C3 in `exercises/challenges/README.md`, aber mit Texten, die dir gehören: Rezepte,
Notizen, die Hausordnung, die Spielregeln eures Lieblingsspiels. Stell Fragen, deren
Antwort du kennst. Wo findet es die richtige Stelle nicht?

### 12 · Ein Tag ohne Cloud-KI · ein Tag

Nimm dir einen Arbeitstag vor, an dem alles, was du sonst ChatGPT, Claude oder Copilot
fragst, an `qwen3.5:9b` geht. Notiere bei jeder Frage: gut genug oder nicht? Am Abend hast
du deine eigene Matrix aus Kapitel 7, mit deinen Aufgaben. Das ist mehr wert als jede
Rangliste.

---

Hängt etwas? `docs/cheatsheet.md` hat die Befehle, `docs/glossar.md` die Begriffe.
Was du wieder loswerden willst, steht in `docs/aufraeumen.md`.
