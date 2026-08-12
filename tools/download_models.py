"""Download semantic model weights excluded from Git."""

from pathlib import Path

from huggingface_hub import hf_hub_download, snapshot_download

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"


def main() -> None:
    MODELS.mkdir(parents=True, exist_ok=True)
    print("Downloading Grounding DINO Tiny...")
    snapshot_download(
        "IDEA-Research/grounding-dino-tiny",
        local_dir=MODELS / "grounding-dino-tiny",
    )
    print("Downloading SAM 2.1 Hiera Tiny...")
    hf_hub_download(
        "facebook/sam2.1-hiera-tiny",
        "sam2.1_hiera_tiny.pt",
        local_dir=MODELS,
    )
    print(f"Models ready in {MODELS}")


if __name__ == "__main__":
    main()
