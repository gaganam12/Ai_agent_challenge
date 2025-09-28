import argparse
import os
import importlib.util
import pandas as pd

# --- Choose provider based on env ---
PROVIDER = os.getenv("PROVIDER", "openai").lower()

if PROVIDER == "openai":
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

elif PROVIDER == "gemini":
    from langchain_google_genai import ChatGoogleGenerativeAI
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

elif PROVIDER == "groq":
    from langchain_groq import ChatGroq
    llm = ChatGroq(model="mixtral-8x7b-32768", temperature=0)

else:
    raise ValueError(f"Unknown PROVIDER: {PROVIDER}")


PROMPT_TEMPLATE = """
You are an AI coding agent. 
Your job: write a Python function `parse(pdf_path) -> pd.DataFrame` 
to parse a bank statement PDF into a DataFrame matching the schema of the provided CSV.

Bank: {bank}
CSV sample path: {csv_path}

Rules:
- Save code to {parser_path}.
- Use PyPDF2 or pdfplumber for PDF parsing.
- Return a pandas DataFrame with identical schema as the CSV.
"""

def run_parser_test(bank: str):
    parser_path = os.path.join("custom_parsers", f"{bank}_parser.py")
    csv_path = os.path.join("data", bank, f"{bank}_sample.csv")
    pdf_path = os.path.join("data", bank, f"{bank}_sample.pdf")

    spec = importlib.util.spec_from_file_location("parser", parser_path)
    parser = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parser)

    df_pred = parser.parse(pdf_path)
    df_true = pd.read_csv(csv_path)

    return df_pred.equals(df_true)


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True, help="Bank target, e.g., icici")
    args = parser.parse_args()
    bank = args.target.lower()

    os.makedirs("custom_parsers", exist_ok=True)

    parser_path = os.path.join("custom_parsers", f"{bank}_parser.py")
    csv_path = os.path.join("data", bank, f"{bank}_sample.csv")

    prompt = PROMPT_TEMPLATE.format(
        bank=bank, csv_path=csv_path, parser_path=parser_path
    )

    for attempt in range(3):
        print(f"[Agent] Attempt {attempt+1} to generate parser for {bank}...")
        response = llm.invoke(prompt)

        with open(parser_path, "w", encoding="utf-8") as f:
            f.write(response.content)

        try:
            if run_parser_test(bank):
                print(f"[SUCCESS] Parser for {bank} works correctly!")
                return
            else:
                print("[FAIL] Output mismatch. Retrying...")
        except Exception as e:
            print(f"[ERROR] {e}. Retrying...")

    print("[FAILED] Could not generate working parser after 3 attempts.")


if __name__ == "__main__":
    main()
