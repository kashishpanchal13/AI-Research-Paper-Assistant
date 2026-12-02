
from pdf_processor import extract_text_from_pdf, create_chunks

pages = extract_text_from_pdf("sample.pdf")

chunks = create_chunks(pages)

print("Total Pages:", len(pages))
print("Total Chunks:", len(chunks))

print("\nFirst Chunk:")
print(chunks[0]["text"])
