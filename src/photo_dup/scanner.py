import hashlib
import os
from collections import defaultdict
from pathlib import Path
from typing import Dict, Generator, List

def hash_file(filepath: str, chunk_size: int = 8192) -> str:
    """Computes the SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(chunk_size), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def find_photos(directory: str) -> Generator[str, None, None]:
    """Recursively finds photo files in a directory."""
    # Common photo extensions. Can be expanded.
    photo_extensions = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".heic", ".webp"}
    
    for root, _, files in os.walk(directory):
        for file in files:
            if Path(file).suffix.lower() in photo_extensions:
                yield os.path.join(root, file)

def scan_for_duplicates(directory: str) -> Dict[str, List[str]]:
    """
    Scans a directory for duplicate photos based on content hash.
    Returns a dictionary mapping hash to a list of file paths.
    Only includes entries with more than one file (i.e., duplicates).
    """
    hashes: Dict[str, List[str]] = defaultdict(list)
    
    for photo_path in find_photos(directory):
        try:
            file_hash = hash_file(photo_path)
            hashes[file_hash].append(photo_path)
        except OSError as e:
            print(f"Error accessing {photo_path}: {e}")
            
    # Filter out unique files
    return {k: v for k, v in hashes.items() if len(v) > 1}
