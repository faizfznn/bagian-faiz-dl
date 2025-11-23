import os
import shutil
import random
from tqdm import tqdm

source_folder = "256_ObjectCategories" 
destination_folder = "caltech256_ready"
split_ratio = 0.8  # 80% Train, 20% Val

def split_dataset():
    if not os.path.exists(source_folder):
        print(f"Error: Folder sumber '{source_folder}' tidak ditemukan.")
        return

    train_dir = os.path.join(destination_folder, "train")
    val_dir = os.path.join(destination_folder, "val")
    os.makedirs(train_dir, exist_ok=True)
    os.makedirs(val_dir, exist_ok=True)

    categories = [d for d in os.listdir(source_folder) if os.path.isdir(os.path.join(source_folder, d))]
    print(f"Ditemukan {len(categories)} kategori. Memulai proses pembagian...")

    for category in tqdm(categories):
        src_category_path = os.path.join(source_folder, category)
        
        images = [f for f in os.listdir(src_category_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        random.shuffle(images)

        split_point = int(len(images) * split_ratio)
        train_images = images[:split_point]
        val_images = images[split_point:]

        os.makedirs(os.path.join(train_dir, category), exist_ok=True)
        os.makedirs(os.path.join(val_dir, category), exist_ok=True)

        for img in train_images:
            shutil.copy2(os.path.join(src_category_path, img), os.path.join(train_dir, category, img))
            
        for img in val_images:
            shutil.copy2(os.path.join(src_category_path, img), os.path.join(val_dir, category, img))

    print(f"\nSelesai! Dataset siap digunakan di folder: {destination_folder}")

if __name__ == "__main__":
    split_dataset()