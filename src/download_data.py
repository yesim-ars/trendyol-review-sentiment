"""Download the original CSV from the Hugging Face dataset repository."""

from hashlib import sha256
from pathlib import Path

from huggingface_hub import hf_hub_download

REPO_ID = "Doukan/trendyol-turkish-product-reviews"
FILENAME = "trendyol_reviews_20251212_000835.csv"
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"

def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    destination = RAW_DIR / FILENAME
    if destination.exists():
        print(f"Dosya zaten mevcut, üzerine yazılmadı: {destination}")
        return
    cached_path = Path(hf_hub_download(repo_id=REPO_ID, filename=FILENAME, repo_type="dataset"))
    destination.write_bytes(cached_path.read_bytes())
    print(f"İndirildi: {destination}")
    print(f"Boyut: {destination.stat().st_size:,} bayt")
    print(f"SHA-256: {sha256(destination.read_bytes()).hexdigest()}")

if __name__ == "__main__":
    main()
