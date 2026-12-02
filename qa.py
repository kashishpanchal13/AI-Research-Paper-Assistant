
from transformers import pipeline

print("Loading Question Answering Model...")

qa_model = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)

def answer_question(question, chunks):
    best_answer = "No answer found."
    best_score = 0

    for chunk in chunks:
        result = qa_model(
            question=question,
            context=chunk["text"]
        )

        if result["score"] > best_score:
            best_score = result["score"]
            best_answer = result["answer"]

    return best_answer
