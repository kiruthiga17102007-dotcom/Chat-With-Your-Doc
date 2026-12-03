
# Chat With Your Documents

## Project Overview
Chat With Your Documents is an AI-powered application that allows users to upload PDF and DOCX documents and ask questions about their content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate answers.

## Technologies Used
- Python
- Gradio
- Sentence Transformers
- FAISS
- Qwen2.5-0.5B-Instruct
- Hugging Face Transformers
- PyPDF
- Python-docx

## Project Workflow
1. Upload a PDF or DOCX document.
2. Extract text from the document.
3. Split the text into smaller chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in FAISS.
6. Retrieve relevant chunks based on user questions.
7. Generate answers using the Qwen language model.
8. Display answers through Gradio.

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

## Features
- PDF and DOCX document support
- Automatic text extraction
- Text chunking
- Semantic similarity search
- AI-powered question answering
- Interactive Gradio interface

## Model Information
- Embedding Model: sentence-transformers/all-MiniLM-L6-v2
- Language Model: Qwen/Qwen2.5-0.5B-Instruct

## Privacy
Documents are processed locally by the application. Do not upload confidential documents to public hosting services.

## Project Type
Internship Module 04 – RAG, Embeddings & Vector Databases.
