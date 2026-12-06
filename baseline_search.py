import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds

if len(sys.argv) < 2:
    print('Usage: python3 baseline_search.py "your query"')
    sys.exit(1)

query = " ".join(sys.argv[1:])

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

similarities = cosine_similarity(query_vector, tfidf_matrix).flatten()

top_indices = similarities.argsort()[::-1][:5]

print("\nSearch query:", query)
print("\nTop 5 results:\n")

train_size = len(ds["train"])

for rank, index in enumerate(top_indices, start=1):

    if index < train_size:
        example = ds["train"][int(index)]
    else:
        example = ds["validation"][int(index) - train_size]

    print(f"Result {rank}")
    print("Message:", documents[index])
    print("Similarity score:", round(similarities[index], 3))
    print("Matching rule:", example["matching_rule"])
    print("\n")
