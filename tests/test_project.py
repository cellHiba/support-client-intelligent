from pathlib import Path


def test_download_script_exists():
    script = Path("src/data/download_hf.py")
    assert script.exists()
