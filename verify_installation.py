"""
Installation Verification Script
Student: Akbar Ali

Run this script to verify all dependencies are installed correctly.
"""

import sys

def check_installation():
    """Check if all required packages are installed"""
    
    print("="*60)
    print("INSTALLATION VERIFICATION")
    print("Student: Akbar Ali")
    print("="*60)
    print()
    
    required_packages = {
        'cv2': 'opencv-python',
        'ultralytics': 'ultralytics',
        'numpy': 'numpy',
        'pandas': 'pandas',
        'tabulate': 'tabulate'
    }
    
    all_installed = True
    
    for module_name, package_name in required_packages.items():
        try:
            __import__(module_name)
            print(f"✅ {package_name:20s} - Installed")
        except ImportError:
            print(f"❌ {package_name:20s} - NOT INSTALLED")
            print(f"   Install with: pip install {package_name}")
            all_installed = False
    
    print()
    print("="*60)
    
    if all_installed:
        print("✅ ALL PACKAGES INSTALLED SUCCESSFULLY!")
        print()
        print("You can now run:")
        print("  python object_detection_tracking.py")
        print()
        
        # Test YOLO model download
        print("Testing YOLO model download...")
        try:
            from ultralytics import YOLO
            model = YOLO('yolov8n.pt')
            print("✅ YOLO model downloaded successfully!")
        except Exception as e:
            print(f"⚠️  YOLO model download failed: {e}")
            print("   Don't worry, it will download when you run the program.")
        
    else:
        print("❌ SOME PACKAGES ARE MISSING")
        print()
        print("Install all at once with:")
        print("  pip install -r requirements.txt")
        print()
        print("Or install individually:")
        for module_name, package_name in required_packages.items():
            print(f"  pip install {package_name}")
    
    print("="*60)
    print()
    
    # Check webcam
    print("Checking webcam availability...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                h, w = frame.shape[:2]
                print(f"✅ Webcam detected: {w}x{h}")
                cap.release()
            else:
                print("⚠️  Webcam opened but cannot read frames")
        else:
            print("⚠️  Cannot open webcam (index 0)")
            print("   Try different index in the code: cv2.VideoCapture(1)")
    except Exception as e:
        print(f"❌ Webcam check failed: {e}")
    
    print("="*60)
    print()
    
    if all_installed:
        print("🚀 READY TO START!")
        print()
        print("Next steps:")
        print("1. Run: python object_detection_tracking.py")
        print("2. Choose an option from the menu")
        print("3. Press 'q' to quit, 's' to save screenshot")
    else:
        print("⚠️  PLEASE INSTALL MISSING PACKAGES FIRST")
    
    print()
    print("="*60)

if __name__ == "__main__":
    check_installation()
