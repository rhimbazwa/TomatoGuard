"""
Check Training Status and Auto-Replace Model When Done
"""

import os
import time
import json
from datetime import datetime

print("="*70)
print("🔍 TRAINING STATUS CHECKER")
print("="*70)

# Check if training is complete
def check_training_complete():
    # Check if new model files exist
    new_model_exists = os.path.exists('best_tomato_model_NEW.h5')
    new_metadata_exists = os.path.exists('model_metadata_NEW.json')
    training_log_exists = os.path.exists('training_log.csv')
    
    if not new_model_exists:
        return False, "Training not started or model not saved yet"
    
    if not new_metadata_exists:
        return False, "Training in progress (metadata not saved)"
    
    # Check if metadata has final results
    try:
        with open('model_metadata_NEW.json', 'r') as f:
            metadata = json.load(f)
        
        if 'final_val_accuracy' in metadata:
            return True, metadata
        else:
            return False, "Training in progress"
    except:
        return False, "Training in progress (metadata incomplete)"

# Check status
is_complete, result = check_training_complete()

if is_complete:
    print("\n✅ TRAINING COMPLETE!")
    print("="*70)
    print(f"📊 Results:")
    print(f"   Epochs Trained: {result['epochs_trained']}")
    print(f"   Training Accuracy: {result['final_train_accuracy']*100:.2f}%")
    print(f"   Validation Accuracy: {result['final_val_accuracy']*100:.2f}%")
    print(f"   Best Validation Accuracy: {result['best_val_accuracy']*100:.2f}%")
    print(f"   Training Date: {result['training_date']}")
    
    overfit_gap = (result['final_train_accuracy'] - result['final_val_accuracy']) * 100
    print(f"   Overfitting Gap: {overfit_gap:.2f}%", end="")
    if overfit_gap < 10:
        print(" ✅ Excellent!")
    elif overfit_gap < 15:
        print(" ✅ Good!")
    else:
        print(" ⚠️  Acceptable")
    
    print("\n" + "="*70)
    print("🔄 REPLACING OLD MODEL WITH NEW MODEL")
    print("="*70)
    
    # Backup old model
    if os.path.exists('best_tomato_model.h5'):
        backup_name = f'best_tomato_model_OLD_{datetime.now().strftime("%Y%m%d_%H%M%S")}.h5'
        os.rename('best_tomato_model.h5', backup_name)
        print(f"✅ Old model backed up as: {backup_name}")
    
    if os.path.exists('model_metadata.json'):
        backup_name = f'model_metadata_OLD_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        os.rename('model_metadata.json', backup_name)
        print(f"✅ Old metadata backed up as: {backup_name}")
    
    # Copy new model
    import shutil
    shutil.copy('best_tomato_model_NEW.h5', 'best_tomato_model.h5')
    print("✅ New model copied to: best_tomato_model.h5")
    
    shutil.copy('model_metadata_NEW.json', 'model_metadata.json')
    print("✅ New metadata copied to: model_metadata.json")
    
    print("\n" + "="*70)
    print("🎉 MODEL REPLACEMENT COMPLETE!")
    print("="*70)
    print("\n📝 Next Steps:")
    print("1. Restart your backend server:")
    print("   python backend_app.py")
    print("\n2. Test with downloaded tomato images!")
    print("\n3. The new model should now accept all tomato images")
    print("   and reject non-tomato plants correctly.")
    print("="*70)
    
else:
    print(f"\n⏳ Training Status: {result}")
    print("\n📊 Current Files:")
    print(f"   best_tomato_model_NEW.h5: {'✅ Exists' if os.path.exists('best_tomato_model_NEW.h5') else '❌ Not found'}")
    print(f"   model_metadata_NEW.json: {'✅ Exists' if os.path.exists('model_metadata_NEW.json') else '❌ Not found'}")
    print(f"   training_log.csv: {'✅ Exists' if os.path.exists('training_log.csv') else '❌ Not found'}")
    
    # Try to read training log to show progress
    if os.path.exists('training_log.csv'):
        try:
            with open('training_log.csv', 'r') as f:
                lines = f.readlines()
            
            if len(lines) > 1:
                last_line = lines[-1].strip().split(',')
                epoch = len(lines) - 1
                print(f"\n📈 Latest Progress (Epoch {epoch}):")
                headers = lines[0].strip().split(',')
                for i, header in enumerate(headers):
                    if i < len(last_line):
                        print(f"   {header}: {last_line[i]}")
        except:
            pass
    
    print("\n⏱️  Estimated Time Remaining:")
    print("   Training typically takes 2-4 hours on CPU")
    print("   or 30-60 minutes on GPU")
    print("\n💡 Tip: Run this script again later to check status")
    print("   python check_training_status.py")
