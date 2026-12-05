# Chat With Your Documents 📄🤖

## Project Overview
Chat With Your Documents is a Retrieval-Augmented Generation (RAG) application that allows users to upload documents and ask questions based on their content.

The application retrieves relevant information from uploaded documents and uses a Large Language Model (LLM) to generate answers.

## Features
- Upload PDF and DOCX documents.
- Extract and process document text.
- Split text into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve vectors using FAISS.
- Generate context-based answers using Qwen LLM.
- Interactive interface built with Gradio.

## Technologies Used
- Python
- Sentence Transformers
- FAISS
- Hugging Face Transformers
- Qwen2.5-0.5B-Instruct
- Gradio
- PyPDF
- Python-docx

## RAG Workflow
Document Upload → Text Extraction → Chunking → Embeddings → FAISS Vector Search → Context Retrieval → Qwen LLM → Answer

## Project Structure
- `app.py` – Main application
- `requirements.txt` – Project dependencies
- `.gitignore` – Excludes private and temporary files

## How to Run Locally

1. Clone the repository.
2. Install the dependencies:

   `pip install -r requirements.txt`

3. Run the application:

   `python app.py`

## Demo
A temporary Gradio demo link was generated for testing. It may expire and is not permanent hosting.

## Learning Outcomes
Through this project, I gained practical experience in document processing, embeddings, semantic search, vector databases, and Retrieval-Augmented Generation.

## Internship
Developed as part of Module 04 – RAG, Embeddings & Vector Databases, under the Generative AI Internship at Codomax Digital Solutions.
