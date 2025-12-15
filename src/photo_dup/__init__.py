import argparse
import sys
from .scanner import scan_for_duplicates
from .manager import process_duplicates

def main() -> None:
    parser = argparse.ArgumentParser(description="Scan for and move duplicate photos.")
    parser.add_argument("directory", nargs="?", help="Directory to scan for photos")
    parser.add_argument("--output", "-o", help="Folder to move duplicates to")
    parser.add_argument("--gui", action="store_true", help="Launch the GUI")
    
    args = parser.parse_args()
    
    if args.gui:
        from .gui import run_gui
        run_gui()
        return

    if not args.directory or not args.output:
        parser.error("directory and --output are required unless --gui is specified.")
    
    scan_dir = args.directory
    output_dir = args.output
    
    print(f"Scanning {scan_dir} for duplicates...")
    try:
        duplicates = scan_for_duplicates(scan_dir)
        process_duplicates(duplicates, output_dir)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)
