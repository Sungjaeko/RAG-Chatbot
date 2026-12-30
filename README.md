# Hawaii Revised Statutes RAG Chatbot

A retrieval-augmented generation (RAG) project for asking questions about selected sections of the Hawaii Revised Statutes (HRS). The project loads public statute pages, splits them into chunks, embeds the chunks locally, stores them in ChromaDB, retrieves relevant passages for a question, and sends those passages to a local OpenAI-compatible LLM server for a grounded answer.

This is a learning and portfolio project. It provides legal information from a limited public corpus, not legal advice.

## Corpus scope

The current corpus is intentionally narrow. It includes selected public pages for:

- HRS §846-1 definitions
- HRS chapter 846E registration-related sections, including §§846E-2 and 846E-4 through 846E-13
- HRS theft sections §§708-830, 708-830.5, 708-831, 708-832, and 708-833

Sources are public Hawaii Legislature pages and Justia pages listed in `loader/web_loader.py`. The project does not use private records or non-public government data.

## Architecture

```text
Public HRS pages
  -> WebBaseLoader + text cleaning
  -> RecursiveCharacterTextSplitter (1000 chars, 200 overlap)
  -> local SentenceTransformer embeddings
       nomic-ai/nomic-embed-text-v1.5
  -> ChromaDB collection: hrsCollection
  -> query embedding + vector retrieval
  -> local OpenAI-compatible LLM server
  -> grounded answer
```

Main components:

- `loader/` loads and cleans statute web pages.
- `documentChunking/` splits loaded documents into overlapping chunks.
- `sentenceTransformer/` embeds document chunks and user queries.
- `vectorDb/` stores embeddings in ChromaDB and retrieves matching passages.
- `llamaServerConnection/` sends the question and retrieved context to a local LLM server.
- `ingest.py` builds the local vector database.
- `ask.py` runs the command-line question flow.

## Setup

Requirements:

- Python 3.11+
- A local OpenAI-compatible LLM server, such as llama.cpp server, listening at `http://localhost:8080/v1`
- The server should expose a model named `local-model`, matching `llamaServerConnection/connect.py`

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The first ingest downloads the SentenceTransformer embedding model.

## Run

Build the local ChromaDB collection:

```bash
python ingest.py
```

Start your local LLM server, then ask a question:

```bash
python ask.py
```

Example question:

```text
What are the registration requirements under Hawaii Revised Statutes chapter 846E?
```

## Current limitations

- The corpus covers only the selected sections listed above, not the full Hawaii Revised Statutes.
- The interface is a single-question command-line flow; there is no web UI yet.
- Source/section metadata and inline citations are being added so answers can point back to the exact statute text.
- Retrieval evaluation is in progress. No Hit@k or MRR results are claimed until the evaluation set has been run against the live collection.
- Answers depend on the quality of the retrieved passages and the local LLM. Verify important legal questions against the official statute text.

## Roadmap

- Persist source and section metadata for every chunk and return citations with answers.
- Finish a 10-question retrieval evaluation with Hit@1, Hit@4, and MRR.
- Compare local LLM generation with a hosted model using the same retrieval and prompt.
- Add a FastAPI backend and a small web UI.
