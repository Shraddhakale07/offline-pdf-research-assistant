# Offline Document Research Assistant

An offline AI-powered document question-answering system using Retrieval-Augmented Generation (RAG).

## Features

- Upload documents in multiple formats
- Extract text from documents
- Split documents into smaller chunks
- Generate semantic embeddings
- Store embeddings using ChromaDB
- Retrieve relevant information using similarity search
- Generate answers using Llama 3
- Runs locally using Ollama
- Works without internet after required models and libraries are installed
- Streamlit-based user interface

## Supported File Formats

- PDF
- DOC
- DOCX
- TXT
- MD
- RTF
- PPT
- PPTX
- XLS
- XLSX
- CSV

## Technology Stack

- Python
- Streamlit
- LangChain
- Sentence Transformers
- ChromaDB
- Ollama
- Llama 3
- PyPDF
- python-docx
- python-pptx
- OpenPyXL

## Project Flow

Document Upload  
↓  
Text Extraction  
↓  
Text Chunking  
↓  
Embedding Generation  
↓  
ChromaDB  
↓  
Similarity Search  
↓  
Relevant Context  
↓  
Llama 3  
↓  
Answer

## Privacy

The system is designed for local/offline document processing. Documents and questions do not need to be sent to external AI APIs.

## How to Run

```bash
python -m streamlit run app.py