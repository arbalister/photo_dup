import os
import shutil

def create_test_data():
    base_dir = "test_data"
    if os.path.exists(base_dir):
        shutil.rmtree(base_dir)
    os.makedirs(base_dir)

    # Create original photos
    with open(os.path.join(base_dir, "photo1.jpg"), "w") as f:
        f.write("content of photo 1")
    with open(os.path.join(base_dir, "photo2.png"), "w") as f:
        f.write("content of photo 2")
    with open(os.path.join(base_dir, "unique.jpg"), "w") as f:
        f.write("content of unique photo")

    # Create subfolder
    sub_dir = os.path.join(base_dir, "vacation")
    os.makedirs(sub_dir)

    # Create duplicates
    # Exact copy of photo1 in subfolder
    shutil.copy(os.path.join(base_dir, "photo1.jpg"), os.path.join(sub_dir, "photo1_copy.jpg"))
    
    # Another copy of photo1
    shutil.copy(os.path.join(base_dir, "photo1.jpg"), os.path.join(base_dir, "photo1_dup.jpg"))

    # Copy of photo2
    shutil.copy(os.path.join(base_dir, "photo2.png"), os.path.join(sub_dir, "photo2.png"))

    print(f"Test data created in {base_dir}")

if __name__ == "__main__":
    create_test_data()
