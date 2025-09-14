#!/usr/bin/env python3
"""
Test script to verify all dependencies are working correctly
"""

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import speech_recognition as sr
        print("✓ speech_recognition imported successfully")
    except ImportError as e:
        print(f"✗ speech_recognition import failed: {e}")
        return False
    
    try:
        import pyttsx3
        print("✓ pyttsx3 imported successfully")
    except ImportError as e:
        print(f"✗ pyttsx3 import failed: {e}")
        return False
    
    try:
        import wikipedia
        print("✓ wikipedia imported successfully")
    except ImportError as e:
        print(f"✗ wikipedia import failed: {e}")
        return False
    
    # Test built-in modules
    try:
        import datetime, time, os, webbrowser, subprocess, ctypes, sys, random
        print("✓ All built-in modules imported successfully")
    except ImportError as e:
        print(f"✗ Built-in module import failed: {e}")
        return False
    
    return True

def test_text_to_speech():
    """Test text-to-speech functionality"""
    print("\nTesting text-to-speech...")
    try:
        import pyttsx3
        engine = pyttsx3.init('sapi5')
        voices = engine.getProperty('voices')
        if voices:
            print(f"✓ Text-to-speech engine initialized with {len(voices)} voices available")
            return True
        else:
            print("✗ No voices available for text-to-speech")
            return False
    except Exception as e:
        print(f"✗ Text-to-speech test failed: {e}")
        return False

def test_speech_recognition():
    """Test speech recognition setup"""
    print("\nTesting speech recognition...")
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✓ Speech recognition initialized")
        print(f"✓ Found {len(mic_list)} microphone(s)")
        for i, mic in enumerate(mic_list):
            print(f"  {i}: {mic}")
        return True
    except Exception as e:
        print(f"✗ Speech recognition test failed: {e}")
        return False

def test_wikipedia():
    """Test Wikipedia API"""
    print("\nTesting Wikipedia API...")
    try:
        import wikipedia
        # Test a simple search
        summary = wikipedia.summary("Python (programming language)", sentences=1)
        print("✓ Wikipedia API working correctly")
        print(f"✓ Test search result: {summary[:100]}...")
        return True
    except Exception as e:
        print(f"✗ Wikipedia test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("VOICE CHATBOT DEPENDENCY TEST")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_text_to_speech,
        test_speech_recognition,
        test_wikipedia
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("✓ All tests passed! Your chatbot should work correctly.")
        print("\nYou can now run the chatbot with:")
        print("C:/Users/surji/Desktop/Chat-Bot/.venv/Scripts/python.exe voice_chatbot.py")
    else:
        print("✗ Some tests failed. Please check the error messages above.")
        print("You may need to reinstall some dependencies.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
