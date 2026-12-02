
import PyPDF2

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    pages = []

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            pages.append({
                "page": page_number + 1,
                "text": text
            })

    return pages

def create_chunks(pages, chunk_size=200, overlap=40):
    chunks = []

    for page in pages:
        words = page["text"].split()
        start = 0

        while start < len(words):
            chunk_words = words[start:start + chunk_size]

            chunks.append({
                "page": page["page"],
                "text": " ".join(chunk_words)
            })

            start += chunk_size - overlap

    return chunks