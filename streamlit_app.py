import streamlit as st
from app.chains.rag_chain import get_rag_response
from app.utils.query_parser import extract_entities

# Page config
st.set_page_config(
    page_title="Earnings Intelligence Agent",
    layout="wide"
)

# Title
st.title("📊 Earnings Intelligence Agent")

st.markdown("""
AI-powered financial analysis tool using RAG (Retrieval-Augmented Generation).

Ask questions about earnings reports of:
**INFY | TCS | RELIANCE**
""")

# Divider
st.markdown("---")

# Example prompts
st.markdown("### 💡 Try these queries:")
st.markdown("""
- What drove revenue growth in Reliance Q3 FY25?
- What is the revenue of TCS Q2 FY25?
- Give overview of Infosys Q1 FY25 earnings
- What are risks in Reliance earnings?
""")

st.markdown("---")

# Input
query = st.text_input(
    "🔍 Ask your question",
    placeholder="e.g. What drove revenue growth in Reliance Q3 FY25?"
)

# Analyze button
if st.button("Analyze"):

    if not query.strip():
        st.warning("Please enter a question")
    else:
        try:
            # Show loading
            with st.spinner("🔍 Analyzing earnings data..."):

                # Extract entities
                entities = extract_entities(query)

                # Get response
                result = get_rag_response(query)

            # Display detected entities
            st.markdown("### 🧠 Detected Query Context")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Company", entities.get("company", "N/A"))

            with col2:
                st.metric("Quarter", entities.get("quarter", "N/A"))

            with col3:
                st.metric("Fiscal Year", entities.get("fiscal_year", "N/A"))

            st.markdown("---")

            # Layout: Answer + Sources
            col1, col2 = st.columns([3, 1])

            # Answer section
            with col1:
                st.markdown("### 📌 Analysis")
                st.write(result["answer"])

            # Sources section
            with col2:
                st.markdown("### 📎 Sources")

                for src in result["sources"]:
                    st.caption(
                        f"{src['source_file']} | {src['quarter']} | {src['fiscal_year']}"
                    )

        except Exception as e:
            st.error(f"⚠️ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    "Built with ❤️ using Gemini, ChromaDB, LangChain & Streamlit"
)