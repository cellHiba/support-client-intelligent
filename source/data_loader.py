from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")


def _read(filename: str) -> pd.DataFrame:
    """Lit un CSV de data/raw avec un message d'erreur explicite."""
    path = RAW_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"{path} introuvable. Télécharge les données (lien dans le README) "
            f"et place-les dans data/raw/."
        )
    return pd.read_csv(path)


def load_banking77(split: str = "train") -> pd.DataFrame:
    """Charge Banking77 (split = 'train' ou 'test')."""
    return _read(f"banking77_{split}.csv")


def load_support_tickets() -> pd.DataFrame:
    return _read("customer_support_tickets.csv")


def load_twitter_support() -> pd.DataFrame:
    return _read("Customer Support on Twitter.csv")


def load_bitext() -> pd.DataFrame:
    return _read("bitext.csv")


if __name__ == "__main__":
    print("banking77 train:", load_banking77().shape)
    print("banking77 test:", load_banking77("test").shape)
    print("bitext:", load_bitext().shape)
    print("tickets:", load_support_tickets().shape)
    print("twitter:", load_twitter_support().shape)