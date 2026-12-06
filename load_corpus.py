from datasets import load_dataset
from transformers import AutoTokenizer

ds = load_dataset("IDinsight/urgency_detection_maternal_health_synthetic")

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

documents = []

for split in ds:
    for example in ds[split]:
        documents.append(example["generated_user_message"])

token_counts = [
    len(tokenizer.encode(doc, add_special_tokens=False))
    for doc in documents
]

total_documents = len(documents)
total_tokens = sum(token_counts)
average_length = total_tokens / total_documents if total_documents else 0

print("Corpus loaded successfully!")
print("Number of documents:", total_documents)
print("Total number of tokens:", total_tokens)
print("Average tokens per message:", round(average_length, 2))
