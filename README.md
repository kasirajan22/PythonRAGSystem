# Python RAG (Retrieval-Augmented Generation) System

A Python-based RAG system that processes PDF documents, creates embeddings, stores them in Pinecone vector database, and enables intelligent querying using OpenAI's language models.

## 🚀 Features

- **PDF Processing**: Extract and chunk text from PDF documents
- **Vector Embeddings**: Generate embeddings using OpenAI's embedding models
- **Vector Storage**: Store and retrieve vectors using Pinecone database
- **Intelligent Querying**: Query documents with context-aware responses
- **Modular Architecture**: Clean separation of concerns with dedicated modules

## 📁 Project Structure

```
Python/Two/
├── src/
│   └── python/
│       ├── dataprocessor.py    # Main data processing pipeline
│       ├── QueryProcessor.py   # Query processing and response generation
│       ├── vectorstore.py      # Pinecone vector database operations
│       ├── embedder.py         # Text embedding functionality
│       ├── llm.py             # LLM integration for responses
│       └── requirements.txt    # Python dependencies
├── venv/                      # Virtual environment
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- OpenAI API key
- Pinecone API key

### Setup

1. **Navigate to project directory**
   ```bash
   # Make sure you're in the project root directory
   pwd  # Should show your project path
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r src/python/requirements.txt
   ```

4. **Environment Configuration**
   
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   PINECONE_API_KEY=your_pinecone_api_key_here
   PINECONE_INDEX_NAME=your_pinecone_index_name_here
   ```

## 📦 Dependencies

- `pypdf` - PDF text extraction
- `openai` - OpenAI API integration
- `pinecone` - Pinecone vector database
- `python-dotenv` - Environment variable management

## 🚀 Usage

### Data Processing Pipeline

Process PDF documents and store embeddings:

```bash
python3 src/python/dataprocessor.py
```

This will:
- Extract text from PDF files
- Create text chunks
- Generate embeddings
- Store vectors in Pinecone

### Query Processing

Query your documents:

```bash
python3 src/python/QueryProcessor.py
```

Or use programmatically:

```python
from QueryProcessor import process_user_query

# Ask questions about your documents
response = process_user_query("What is the minimum experience required?")
```

## 🔧 Configuration

### Pinecone Setup

1. Create a Pinecone account at [pinecone.io](https://pinecone.io)
2. Create a new index with appropriate dimensions (typically 1536 for OpenAI embeddings)
3. Add your API key and index name to the `.env` file

### OpenAI Setup

1. Get your API key from [OpenAI](https://platform.openai.com)
2. Add it to your `.env` file

## 📝 Module Description

### `dataprocessor.py`
Main pipeline for processing documents and storing embeddings.

### `QueryProcessor.py`
Handles user queries and generates contextual responses.

### `vectorstore.py`
Manages Pinecone vector database operations:
- `store_in_pinecone()` - Store embeddings
- `search_in_pinecone()` - Retrieve similar vectors

### `embedder.py`
Text embedding functionality using OpenAI's embedding models.

### `llm.py`
Language model integration for generating responses with context.

## 🔍 Example Usage

```python
# Process a user query
from QueryProcessor import process_user_query

# Ask about document content
result = process_user_query("What are the key requirements mentioned?")
print(result)
```

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure virtual environment is activated: `source venv/bin/activate`
   - Verify all packages are installed: `pip install -r src/python/requirements.txt`

2. **Pinecone Connection Issues**
   - Check API key and index name in `.env` file
   - Verify index exists in your Pinecone dashboard

3. **OpenAI API Errors**
   - Verify API key is valid
   - Check API usage limits

### Environment Setup

Always activate the virtual environment before running scripts:

```bash
# You should see (venv) in your prompt
source venv/bin/activate

# Run your scripts
python3 src/python/QueryProcessor.py
```

## 📄 License

This project is for educational and development purposes.
