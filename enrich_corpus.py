from transformers import pipeline
from load_corpus import documents
import pandas as pd
import os

classifier = pipeline(
    "zero-shot-classification",
    model="valhalla/distilbart-mnli-12-1"
)

candidate_labels = [
    "description of symptoms",
    "asking whether a medical symptom is normal",
    "request for help or advice"
]

def classify_message(text):
    result = classifier(
        text,
        candidate_labels,
        multi_label=True
    )

    return result

sample = documents[:10]

results = []

for message in sample:
    prediction = classify_message(message)

    results.append({
        "message": message,
        "labels": prediction["labels"],
        "scores": prediction["scores"]
    })

    print("\nMessage :", message)
    print("Catégories :", prediction["labels"])
    print("Scores :", prediction["scores"])

os.makedirs("results", exist_ok=True)

df = pd.DataFrame(results)

df.to_csv("results/enriched_corpus.csv", index=False)

print("\nResults saved successfully!")
