from langchain_text_splitters import TextSplitter, RecursiveCharacterTextSplitter

def split_text(documentsList) -> list[Documents]:
   text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
   )
   splits = text_splitter.split_documents(documents=documentsList)

   return splits
   print(f"Original docs: {len(documentsList)}")
   print(f"Total chunks: {len(splits)}")

   print(F"First chunk: {splits[0].page_content}")