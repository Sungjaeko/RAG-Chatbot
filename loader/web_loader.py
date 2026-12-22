from langchain_community.document_loaders import WebBaseLoader
import bs4, re
from bs4 import BeautifulSoup
from langchain_core.documents import Document

definitions_link = 'https://www.capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846/HRS_0846-0001.htm'
registration_rq_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0002.htm'
duties_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0004.htm'
periodic_ver_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0005.htm'
registration_change_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0006.htm'
notification_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0007.htm'
immunity_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0008.htm'
comply_failure_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0009.htm'
termination_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0010.htm'
repealed_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0011.htm'
tolling_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0012.htm'
repealed_2_link = 'https://capitol.hawaii.gov/hrscurrent/Vol14_Ch0701-0853/HRS0846E/HRS_0846E-0013.htm'

# HRS Theft
hrs_theft_1 = 'https://law.justia.com/codes/hawaii/title-37/chapter-708/section-708-830/?utm_source=chatgpt.com'
hrs_theft_15 = 'https://law.justia.com/codes/hawaii/title-37/chapter-708/section-708-830-5/?utm_source=chatgpt.com'
hrs_theft_2 = 'https://law.justia.com/codes/hawaii/title-37/chapter-708/section-708-831/?utm_source=chatgpt.com'
hrs_theft_3 = 'https://law.justia.com/codes/hawaii/title-37/chapter-708/section-708-832/?utm_source=chatgpt.com'
hrs_theft_4 = 'https://law.justia.com/codes/hawaii/title-37/chapter-708/section-708-833/?utm_source=chatgpt.com'

def loadWebDocument() -> WebBaseLoader:
    loader = WebBaseLoader(
        web_paths=([
            definitions_link,
            registration_rq_link,
            duties_link,
            periodic_ver_link,
            registration_change_link,
            notification_link,
            immunity_link,
            comply_failure_link,
            termination_link,
            repealed_link,
            tolling_link,
            repealed_2_link,
            hrs_theft_1,
            hrs_theft_15,
            hrs_theft_2,
            hrs_theft_3,
            hrs_theft_4
        ]),
        bs_kwargs=dict(
            parse_only=bs4.SoupStrainer(
                name=("body")
            )
        )
    )

    web: Iterator[Document] = loader.lazy_load()
    docs = []
    for doc in web:
        cleanDoc = cleanHrsText(doc)
        docs.append(cleanDoc)

    return docs




def cleanHrsText(document: Document) -> Document:
    text = document.page_content.replace("\r\n", "\n").replace("\r", "\n")

    # 0. Normalize Windows/legacy carriage returns (\r\n and \r) to \n FIRST
    text = document.page_content.replace("\r\n", "\n").replace("\r", "\n")

    # 1. Remove the trailing navigation footer ("Previous ... Next")
    text = re.sub(
        r"\s*Previous\s+Vol\d+_Ch[\d-]+\s+Next\s*$", "", text, flags=re.DOTALL
    )

    # 2. Keep newline before subsections like (a), (1), (12), or §, otherwise replace newline with a space
    text = re.sub(r"\n+(?!\s*(?:\([a-z0-9]+\)|§))", " ", text)
    
    # 3. Collapse multiple spaces/tabs into a single space
    text = re.sub(r"[ \t]+", " ", text)

    document.page_content = text.strip()

    return document


    
