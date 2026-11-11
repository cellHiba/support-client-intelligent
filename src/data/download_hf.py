from pathlib import Path
from datasets import load_dataset

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

bitext = load_dataset("bitext/Bitext-customer-support-llm-chatbot-training-dataset")
bitext["train"].to_csv(RAW / "bitext.csv", index=False)

b77 = load_dataset("PolyAI/banking77")
b77["train"].to_csv(RAW / "banking77_train.csv", index=False)
b77["test"].to_csv(RAW / "banking77_test.csv", index=False)

print("OK :", sorted(p.name for p in RAW.iterdir()))
