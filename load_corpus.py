from datasets import load_dataset
from transformers import AutoTokenizer

dataset = load_dataset("IDinsight/urgency_detection_maternal_health_synthetic")

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

documents = []

for split in dataset:
    for example in dataset[split]:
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

print("\nFirst 3 messages:")
for document in documents[:3]:
    print("-", document)
