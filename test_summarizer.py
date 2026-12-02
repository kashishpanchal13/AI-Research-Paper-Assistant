
print("STEP 1: Starting program")

from pdf_processor import extract_text_from_pdf, create_chunks
print("STEP 2: PDF processor imported")

from summarizer import summarize_chunks
print("STEP 3: Summarizer imported")

print("STEP 4: Reading PDF")

pages = extract_text_from_pdf("sample.pdf")
print("Total Pages:", len(pages))

chunks = create_chunks(pages)
print("Total Chunks:", len(chunks))

print("\nSTEP 5: Generating summaries")

summaries = summarize_chunks(chunks[:3])

print("\n===== AI GENERATED SUMMARY =====")

for i, summary in enumerate(summaries, 1):
    print(f"\nSummary {i}:")
    print(summary)

print("\nSTEP 6: Summarization completed!")
