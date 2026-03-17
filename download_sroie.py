import zipfile
import os
import shutil
import glob

def organize_sroie_smart():
    # 1. Setup paths using absolute paths for MacBook
    base_path = "/Users/jawaher/DocFusion_Project1/DocFusion_Project"
    target_dir = os.path.join(base_path, "data/raw/sroie")
    downloads_dir = os.path.expanduser("~/Downloads")
    
    # 2. Look for any zip file related to sroie or archive in Downloads
    zip_files = glob.glob(os.path.join(downloads_dir, "*sroie*.zip")) + \
                glob.glob(os.path.join(downloads_dir, "archive*.zip"))
    
    if not zip_files:
        print(" [ERROR] No matching ZIP file found in Downloads.")
        print(" Please ensure you downloaded the dataset from Kaggle.")
        return

    # Use the first match found
    zip_path = zip_files[0]
    print(f" [INFO] Found dataset at: {zip_path}")

    # 3. Create target directory
    os.makedirs(target_dir, exist_ok=True)
    temp_extract = os.path.join(base_path, "temp_sroie_extract")

    # 4. Extraction Process
    print(" [PROCESS] Extracting files... Please wait.")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(temp_extract)

    # 5. Move Images to Project Folder
    image_count = 0
    for root, dirs, files in os.walk(temp_extract):
        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                if image_count >= 50: break # Limit for initial testing
                source = os.path.join(root, file)
                destination = os.path.join(target_dir, file)
                shutil.copy(source, destination)
                image_count += 1

    # 6. Cleanup temporary folder
    shutil.rmtree(temp_extract)
    print(f" [SUCCESS] Organized {image_count} images into {target_dir}")

if __name__ == "__main__":
    organize_sroie_smart()