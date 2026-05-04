import json
import re
from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import GOOGLE_API_KEY


def extract_entities(query):

    llm = ChatGoogleGenerativeAI(
        model="models/gemini-2.5-flash",
        temperature=0,
        google_api_key=GOOGLE_API_KEY
    )

    prompt = f"""
Extract the following from the query:

- company (INFY, TCS, RELIANCE)
- quarter (Q1, Q2, Q3, Q4 or null)
- fiscal_year (FY24, FY25 etc or null)

Return ONLY valid JSON. No explanation.

Example:
{{
  "company": "RELIANCE",
  "quarter": "Q2",
  "fiscal_year": "FY25"
}}

Query:
{query}
"""

    response = llm.invoke(prompt)
    text = response.content.strip()

    # 🔥 Extract JSON using regex (VERY IMPORTANT)
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        json_str = match.group(0)
        return json.loads(json_str)

    # fallback
    return {
        "company": None,
        "quarter": None,
        "fiscal_year": None
    }