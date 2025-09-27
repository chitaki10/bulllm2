#!/usr/bin/env python3
import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(message)s")
log = logging.getLogger("scaffold")
    
ROOT = Path("digibull_rag")

# Directories to create
DIRS = [
    ROOT / "data" / "pdfs",
    ROOT / "data" / "web_raw",
    ROOT / "embeddings" / "faiss_index",
    ROOT / "notebooks",
    ROOT / "src" / "loaders",
]

# Files to create (empty placeholders)
FILES = [
    ROOT / "data" / "pdfs" / "digibull.pdf",         # put the actual PDF here later
    ROOT / "data" / "web_raw" / "sitemap.txt",
    ROOT / "embeddings" / "faiss_index" / "index.faiss",
    ROOT / "embeddings" / "faiss_index" / "docstore.pkl",
    ROOT / "notebooks" / "1_ingest_digibull.ipynb",
    ROOT / "src" / "loaders" / "web_loader.py",
    ROOT / "src" / "loaders" / "pdf_loader.py",
    ROOT / "src" / "chunking.py",
    ROOT / "src" / "embed.py",
    ROOT / "src" / "build_index.py",
    ROOT / ".env",
    ROOT / "requirements.txt",
    ROOT / "README.md",
]

def ensure_dirs(dirs):
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
        log.info(f"Ensured directory: {d}")

def touch_files(files):
    for f in files:
        if not f.exists() or f.stat().st_size == 0:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.touch(exist_ok=True)
            log.info(f"Created empty file: {f}")
        else:
            log.info(f"File exists and non-empty, skipped: {f}")

def main():
    ensure_dirs(DIRS)
    touch_files(FILES)
    log.info("Project structure created. Place your digibull.pdf in data/pdfs.")

if __name__ == "__main__":
    main()
