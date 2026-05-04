from app.chains.rag_chain import get_rag_response
import os
os.environ["LANGCHAIN_TRACING_V2"] = "false"

def main():

    print("\n📊 Earnings Intelligence Agent\n")

    while True:

        query = input("\nAsk a question: ")

        if query.lower() == "exit":
            break

        result = get_rag_response(query)

        print("\n📌 Answer:\n")
        print(result["answer"])

        print("\n📎 Sources:")
        for s in result["sources"]:
            print(s)

if __name__ == "__main__":
    main()