from app.llm.gemini_service import ask_gemini

context = """
Video A teaches graph theory and discrete mathematics.

Video B teaches cooking recipes.
"""

question = "Which video talks about graph theory?"

answer = ask_gemini(
    context,
    question
)

print(answer)