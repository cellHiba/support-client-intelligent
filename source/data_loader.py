from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")


def load_banking77(split: str = "train") -> pd.DataFrame:
    """Charge Banking77 (split = 'train' ou 'test')."""
    return pd.read_csv(RAW_DIR / f"banking77_{split}.csv")
def load_support_tickets() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "customer_support_tickets.csv")


def load_twitter_support() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "Customer_Support_on_Twitter.csv")

def load_bitext() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "bitext.csv")
