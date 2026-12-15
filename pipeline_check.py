from transformers import pipeline

clf = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

examples = [
    "baby heart beat fast n chest pain help",
    "Help! Chest hurts bad and my heart wont slow down 😥 Is this normal?",
    "My vision blur alot since yesterday and i see flashing lights is this bad"
]

for text in examples:
    result = clf(text, truncation=True)

    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f})")
    print(text[:80])
