import os
import shutil
import random
from tqdm import tqdm

def split_yolo_dataset(source_img_path, source_label_path, output_base_path, train_ratio=0.8):
    
    img_extensions = ('.jpg', '.jpeg', '.png', '.bmp')
    
    images = [f for f in os.listdir(source_img_path) if f.lower().endswith(img_extensions)]
    random.shuffle(images)
    
    split_idx = int(len(images) * train_ratio)
    train_images = images[:split_idx]
    val_images = images[split_idx:]
    
    dirs = [
        'images/train', 'images/val',
        'labels/train', 'labels/val'
    ]
    
    for d in dirs:
        os.makedirs(os.path.join(output_base_path, d), exist_ok=True)
        
    def copy_files(file_list, split_type):
        print(f"Kopiowanie plików dla: {split_type}...")
        for img_name in tqdm(file_list):

            src_img = os.path.join(source_img_path, img_name)
            dst_img = os.path.join(output_base_path, 'images', split_type, img_name)
            
            label_name = os.path.splitext(img_name)[0] + '.txt'
            src_label = os.path.join(source_label_path, label_name)
            dst_label = os.path.join(output_base_path, 'labels', split_type, label_name)
            
            shutil.copy2(src_img, dst_img)
            
            if os.path.exists(src_label):
                shutil.copy2(src_label, dst_label)
            else:
                print(f"Ostrzeżenie: Brak etykiety dla {img_name}")

    copy_files(train_images, 'train')
    copy_files(val_images, 'val')
    
    print("\nPodział zakończony sukcesem!")
    print(f"Trening: {len(train_images)} obrazów")
    print(f"Walidacja: {len(val_images)} obrazów")

source_images = 'datasets/dasmehdixtr/drone-dataset-uav/versions/4/drone_dataset_yolo/dataset_txt/'
source_labels = source_images
target_folder = 'datasets/final'

split_yolo_dataset(source_images, source_labels, target_folder)