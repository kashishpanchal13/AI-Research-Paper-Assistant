# 📚 AI Research Paper Assistant

An AI-powered application designed to help students and researchers understand academic papers easily. It extracts text from PDF documents, generates AI-powered summaries, and answers questions based on the uploaded research papers.

## 🚀 Features

- **PDF Upload:** Upload research papers in PDF format.
- **Text Extraction:** Extract text from PDF documents using PyPDF2.
- **Text Chunking:** Divide extracted text into smaller, manageable sections.
- **AI Summarization:** Generate concise summaries using Transformer-based models.
- **Question Answering:** Ask questions and receive answers based on the uploaded research paper.
- **Interactive Interface:** User-friendly web interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyPDF2 | PDF text extraction |
| Hugging Face Transformers | AI summarization and question answering |
| PyTorch | Deep learning framework |

## 📂 Project Structure

```text
AI-Research-Paper-Assistant/
│
├── app.py
├── pdf_processor.py
├── summarizer.py
├── qa.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kashishpanchal13/AI-Research-Paper-Assistant.git
```

### 2. Open the project folder

```bash
cd AI-Research-Paper-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 💡 How It Works

1. Upload a research paper in PDF format.
2. The application extracts text from the PDF.
3. Extracted text is divided into smaller chunks.
4. The AI model generates summaries of the text.
5. Users can enter questions about the research paper.
6. The question-answering model generates relevant answers.

## 🎯 Project Objective

The main objective is to simplify research paper reading and help students and researchers understand lengthy academic documents efficiently using Artificial Intelligence and Natural Language Processing.

## 🔮 Future Improvements

- Support for multiple research paper formats.
- Improved answer accuracy using semantic search.
- Downloadable summaries.
- Research paper comparison.
- Cloud deployment for online access.

## 👩‍💻 Author

**Kashish Panchal**

GitHub: https://github.com/kashishpanchal13

## 🔗 Project Repository

[AI Research Paper Assistant](https://github.com/kashishpanchal13/AI-Research-Paper-Assistant)

## 📌 Project Status

Completed – Python-based AI application with an interactive Streamlit interface.
