def compare_results(results):
    return [
        {
            "id":         i + 1,
            "prompt":     r["prompt"],
            "output":     r["output"],
            "word_count": len(r["output"].split()),
            "sentences":  r["output"].count('.') + r["output"].count('!') + r["output"].count('?'),
            "tone":       _detect_tone(r["output"]),
            "tokens":     r.get("tokens", 0),
            "time_sec":   r.get("time_sec", 0),
        }
        for i, r in enumerate(results)
    ]

def _detect_tone(text):
    t = text.lower()
    tones = {
        "Formal":      ["furthermore", "consequently", "thus", "hereby",
                        "it is", "one may", "refers to", "defined as",
                        "in accordance", "pertains to"],
        "Educational": ["imagine", "think of", "like a", "just like",
                        "for example", "let's say", "picture this",
                        "analogy", "similar to", "fun fact"],
        "Technical":   ["algorithm", "model", "parameter", "neural",
                        "function", "data", "training", "output",
                        "input", "classification"],
        "Casual":      ["basically", "pretty much", "kind of", "you know",
                        "stuff", "things", "honestly", "actually",
                        "so ", "well "],
    }
    scores = {tone: sum(1 for w in words if w in t)
              for tone, words in tones.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "Neutral"
