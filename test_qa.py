
print("Starting Research Paper Q&A System...")

from pdf_processor import extract_text_from_pdf, create_chunks
from qa import answer_question

print("\nReading research paper...")

pages = extract_text_from_pdf("sample.pdf")
chunks = create_chunks(pages)

print("Total Pages:", len(pages))
print("Total Chunks:", len(chunks))

print("\n===== ASK YOUR RESEARCH PAPER =====")

while True:
    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you!")
        break

    answer = answer_question(question, chunks)

    print("\nAI Answer:", answer)
