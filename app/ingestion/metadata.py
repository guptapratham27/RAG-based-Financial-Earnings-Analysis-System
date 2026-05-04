from pathlib import Path


def extract_metadata(filename):

    name = Path(filename).stem

    parts = name.split("_")

    if "annual" in name.lower():

        return {
            "company": parts[0],
            "quarter": "All",
            "fiscal_year": parts[1],
            "doc_type": "annual"
        }

    return {
        "company": parts[0],
        "quarter": parts[1],
        "fiscal_year": parts[2],
        "doc_type": parts[3]
    }