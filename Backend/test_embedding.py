from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

text = """
This is a test transcript
for embedding generation.
"""

embedding = model.encode(text)

print("Embedding Length:", len(embedding))