import os
os.environ["USER_AGENT"] = "LangChainProject/1.0"
from loader import loadWebDocument, cleanHrsText
from documentChunking.chunking import split_text
from langchain_core.documents import Document
from sentenceTransformer.transformSentence import transform_texts, embedQuery
from sentence_transformers import SentenceTransformer
from vectorDb.actions import storeCollection, retrieveCollection

def ingestEmbeds(): 
    model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=False)  # Embedding model

    # Loading the document objects through WebBaseLoader
    documents  = loadWebDocument()

    print("Completed loading web docs.", flush=True)
    # Splitting the text in the documents into smaller segments
    splits = split_text(documentsList=documents)

    print("Completed splitting text", flush=True)

    # Embedding the text to turn into vectors for vector db preparation
    embeddings = transform_texts(splits, model = model)

    print("Completed embedding.", flush=True)
    # Vector Db
    collection = storeCollection(embeddings=embeddings, chunks=splits)
    print(f"Collection: {collection}")



ingestEmbeds()