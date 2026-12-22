import os
os.environ["USER_AGENT"] = "LangChainProject/1.0"
from loader import loadWebDocument, cleanHrsText
from documentChunking.chunking import split_text
from langchain_core.documents import Document
from sentenceTransformer.transformSentence import transform_texts, embedQuery
from sentence_transformers import SentenceTransformer
from vectorDb.actions import storeCollection, retrieveCollection
from llamaServerConnection import connect

def ask():
    model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=False)  # Embedding model

    print("I obtain knowledge of the Hawaii Revised Statutes. How can I help you?")
    query = input()

    embeddedQuery = embedQuery(query=query, model=model)
   

    documentText = retrieveCollection(queryEmbedding=embeddedQuery)

 
    connect.connectLLM(userQuery=query, retrievedContext=documentText)
    

if __name__ == "__main__":
    ask()

