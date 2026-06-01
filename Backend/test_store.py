from app.vectorstore.qdrant_store import (
    create_collection,
    store_chunk
)

create_collection()

store_chunk(
    "This is a transcript chunk from Video A",
    "A"
)