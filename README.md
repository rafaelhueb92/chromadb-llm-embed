# 📚 Chroma DB Study 🚀

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20DB-9cf?style=flat-square)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5--Turbo-green?style=flat-square&logo=openai)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat-square)

A comprehensive study project for exploring **ChromaDB** vector database integration with OpenAI's language models. This project implements a semantic search and question-answering system for recipe documents.

## 🎯 Features

- 🔍 **Semantic Search**: Vector-based document retrieval using ChromaDB
- 🤖 **AI-Powered QA**: Intelligent question answering with GPT-3.5-Turbo
- 📄 **Document Embedding**: Automatic document processing and embedding
- 📊 **Chunk Analytics**: Detailed metrics on document chunks and embeddings
- 📖 **Recipe Domain**: Specialized for recipe-related queries

## 🏗️ Architecture

```
app.py (Main Application)
├── embed.py (Document Embedding)
├── services.py (ChromaDB & OpenAI Setup)
└── data/ (Document Storage)
```

## 📋 Requirements

- Python 3.8+
- OpenAI API Key
- Dependencies listed in `requirements.txt`

## 🚀 Getting Started

### 1️⃣ Installation

```bash
pip install -r requirements.txt
```

### 2️⃣ Configuration

Set up your OpenAI API key:

```bash
export OPENAI_API_KEY="your-api-key-here"
```

### 3️⃣ Run the Application

```bash
python app.py
```

## 📦 Core Modules

### `app.py` 🎬
- Main application entry point
- Document verification and embedding
- Query processing and response generation

### `embed.py` 📝
- Document embedding pipeline
- Data preprocessing

### `services.py` ⚙️
- ChromaDB client initialization
- OpenAI client setup
- Collection management

## 🔧 Key Functions

- `verify_data_embedded()` - Checks if documents are embedded
- `measure_chunks()` - Analyzes chunk statistics
- `query_documents()` - Retrieves relevant document chunks
- `generate_response()` - Generates AI responses using context

## 📊 Example Usage

```python
question = "How much cool time in chocolate cake?"
relevant_chunks = query_documents(question)
answer = generate_response(question, relevant_chunks)
```

## 🗂️ Project Structure

```
chroma-db-study/
├── app.py                 # Main application
├── embed.py               # Embedding utilities
├── services.py            # Service configurations
├── requirements.txt       # Python dependencies
├── data/                  # Document storage
├── db/                    # ChromaDB vector store
├── examples/              # Example implementations
└── venv/                  # Virtual environment
```

## 🔐 Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key

## 📚 Documentation

Refer to individual module files for detailed documentation and function signatures.

## 🤝 Contributing

Feel free to explore and modify this project for educational purposes!

## 📄 License

MIT License

---

⭐ Star this repository if you find it helpful!
