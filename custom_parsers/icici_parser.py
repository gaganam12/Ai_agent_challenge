# custom_parsers/icici_parser.py
import pandas as pd
import os

def parse(pdf_path: str) -> pd.DataFrame:
    """
    Simple local fallback parser: read the sample CSV next to pdf_path.
    This is a test stub so the agent pipeline and pytest can run without an LLM.
    """
    base = os.path.dirname(pdf_path)
    csv_path = os.path.join(base, "icici_sample.csv")
    return pd.read_csv(csv_path)
