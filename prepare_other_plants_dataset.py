"""
Helper Script: Prepare Other_Plants Dataset
Helps organize and verify your collected images
"""

import os
import shutil
from pathlib import Path

def create_folders():
    """Create Other_Plants folders"""
    train_path = Path("Dataset/train/Other_Plants")
    val_path = Path("Dataset/val/Other_Plants")
    
    train_path.mkdir(parents=True, exist_ok=True)
    val_path.mkdir(parents=True, exist_ok=True)
    
    print("✅ Folders created:")
    print(f"   {train_path}")
    print(f"   {val_path}")

def count_images():
    """Count images in Other_Plants folders"""
    train_path = Path("Dataset/train/Other_Plants")
    val_path = Path("Dataset/val/Other_Plants")
    
    if not train_path.exists() or not val_path.exists():
        print("❌ Folders don't exist. Run create_folders() first.")
        return
    
    train_count = len(list(train_path.glob("*.jpg"))) + len(list(train_path.glob("*.png"))) + len(list(train_path.glob("*.jpeg")))
    val_count = len(list(val_path.glob("*.jpg"))) + len(list(val_path.glob("*.png"))) + len(list(val_path.glob("*.jpeg")))
    
    print("\n📊 Image Count:")
    print(f"   Training: {train_count} images")
    print(f"   Validation: {val_count} images")
    print(f"   Total: {train_count + val_count} images")
    
    if train_count < 50:
        print("\n⚠️  Warning: Need at least 50 training images")
        print(f"   Collect {50 - train_count} more images")
    elif train_count < 100:
        print("\n⚠️  Recommended: Collect more images for better accuracy")
        print(f"   Current: {train_count}, Recommended: 100+")
    else:
        print("\n✅ Good! You have enough images to start training")
    
    if val_count < 10:
        print(f"\n⚠️  Warning: Need at least 10 validation images")
        print(f"   Add {10 - val_count} more images to val folder")
    
    return train_count, val_count

def split_images(source_folder, train_ratio=0.8):
    """
    Split images from a source folder into train/val
    
    Args:
        source_folder: Path to folder with all images
        train_ratio: Percentage for training (default 80%)
    """
    source_path = Path(source_folder)
    
    if not source_path.exists():
        print(f"❌ Source folder not found: {source_folder}")
        return
    
    # Get all images
    images = list(source_path.glob("*.jpg")) + list(source_path.glob("*.png")) + list(source_path.glob("*.jpeg"))
    
    if len(images) == 0:
        print(f"❌ No images found in {source_folder}")
        return
    
    print(f"\n📁 Found {len(images)} images in {source_folder}")
    
    # Calculate split
    train_count = int(len(images) * train_ratio)
    
    # Create destination folders
    train_path = Path("Dataset/train/Other_Plants")
    val_path = Path("Dataset/val/Other_Plants")
    train_path.mkdir(parents=True, exist_ok=True)
    val_path.mkdir(parents=True, exist_ok=True)
    
    # Copy images
    print(f"\n📋 Splitting images:")
    print(f"   Training: {train_count} images")
    print(f"   Validation: {len(images) - train_count} images")
    
    for i, img in enumerate(images):
        if i < train_count:
            dest = train_path / img.name
        else:
            dest = val_path / img.name
        
        shutil.copy2(img, dest)
    
    print("\n✅ Images split successfully!")
    count_images()

def verify_dataset():
    """Verify the complete dataset is ready for training"""
    print("="*70)
    print("🔍 DATASET VERIFICATION")
    print("="*70)
    
    # Check all class folders
    classes = [
        "Tomato___Bacterial_spot",
        "Tomato___Early_blight",
        "Tomato___Late_blight",
        "Tomato___Leaf_Mold",
        "Tomato___Septoria_leaf_spot",
        "Tomato___healthy",
        "Other_Plants"
    ]
    
    train_base = Path("Dataset/train")
    val_base = Path("Dataset/val")
    
    print("\n📊 Class Distribution:")
    print(f"{'Class':<35} {'Train':<10} {'Val':<10}")
    print("-" * 70)
    
    total_train = 0
    total_val = 0
    
    for cls in classes:
        train_path = train_base / cls
        val_path = val_base / cls
        
        if train_path.exists():
            train_count = len(list(train_path.glob("*.jpg"))) + len(list(train_path.glob("*.png"))) + len(list(train_path.glob("*.JPG")))
        else:
            train_count = 0
        
        if val_path.exists():
            val_count = len(list(val_path.glob("*.jpg"))) + len(list(val_path.glob("*.png"))) + len(list(val_path.glob("*.JPG")))
        else:
            val_count = 0
        
        total_train += train_count
        total_val += val_count
        
        status = "✅" if train_count > 0 and val_count > 0 else "❌"
        print(f"{status} {cls:<33} {train_count:<10} {val_count:<10}")
    
    print("-" * 70)
    print(f"{'TOTAL':<35} {total_train:<10} {total_val:<10}")
    
    # Recommendations
    print("\n📋 Recommendations:")
    
    if total_train < 100:
        print("❌ Very few training images. Need at least 100 per class.")
    elif total_train < 500:
        print("⚠️  Low training images. Recommended: 500+ per class.")
    else:
        print("✅ Good amount of training data!")
    
    # Check Other_Plants specifically
    other_train = len(list((train_base / "Other_Plants").glob("*.*"))) if (train_base / "Other_Plants").exists() else 0
    other_val = len(list((val_base / "Other_Plants").glob("*.*"))) if (val_base / "Other_Plants").exists() else 0
    
    print(f"\n🎯 Other_Plants Status:")
    if other_train == 0:
        print("❌ No Other_Plants training images!")
        print("   Collect at least 100 images of non-tomato things")
    elif other_train < 50:
        print(f"⚠️  Only {other_train} Other_Plants images")
        print(f"   Recommended: Add {100 - other_train} more images")
    else:
        print(f"✅ {other_train} Other_Plants training images")
    
    if other_val < 10:
        print(f"⚠️  Only {other_val} Other_Plants validation images")
        print(f"   Add at least {10 - other_val} more images")
    
    # Ready to train?
    print("\n" + "="*70)
    if other_train >= 50 and other_val >= 10:
        print("🎉 READY TO TRAIN!")
        print("   Run: python train_improved_model.py")
    else:
        print("⏳ NOT READY YET")
        print("   Collect more Other_Plants images first")
    print("="*70)

def show_menu():
    """Show interactive menu"""
    print("\n" + "="*70)
    print("🛠️  OTHER_PLANTS DATASET PREPARATION TOOL")
    print("="*70)
    print("\n1. Create folders (Dataset/train/Other_Plants, Dataset/val/Other_Plants)")
    print("2. Count images in Other_Plants folders")
    print("3. Split images from a source folder (80% train, 20% val)")
    print("4. Verify complete dataset (all classes)")
    print("5. Exit")
    print("\n" + "="*70)

if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            create_folders()
        
        elif choice == "2":
            count_images()
        
        elif choice == "3":
            source = input("\nEnter source folder path (with all images): ").strip()
            if source:
                split_images(source)
            else:
                print("❌ No folder specified")
        
        elif choice == "4":
            verify_dataset()
        
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        
        else:
            print("\n❌ Invalid choice. Please enter 1-5.")
        
        input("\nPress Enter to continue...")
