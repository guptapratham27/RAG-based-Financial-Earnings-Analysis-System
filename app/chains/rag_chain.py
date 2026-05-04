from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI


from app.retrieval.embeddings import get_embeddings
from app.retrieval.reranker import Reranker
from app.config import GOOGLE_API_KEY
from app.utils.query_parser import extract_entities



def get_rag_response(query):

    # Load DB
    db = Chroma(
        persist_directory="data/chroma_db",
        embedding_function=get_embeddings()
    )

    entities = extract_entities(query)

    company = entities["company"]
    quarter = entities["quarter"]
    year = entities["fiscal_year"]
    if not company:
        return {
            "answer": "Could not detect company. Please mention INFY, TCS or RELIANCE.",
            "sources": []
        }

    filters = [{"company": company}, {"doc_type": "earnings"}]

    if quarter:
        filters.append({"quarter": quarter})

    if year:
        filters.append({"fiscal_year": year})

    # Step 1: retrieve
    results = db.similarity_search(
    query,
    k=10,
    filter={"$and": filters}
)

    # Step 2: clean
    clean_docs = []
    for d in results:
        text = d.page_content.lower()

        if "media release" in text:
            continue
        if "registered office" in text:
            continue

        clean_docs.append(d)

    # Step 3: rerank
    reranker = Reranker()
    final_docs = reranker.rerank(query, clean_docs, top_k=3)

    # Step 4: build context
    context = "\n\n".join([d.page_content for d in final_docs])

    # Step 5: LLM
    llm = ChatGoogleGenerativeAI(
        model="models/gemini-2.5-flash",
        temperature=0,
        google_api_key=GOOGLE_API_KEY
    )

    prompt = f"""
You are a financial analyst.

If the question asks for a specific metric (like revenue, profit, etc),
you MUST extract the exact number from the context.

Do NOT say "not available" if a number exists.

Context:
{context}

Question:
{query}

Give direct answer first, then explanation.

Output format:

Summary:
(2-3 lines overview)

Key Drivers:
- Bullet points explaining revenue/profit drivers

Bull Case:
- Positive signals

Bear Case:
- Risks or concerns

Key Metrics:
- Mention important numbers (revenue, EBITDA, growth)

Risks:
- Explicit risk factors

Important:
- Be precise and to the point
- Do NOT hallucinate
- Only use provided context
"""

    response = llm.invoke(prompt)

    return{

        "answer": response.content,
        "sources": [d.metadata for d in final_docs]

    } 