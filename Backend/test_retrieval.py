from app.vectorstore.qdrant_store import (
    create_collection,
    store_chunk,
    search_chunks
)

create_collection()

store_chunk(
    "This video teaches discrete mathematics and graph theory",
    "A"
)

store_chunk(
    "This video explains cooking recipes and desserts",
    "B"
)

results = search_chunks(
    "graph theory"
)

for item in results:
    print(item.payload)