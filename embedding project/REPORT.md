# Embedding Project Report
# 📘 Text Embedding System for Semantic Search

## 1. Overview
This project builds a semantic search foundation by converting documents into embeddings and retrieving similar documents using cosine similarity.

---

## 2. Dataset
- 20 simulated business documents
- Stored in `data/documents.csv`
- Includes FAQs, reports, policies, etc.

---

## 3. Preprocessing Steps
- Lowercasing text
- Removing special characters
- Removing extra spaces
- No stemming/lemmatization (handled implicitly by transformer model)

---

## 4. Model Selection

### Model Used:
`all-MiniLM-L6-v2` from SentenceTransformers

### Justification:
- Lightweight and fast
- High performance for semantic similarity tasks
- Easy integration
- Produces 384-dimensional embeddings
- Widely used in production systems

---

## 5. Embedding Generation
- Each document is converted into a vector using the model
- Batch encoding used for efficiency
- Stored as NumPy arrays

---

## 6. Storage Method
- Embeddings stored in a Pandas DataFrame
- Saved as `embeddings.pkl`
- Each embedding linked with document ID

---

## 7. Semantic Similarity

### Method:
Cosine Similarity

### Formula:
cosine_similarity(A, B) = (A · B) / (||A|| ||B||)

### Process:
1. Convert query into embedding
2. Compute similarity with all document embeddings
3. Return top K results

---

## 8. Example Query

**Query:** "how to reset password"

**Result:**
- Returns FAQ-related documents
- Shows semantic understanding beyond keyword matching

---

## 9. Conclusion
This system demonstrates how embeddings enable:
- Meaning-based search
- Improved document retrieval
- Foundation for scalable vector search systems

---

## 10. Future Improvements
- Use vector databases (FAISS, Pinecone)
- Add chunking for large documents
- Deploy as API
- Add UI for search