# Main script for embedding project
import pandas as pd
import re
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# 1. Load Data
# -----------------------------
df = pd.read_csv("data/documents.csv")

# -----------------------------
# 2. Preprocessing Function
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df["cleaned"] = df["document_content"].apply(clean_text)

# -----------------------------
# 3. Load Model
# -----------------------------
model = SentenceTransformer('all-MiniLM-L6-v2')

# -----------------------------
# 4. Generate Embeddings
# -----------------------------
embeddings = model.encode(df["cleaned"].tolist(), show_progress_bar=True)

# Store embeddings
df["embedding"] = embeddings.tolist()

# Save embeddings
df.to_pickle("data/embeddings.pkl")

print("✅ Embeddings generated and stored.")

# -----------------------------
# 5. Semantic Search Function
# -----------------------------
def semantic_search(query, top_k=3):
    query_clean = clean_text(query)
    query_embedding = model.encode([query_clean])

    similarities = cosine_similarity(query_embedding, embeddings)[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    results = []
    for idx in top_indices:
        results.append({
            "document_id": df.iloc[idx]["document_id"],
            "content": df.iloc[idx]["document_content"],
            "score": similarities[idx]
        })

    return results

# -----------------------------
# 6. Demo
# -----------------------------
if __name__ == "__main__":
    query = "how to reset my password"
    results = semantic_search(query, top_k=3)

    print(f"\n🔍 Query: {query}\n")
    for r in results:
        print(f"ID: {r['document_id']}")
        print(f"Score: {r['score']:.4f}")
        print(f"Content: {r['content']}\n")