
from transformers import pipeline

print("Loading AI summarization model...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

def summarize_text(text):
    result = summarizer(
        text,
        max_length=100,
        min_length=30,
        do_sample=False,
        truncation=True
    )

    return result[0]["summary_text"]


def summarize_chunks(chunks):
    summaries = []

    for chunk in chunks:
        summary = summarize_text(chunk["text"])
        summaries.append(summary)

    return summaries
