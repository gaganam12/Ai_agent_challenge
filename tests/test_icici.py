# tests/test_icici.py
import importlib.util, os, pandas as pd

def load_parser(path):
    spec = importlib.util.spec_from_file_location("parser", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_icici_parser():
    parser_path = os.path.join("custom_parsers", "icici_parser.py")
    parser = load_parser(parser_path)
    df_pred = parser.parse(os.path.join("data", "icici", "icici_sample.pdf"))
    df_true = pd.read_csv(os.path.join("data", "icici", "icici_sample.csv"))
    assert df_pred.equals(df_true)
