import importlib
import sys
import torch

REQUIRED = [
    "whisper",
    "torch",
    "tqdm",
    "googletrans",
    "ffmpeg"
]

def check_dependencies():
    missing = []
    for pkg in REQUIRED:
        try:
            importlib.import_module(pkg)
        except ImportError:
            missing.append(pkg)
    if missing:
        print("❌ Missing dependencies:", ", ".join(missing))
        print("➡️ Please install them with:")
        print(f"pip install {' '.join(missing)}")
        sys.exit(1)

def get_device():
    """Return 'cuda' if GPU + CUDA available, else 'cpu'."""
    if torch.cuda.is_available():
        try:
            torch.zeros(1).to("cuda")
            print("✅ CUDA GPU detected — using GPU")
            return "cuda"
        except Exception:
            print("⚠️ CUDA library not working, falling back to CPU")
            return "cpu"
    else:
        print("ℹ️ No GPU detected — using CPU")
        return "cpu"