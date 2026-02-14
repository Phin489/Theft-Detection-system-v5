"""
The Eye - System Test Script
Run this to verify all components are working correctly
"""

import sys
import importlib

def test_imports():
    """Test if all required packages are installed"""
    print("=" * 50)
    print("Testing Package Imports...")
    print("=" * 50)
    
    packages = {
        'streamlit': 'Streamlit',
        'cv2': 'OpenCV',
        'ultralytics': 'Ultralytics YOLOv11',
        'twilio': 'Twilio (WhatsApp)',
        'numpy': 'NumPy',
        'PIL': 'Pillow',
    }
    
    failed = []
    
    for package, name in packages.items():
        try:
            importlib.import_module(package)
            print(f"✅ {name} - OK")
        except ImportError as e:
            print(f"❌ {name} - MISSING")
            print(f"   Error: {str(e)}")
            failed.append(name)
    
    print()
    return len(failed) == 0

def test_detector():
    """Test YOLOv11 detector initialization"""
    print("=" * 50)
    print("Testing YOLOv11 Detector...")
    print("=" * 50)
    
    try:
        from detection import TheftDetector
        print("✅ Detection module imported")
        
        print("Loading YOLOv11 model (this may take a minute)...")
        detector = TheftDetector()
        print("✅ Detector initialized successfully")
        
        return True
    except Exception as e:
        print(f"❌ Detector initialization failed: {str(e)}")
        return False

def test_whatsapp():
    """Test WhatsApp service"""
    print("=" * 50)
    print("Testing WhatsApp Service...")
    print("=" * 50)
    
    try:
        from whatsapp_service import WhatsAppNotifier
        print("✅ WhatsApp module imported")
        
        notifier = WhatsAppNotifier()
        if notifier.initialized:
            print("✅ WhatsApp service initialized (credentials found)")
        else:
            print("⚠️ WhatsApp service not initialized (no credentials)")
            print("   This is OK if you haven't set up Twilio yet")
        
        return True
    except Exception as e:
        print(f"❌ WhatsApp service test failed: {str(e)}")
        return False

def test_camera():
    """Test camera access"""
    print("=" * 50)
    print("Testing Camera Access...")
    print("=" * 50)
    
    try:
        import cv2
        
        # Try to open default camera
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✅ Camera (0) accessible and working")
                cap.release()
                return True
            else:
                print("⚠️ Camera (0) opened but cannot read frames")
                cap.release()
                return False
        else:
            print("⚠️ Camera (0) not accessible")
            print("   Try camera (1) or check camera permissions")
            return False
            
    except Exception as e:
        print(f"❌ Camera test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n" + "=" * 50)
    print("THE EYE - SYSTEM TEST")
    print("=" * 50 + "\n")
    
    results = {
        'Imports': test_imports(),
        'Detector': test_detector(),
        'WhatsApp': test_whatsapp(),
        'Camera': test_camera(),
    }
    
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print()
    
    if all_passed:
        print("🎉 All tests passed! System is ready.")
        print("\nNext step: Run 'streamlit run Home.py'")
    else:
        print("⚠️ Some tests failed. Please fix issues before proceeding.")
        print("\nCommon fixes:")
        print("- Run: pip install -r requirements.txt")
        print("- Check camera permissions")
        print("- Verify Twilio credentials (optional)")
    
    print()

if __name__ == "__main__":
    main()
