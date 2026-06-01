from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
This is paragraph 1.

This is paragraph 2.

This is paragraph 3.

This is paragraph 4.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_text(text)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:")
    print(chunk)