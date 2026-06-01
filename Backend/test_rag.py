from app.vectorstore.qdrant_store import (
    create_collection,
    store_chunk,
    search_chunks
)

from app.llm.gemini_service import ask_gemini


create_collection()

store_chunk(
    "Video A teaches graph theory and discrete mathematics",
    "A"
)

store_chunk(
    "Video B teaches cooking recipes and desserts",
    "B"
)


results = search_chunks(
    "Which video teaches graph theory?"
)

context = ""

for item in results:

    context += (
        f"Video {item.payload['video_id']}:\n"
        f"{item.payload['text']}\n\n"
    )


answer = ask_gemini(
    context,
    "Which video teaches graph theory?"
)

print("\nANSWER:\n")

print(answer)