
import gradio as gr
import numpy as np
import faiss

from pypdf import PdfReader
from docx import Document
from sentence_transformers import SentenceTransformer
from transformers import pipeline


# Load AI models
print("Loading embedding model...")
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Loading Qwen model...")
generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    device=-1
)


# Extract text from PDF or DOCX
def extract_text(file_path):
    if file_path.lower().endswith(".pdf"):
        reader = PdfReader(file_path)
        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif file_path.lower().endswith(".docx"):
        doc = Document(file_path)
        return "\n".join(
            p.text for p in doc.paragraphs if p.text.strip()
        )

    else:
        raise ValueError("Please upload a PDF or DOCX file.")


# Split text into chunks
def split_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        chunk = text[start:start + chunk_size]

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Process uploaded document
def process_document(file_path):
    if not file_path:
        return "Please upload a document.", [], None

    try:
        document_text = extract_text(file_path)

        if not document_text.strip():
            return "No readable text found in the document.", [], None

        chunks = split_text(document_text)

        embeddings = embedding_model.encode(
            chunks,
            convert_to_numpy=True
        ).astype("float32")

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)

        return (
            f"Document processed successfully! {len(chunks)} chunks created.",
            chunks,
            index
        )

    except Exception as e:
        return f"Error processing document: {str(e)}", [], None


# Retrieve relevant chunks
def search_documents(query, chunks, index, top_k=5):
    query_embedding = embedding_model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    k = min(top_k, index.ntotal)

    distances, indices = index.search(query_embedding, k)

    return [
        chunks[i]
        for i in indices[0]
        if i != -1
    ]


# Generate answer using Qwen
def rag_answer(query, chunks, index):
    results = search_documents(query, chunks, index)
    context = "\n\n".join(results)

    prompt = f"""<|im_start|>system
You are a helpful document assistant.
Answer using only the provided context.
If the answer is not available, say:
The information is not available in the uploaded document.
<|im_end|>
<|im_start|>user
Context:
{context}

Question: {query}
<|im_end|>
<|im_start|>assistant
"""

    response = generator(
        prompt,
        max_new_tokens=150,
        do_sample=False
    )

    return response[0]["generated_text"][len(prompt):].strip()


# Chat function
def chat(message, history, chunks, index):
    if not message.strip():
        return history

    if index is None or not chunks:
        answer = "Please upload and process a document first."
    else:
        answer = rag_answer(message, chunks, index)

    history = history or []
    history = history + [[message, answer]]

    return history


# Gradio interface
with gr.Blocks(title="Chat With Your Documents") as demo:

    gr.Markdown("# Chat With Your Documents")
    gr.Markdown("Upload a PDF or DOCX document and ask questions about it.")

    chunks_state = gr.State([])
    index_state = gr.State(None)

    file_input = gr.File(
        label="Upload your document",
        file_types=[".pdf", ".docx"],
        type="filepath"
    )

    process_button = gr.Button("Process Document")
    status = gr.Textbox(label="Document Status", interactive=False)

    chatbot = gr.Chatbot(label="Document Assistant")

    message = gr.Textbox(
        label="Ask a question",
        placeholder="Enter your question here..."
    )

    process_button.click(
        process_document,
        inputs=file_input,
        outputs=[status, chunks_state, index_state]
    )

    message.submit(
        chat,
        inputs=[message, chatbot, chunks_state, index_state],
        outputs=chatbot
    ).then(
        lambda: "",
        outputs=message
    )

demo.launch()
