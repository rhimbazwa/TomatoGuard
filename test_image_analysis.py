"""
Test Image Analysis - Understand why non-tomato images are accepted
"""

from PIL import Image
import numpy as np
import sys

def analyze_image(image_path):
    """Analyze an image to understand its characteristics"""
    
    print("="*70)
    print(f"📊 ANALYZING IMAGE: {image_path}")
    print("="*70)
    
    try:
        img = Image.open(image_path)
        img_array = np.array(img.convert('RGB'))
        
        # Basic info
        print(f"\n📐 Image Dimensions: {img.width} x {img.height}")
        print(f"📦 Array Shape: {img_array.shape}")
        
        # Color analysis
        avg_red = np.mean(img_array[:, :, 0])
        avg_green = np.mean(img_array[:, :, 1])
        avg_blue = np.mean(img_array[:, :, 2])
        
        print(f"\n🎨 Average Colors:")
        print(f"   Red:   {avg_red:.2f}")
        print(f"   Green: {avg_green:.2f}")
        print(f"   Blue:  {avg_blue:.2f}")
        
        # Green dominance
        green_dominance = avg_green - max(avg_red, avg_blue)
        print(f"\n🌿 Green Dominance: {green_dominance:.2f}")
        
        # Color variation (std dev)
        color_std = np.std([avg_red, avg_green, avg_blue])
        print(f"🎨 Color Variation (std): {color_std:.2f}")
        
        # Green pixel percentage
        green_mask = (img_array[:, :, 1] > img_array[:, :, 0] + 10) & \
                     (img_array[:, :, 1] > img_array[:, :, 2] + 10)
        green_percentage = (np.sum(green_mask) / (img_array.shape[0] * img_array.shape[1])) * 100
        print(f"🌱 Green Pixels: {green_percentage:.2f}%")
        
        # Grayscale check
        is_grayscale = color_std < 15
        print(f"\n⚫ Grayscale/BW: {'Yes' if is_grayscale else 'No'}")
        
        # Decision
        print(f"\n🎯 REJECTION CRITERIA:")
        print(f"   Green dominance < -10 AND color_std < 15: {green_dominance < -10 and color_std < 15}")
        print(f"   Green percentage < 5%: {green_percentage < 5}")
        
        should_reject = (green_dominance < -10 and color_std < 15) or green_percentage < 5
        
        print(f"\n{'❌ SHOULD BE REJECTED' if should_reject else '✅ SHOULD BE ACCEPTED'}")
        
        # Recommendations
        if not should_reject and green_percentage < 20:
            print(f"\n⚠️  WARNING: Low green content but passed checks")
            print(f"   This image might still be incorrectly accepted")
        
        print("="*70)
        
    except Exception as e:
        print(f"❌ Error analyzing image: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_image_analysis.py <image_path>")
        print("\nExample:")
        print("  python test_image_analysis.py qr_code.png")
        print("  python test_image_analysis.py tomato_leaf.jpg")
    else:
        analyze_image(sys.argv[1])
