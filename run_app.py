import sys
import os

# Add src to python path so we can import photo_dup
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from photo_dup import main

if __name__ == "__main__":
    main()
