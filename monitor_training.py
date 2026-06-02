"""
Automated Training Monitor - Checks every 5 minutes and notifies when complete
"""

import os
import time
import json
from datetime import datetime

def check_if_complete():
    """Check if training is complete"""
    try:
        # Check if metadata file exists with final results
        if os.path.exists('model_metadata_NEW.json'):
            with open('model_metadata_NEW.json', 'r') as f:
                metadata = json.load(f)
            
            if 'final_val_accuracy' in metadata:
                return True, metadata
        
        return False, None
    except:
        return False, None

def get_current_progress():
    """Get current training progress from log"""
    try:
        if os.path.exists('training_log.csv'):
            with open('training_log.csv', 'r') as f:
                lines = f.readlines()
            
            if len(lines) > 1:
                current_epoch = len(lines) - 1
                last_line = lines[-1].strip().split(',')
                
                # Parse values
                accuracy = float(last_line[1]) if len(last_line) > 1 else 0
                val_accuracy = float(last_line[5]) if len(last_line) > 5 else 0
                
                return current_epoch, accuracy, val_accuracy
        
        return 0, 0, 0
    except:
        return 0, 0, 0

print("="*70)
print("🔍 AUTOMATED TRAINING MONITOR")
print("="*70)
print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Checking every 5 minutes...")
print("Press Ctrl+C to stop monitoring")
print("="*70)

check_count = 0

try:
    while True:
        check_count += 1
        current_time = datetime.now().strftime('%H:%M:%S')
        
        # Check if complete
        is_complete, metadata = check_if_complete()
        
        if is_complete:
            print("\n" + "="*70)
            print("🎉 TRAINING COMPLETE!")
            print("="*70)
            print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"\n📊 Final Results:")
            print(f"   Epochs: {metadata['epochs_trained']}")
            print(f"   Training Accuracy: {metadata['final_train_accuracy']*100:.2f}%")
            print(f"   Validation Accuracy: {metadata['final_val_accuracy']*100:.2f}%")
            print(f"   Best Val Accuracy: {metadata['best_val_accuracy']*100:.2f}%")
            
            overfit_gap = (metadata['final_train_accuracy'] - metadata['final_val_accuracy']) * 100
            print(f"   Overfitting Gap: {overfit_gap:.2f}%")
            
            print("\n" + "="*70)
            print("📝 NEXT STEPS:")
            print("="*70)
            print("Run this command to replace the old model:")
            print("   python check_training_status.py")
            print("="*70)
            break
        
        # Show progress
        epoch, train_acc, val_acc = get_current_progress()
        
        if epoch > 0:
            progress_pct = (epoch / 50) * 100
            print(f"[{current_time}] Check #{check_count}: Epoch {epoch}/50 ({progress_pct:.1f}%) | "
                  f"Train: {train_acc*100:.1f}% | Val: {val_acc*100:.1f}%")
        else:
            print(f"[{current_time}] Check #{check_count}: Training in progress...")
        
        # Wait 5 minutes before next check
        time.sleep(300)  # 300 seconds = 5 minutes

except KeyboardInterrupt:
    print("\n\n⚠️  Monitoring stopped by user")
    print("Training is still running in the background")
    print("Run this script again to resume monitoring:")
    print("   python monitor_training.py")
