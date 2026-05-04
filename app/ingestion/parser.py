from pathlib import Path
from pypdf import PdfReader


PDF_DIR = Path("data/raw/earning_pdfs")


def parse_pdf(path):

    reader=PdfReader(path)

    pages=[]

    for i,page in enumerate(reader.pages):

        text=page.extract_text()

        if text:
            pages.append({
                "page":i+1,
                "text":text
            })

    return pages


def parse_all_pdfs():

    all_docs=[]

    for pdf in PDF_DIR.glob("*.pdf"):

        print("Parsing",pdf.name)

        pages=parse_pdf(pdf)

        all_docs.append({
            "filename":pdf.name,
            "pages":pages
        })

    return all_docs


if __name__=="__main__":

    docs=parse_all_pdfs()

    print("Documents:",len(docs))