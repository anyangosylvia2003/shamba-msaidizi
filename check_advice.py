from backend.app.advice import ADVICE

for diagnosis, texts in ADVICE.items():
    print(repr(diagnosis), "->", list(texts.keys()))
