import chromadb
from pathlib import Path
from datetime import datetime

dbPath = Path(__file__).resolve().parents[1] / "chromaData"
collectionName = "hrsCollection"

# Retrieve collection from chromadb
def getCollection():
    chromaClient = chromadb.PersistentClient(path=str(dbPath))
    collection = chromaClient.get_or_create_collection(
        name=collectionName,
        embedding_function=None
    )
    return collection

# Store embeddings into chromadb
def storeCollection(embeddings, chunks):
    chromaClient = chromadb.PersistentClient(path=str(dbPath))

    collection = chromaClient.get_or_create_collection(
        name=collectionName,
        embedding_function=None,
        metadata={
            "description": "HRS Chroma collection",
            "created": str(datetime.now())
        }
    )

    collection.add(
        ids=[f"chunk-{i}" for i in range(len(chunks))],
        embeddings=embeddings,
        documents=[chunk.page_content for chunk in chunks]
        )

    return collection

def retrieveCollection(queryEmbedding, n_results=2):
    # chromaClient = chromadb.PersistentClient(path=dbPath)

    collection = getCollection()

    results =  collection.query(
        query_embeddings=queryEmbedding,
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )


    # We store into a dictionary rather than a zip object because a dictionary allows us to reference the fields through this notation: results["Documents"]
    # rather than having to reference it by its index in the group.
    retrievedDocuments = []

    print(f"Results: {results}")
    # batches = zip(results["ids"][0], results["documents"][0], results["metadatas"][0], results["distances"][0])

    for i in range(len(results["documents"][0])):
        retrievedDocuments.append({
            "id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })
        
    # for id, documents, metadata, distance in batches:
    #     print(f"ID: {id}")
    #     print(f"metadata : {metadata}")
    #     print(f"text: {documents}")
    #     print(f"distance: {distance}")
    #     print()
    


    # print(f"retrieved Documents: {len(retrievedDocuments)}")

    return combineTextString(retrievedContext=retrievedDocuments)


def combineTextString(retrievedContext: dict):
    contextString = ""
    for i in range(len(retrievedContext)):
        contextString += (retrievedContext[i]["text"] + "\n\n")

    return contextString