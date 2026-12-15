from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")

sentences = [
    "baby heart beat fast n chest pain help",
    "Help! Chest hurts bad and my heart wont slow down 😥 Is this normal?",
    "My vision blur alot since yesterday and i see flashing lights is this bad"
]

for sentence in sentences:

    tokens = tokenizer.tokenize(sentence)
    ids = tokenizer.encode(sentence)

    print(f"\n'{sentence}'")
    print(f"  {len(sentence.split())} words -> {len(tokens)} tokens: {tokens}")
    print(f"  ids: {ids}")

print(f"\nVocabulary size: {tokenizer.vocab_size}")
