from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.services.youtube_service import get_transcript, get_video_metadata
from app.services.instagram_service import (
    get_instagram_metadata,
    download_instagram_video,
    transcribe_video
)

from app.rag.chunking import create_chunks
from app.vectorstore.qdrant_store import (
    create_collection,
    store_chunk,
    search_chunks
)

from app.llm.gemini_service import ask_gemini

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global memory
analysis_state = {}


class AnalyzeRequest(BaseModel):
    youtube_url: str
    instagram_url: str


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "ClipIntel Backend Running"}


@app.post("/analyze")
def analyze(data: AnalyzeRequest):
    try:
        print("\n========== ANALYZE START ==========")

        create_collection()

        # VIDEO A
        yt_transcript = get_transcript(data.youtube_url)
        yt_metadata = get_video_metadata(data.youtube_url)

        yt_chunks = create_chunks(yt_transcript)

        for chunk in yt_chunks:
            store_chunk(chunk, "A")

        print(f"YouTube chunks stored: {len(yt_chunks)}")

        # VIDEO B
        insta_metadata = get_instagram_metadata(data.instagram_url)

        video_file = download_instagram_video(
            data.instagram_url
        )

        insta_transcript = transcribe_video(video_file)

        insta_chunks = create_chunks(insta_transcript)

        for chunk in insta_chunks:
            store_chunk(chunk, "B")

        print(f"Instagram chunks stored: {len(insta_chunks)}")

        analysis_state["A"] = {
            "metadata": yt_metadata,
            "chunks": yt_chunks
        }

        analysis_state["B"] = {
            "metadata": insta_metadata,
            "chunks": insta_chunks
        }

        print("Analysis state saved")
        print("Keys:", analysis_state.keys())

        print("========== ANALYZE END ==========\n")

        return {
            "youtube": yt_metadata,
            "instagram": insta_metadata,
            "youtube_chunks": len(yt_chunks),
            "instagram_chunks": len(insta_chunks),
            "status": "processed"
        }

    except Exception as e:
        print("ANALYZE ERROR:", str(e))
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.post("/chat")
def chat(data: ChatRequest):

    try:
        print("\n========== CHAT START ==========")

        print("Current analysis state:")
        print(analysis_state.keys())

        if "A" not in analysis_state:
            raise HTTPException(
                status_code=400,
                detail="Video A not analyzed"
            )

        if "B" not in analysis_state:
            raise HTTPException(
                status_code=400,
                detail="Video B not analyzed"
            )

        video_a = analysis_state["A"]["metadata"]
        video_b = analysis_state["B"]["metadata"]

        results = search_chunks(data.question)

        print("Retrieved chunks:", len(results))

        context = f"""
Video A Metadata:
{video_a}

Video B Metadata:
{video_b}

Relevant Transcript Chunks:
"""

        sources = []

        for item in results:

            context += f"""
Video {item.payload['video_id']}:
{item.payload['text']}
"""

            sources.append({
                "video_id": item.payload["video_id"]
            })

        answer = ask_gemini(
            context,
            data.question
        )

        print("CHAT SUCCESS")
        print("========== CHAT END ==========\n")

        return {
            "answer": answer,
            "sources": sources
        }

    except Exception as e:

        print("CHAT ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )