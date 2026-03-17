from datasets import load_dataset
import os
from PIL import Image

def download_cord_fixed():
    # استخدام المسار الكامل لجهازك لضمان عدم الضياع
    target_path = "/Users/jawaher/DocFusion_Project1/DocFusion_Project/data/raw/cord"
    os.makedirs(target_path, exist_ok=True)
    
    print(f"🌐 الاتصال بـ Hugging Face... الحفظ في: {target_path}")
    
    # تحميل نسخة الـ Validation (خفيفة وسريعة)
    dataset = load_dataset("naver-clova-ix/cord-v2", split='validation', streaming=True)
    
    count = 0
    for item in dataset:
        if count >= 10: break 
        
        try:
            image = item['image']
            image_name = f"cord_sample_{count}.png"
            full_save_path = os.path.join(target_path, image_name)
            
            # الحفظ الفعلي
            image.save(full_save_path)
            
            if os.path.exists(full_save_path):
                print(f"✅ تم التأكد من وجود الملف: {image_name}")
            
            count += 1
        except Exception as e:
            print(f"❌ خطأ: {e}")
            
    print(f"\n🏁 انتهى! اذهبي الآن للمجلد وتأكدي.")

if __name__ == "__main__":
    download_cord_fixed()