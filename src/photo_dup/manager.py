import os
import shutil
import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, List

def process_duplicates(duplicates_dict: Dict[str, List[str]], output_folder: str) -> None:
    """
    Processes duplicates by moving them to an output folder and generating a report.
    kept_file logic: currently keeps the file with the shortest path length.
    """
    if not duplicates_dict:
        print("No duplicates found.")
        return

    os.makedirs(output_folder, exist_ok=True)
    report_path = os.path.join(output_folder, f"duplicates_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    
    moved_count = 0
    
    with open(report_path, "w", newline="") as csvfile:
        fieldnames = ["original_file", "duplicate_moved", "destination_path", "hash"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for file_hash, file_list in duplicates_dict.items():
            # Strategy: Keep the file with shortest path length as original
            # If lengths are same, sort alphabetically and pick first
            file_list.sort(key=lambda x: (len(x), x))
            original = file_list[0]
            duplicates = file_list[1:]

            for dup in duplicates:
                try:
                    # Create structure in output folder to avoid name collisions
                    # We'll use the hash as a folder name for simplicity or just flat copy?
                    # Let's recreate relative path structure inside output_folder to be safe against name collisions
                    # But actually file names might be same.
                    # Simple approach: output_folder/hash/filename
                    
                    dest_dir = os.path.join(output_folder, file_hash)
                    os.makedirs(dest_dir, exist_ok=True)
                    
                    filename = os.path.basename(dup)
                    dest_path = os.path.join(dest_dir, filename)
                    
                    # Handle if dest_path exists (e.g. two duplicates with same name)
                    if os.path.exists(dest_path):
                        base, ext = os.path.splitext(filename)
                        dest_path = os.path.join(dest_dir, f"{base}_dup{ext}")

                    shutil.move(dup, dest_path)
                    
                    writer.writerow({
                        "original_file": original,
                        "duplicate_moved": dup,
                        "destination_path": dest_path,
                        "hash": file_hash
                    })
                    moved_count += 1
                    print(f"Moved: {dup} -> {dest_path}")
                    
                except OSError as e:
                    print(f"Error moving {dup}: {e}")

    print(f"Scan complete. Found {len(duplicates_dict)} groups of duplicates.")
    print(f"Moved {moved_count} files to {output_folder}.")
    print(f"Report saved to {report_path}")
