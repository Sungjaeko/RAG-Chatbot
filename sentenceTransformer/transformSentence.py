def transform_texts(textSplits, model):

    if not textSplits:
        raise ValueError("No document chunks to embed.")

    print(f"transform_texts: {textSplits[0]}")



    text = [chunk.page_content for chunk in textSplits]
    # embed the chunks
    documentEmbedding = model.encode_document(
    text,
    prompt="search_document: ")

    print(f"Document shape: {documentEmbedding.shape}")

    return documentEmbedding



def embedQuery(query, model):
    if not query:
        raise ValueError("No query to embed")
    queryEmbedding = model.encode_query(query, prompt="search_query: ")

    return queryEmbedding