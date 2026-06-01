import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(context, question):
    prompt = f"""
You are ClipIntel, an AI assistant that compares two social media videos.

Use only the provided context.
If the context is enough, answer clearly and directly.
If the context is weak or incomplete, say so honestly.

Context:
{context}

Question:
{question}

Rules:
- Compare Video A and Video B when relevant.
- Use transcript evidence when available.
- Use metadata like views, likes, comments, engagement rate when relevant.
- Be specific and helpful.
- If you mention a reason, explain why it matters.

Answer:
"""
    response = model.generate_content(prompt)
    return response.text