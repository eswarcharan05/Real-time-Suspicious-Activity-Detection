#!/usr/bin/env python3
"""
Test script to verify installation and setup
Run this before running the main detector
"""

import sys

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    
    tests = {
        'opencv': False,
        'ultralytics': False,
        'numpy': False,
        'PIL': False
    }
    
    # Test OpenCV
    try:
        import cv2
        tests['opencv'] = True
        print(f"  ✅ OpenCV version: {cv2.__version__}")
    except ImportError:
        print("  ❌ OpenCV not found")
    
    # Test Ultralytics (YOLO)
    try:
        from ultralytics import YOLO
        tests['ultralytics'] = True
        print("  ✅ Ultralytics (YOLO) installed")
    except ImportError:
        print("  ❌ Ultralytics not found")
    
    # Test NumPy
    try:
        import numpy as np
        tests['numpy'] = True
        print(f"  ✅ NumPy version: {np.__version__}")
    except ImportError:
        print("  ❌ NumPy not found")
    
    # Test Pillow
    try:
        from PIL import Image
        tests['PIL'] = True
        print("  ✅ Pillow installed")
    except ImportError:
        print("  ❌ Pillow not found")
    
    return all(tests.values())

def test_camera():
    """Test if camera is accessible"""
    print("\nTesting camera access...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("  ❌ Cannot open camera (device 0)")
            print("     Try different camera index: 1, 2, etc.")
            return False
        
        ret, frame = cap.read()
        if not ret:
            print("  ❌ Cannot read from camera")
            cap.release()
            return False
        
        h, w = frame.shape[:2]
        print(f"  ✅ Camera working! Resolution: {w}x{h}")
        cap.release()
        return True
        
    except Exception as e:
        print(f"  ❌ Camera test failed: {e}")
        return False

def test_yolo_model():
    """Test if YOLO model can be loaded"""
    print("\nTesting YOLO model...")
    
    try:
        from ultralytics import YOLO
        
        print("  📦 Loading YOLOv8 model (this may take a minute on first run)...")
        model = YOLO('yolov8n.pt')
        
        print("  ✅ YOLO model loaded successfully!")
        print(f"     Model can detect {len(model.names)} different object classes")
        
        # Show some example classes
        examples = list(model.names.values())[:10]
        print(f"     Examples: {', '.join(examples)}...")
        
        return True
        
    except Exception as e:
        print(f"  ❌ YOLO model test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("Suspicious Object Detector - Installation Test")
    print("="*60)
    print()
    
    results = {
        'imports': test_imports(),
        'camera': test_camera(),
        'yolo': test_yolo_model()
    }
    
    print("\n" + "="*60)
    print("Test Results:")
    print("="*60)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {test_name.upper()}: {status}")
    
    print()
    
    if all(results.values()):
        print("🎉 All tests passed! You're ready to run the detector.")
        print("   Run: python suspicious_object_detector.py")
        return 0
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("   Run: ./install.sh to install dependencies")
        return 1

if __name__ == "__main__":
    sys.exit(main())
