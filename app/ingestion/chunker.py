from langchain.text_splitter import RecursiveCharacterTextSplitter


def get_text_splitter():

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    return splitter


def chunk_text(text):

    splitter=get_text_splitter()

    chunks=splitter.split_text(text)

    return chunks