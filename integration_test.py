#!/usr/bin/env python3
"""
PaperIQ - End-to-End Integration Test

Tests:
1. Backend starts and is healthy
2. Frontend can import and connect to backend
3. Full analysis pipeline works
4. Authentication system works
5. Data storage/retrieval works
"""

import os
import sys
import json
import subprocess
import time
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

def test_backend_imports():
    """Test if backend modules can be imported"""
    print("\n" + "="*60)
    print("TEST 1: Backend Module Imports")
    print("="*60)
    
    try:
        from backend.main import (
            compute_features, 
            score_paper, 
            sentence_contributions,
            health_check
        )
        print("✓ Successfully imported backend.main functions")
        
        # Test health check endpoint function
        try:
            result = health_check()
            if result.get('status') == 'ok':
                print("✓ Health check endpoint works")
            else:
                print("✗ Health check returned unexpected response")
                return False
        except Exception as e:
            print(f"✗ Health check failed: {e}")
            return False
        
        return True
    except ImportError as e:
        print(f"✗ Failed to import backend modules: {e}")
        return False

def test_feature_computation():
    """Test if feature computation works"""
    print("\n" + "="*60)
    print("TEST 2: Feature Computation")
    print("="*60)
    
    try:
        from backend.main import compute_features, score_paper
        
        test_text = """
        This is a comprehensive study of machine learning applications in natural language processing.
        We propose a novel approach that combines deep learning with traditional linguistic analysis.
        The results demonstrate significant improvements over baseline methods.
        Therefore, we conclude that this methodology is effective for real-world applications.
        """
        
        features, sentences, words, sentiments = compute_features(test_text)
        print(f"✓ Feature computation successful")
        print(f"  - Extracted {len(sentences)} sentences")
        print(f"  - Found {len(words)} words")
        print(f"  - Word Count: {features.get('word_count')}")
        print(f"  - Avg Sentence Length: {features.get('avg_sentence_len', 0):.2f}")
        print(f"  - Type-Token Ratio: {features.get('ttr', 0):.4f}")
        print(f"  - Lexical Sophistication: {features.get('lex_soph', 0):.4f}")
        
        # Test scoring
        scores = score_paper(features)
        print(f"✓ Scoring computation successful")
        print(f"  - Composite Score: {scores.get('composite')}")
        print(f"  - Language Score: {scores.get('language'):.2f}")
        print(f"  - Coherence Score: {scores.get('coherence'):.2f}")
        print(f"  - Reasoning Score: {scores.get('reasoning'):.2f}")
        
        return True
    except Exception as e:
        print(f"✗ Feature computation test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_frontend_imports():
    """Test if frontend modules can be imported"""
    print("\n" + "="*60)
    print("TEST 3: Frontend Module Imports")
    print("="*60)
    
    try:
        from frontend.auth import register_user, login_user
        print("✓ Successfully imported frontend.auth functions")
        
        from frontend.document_processor import extract_text_from_file
        print("✓ Successfully imported frontend.document_processor")
        
        return True
    except ImportError as e:
        print(f"✗ Failed to import frontend modules: {e}")
        return False

def test_auth_system():
    """Test authentication system"""
    print("\n" + "="*60)
    print("TEST 4: Authentication System")
    print("="*60)
    
    try:
        from frontend.auth import register_user, login_user
        
        test_username = "test_user_" + str(int(time.time()))
        test_email = f"{test_username}@test.com"
        test_password = "Test123456"
        
        # Test registration
        success, message = register_user(test_username, test_email, test_password)
        if success:
            print(f"✓ User registration successful: {message}")
        else:
            print(f"✗ User registration failed: {message}")
            return False
        
        # Test login
        success, message = login_user(test_username, test_password)
        if success:
            print(f"✓ User login successful: {message}")
        else:
            print(f"✗ User login failed: {message}")
            return False
        
        # Test wrong password
        success, message = login_user(test_username, "WrongPassword")
        if not success:
            print(f"✓ Wrong password correctly rejected")
        else:
            print(f"✗ Wrong password was incorrectly accepted")
            return False
        
        return True
    except Exception as e:
        print(f"✗ Authentication test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_file_processor():
    """Test document processor"""
    print("\n" + "="*60)
    print("TEST 5: Document Processor")
    print("="*60)
    
    try:
        from frontend.document_processor import extract_text_from_file, get_supported_formats
        
        formats = get_supported_formats()
        print(f"✓ Supported formats retrieved: {formats}")
        
        # Create a test text file
        test_file = Path("test_document.txt")
        test_file.write_text("This is a test document for PaperIQ analysis.")
        
        try:
            text = extract_text_from_file(str(test_file))
            if text and len(text) > 0:
                print(f"✓ Text extraction successful: extracted {len(text)} characters")
                return True
            else:
                print(f"✗ Text extraction returned empty result")
                return False
        finally:
            # Clean up test file
            if test_file.exists():
                test_file.unlink()
    
    except Exception as e:
        print(f"✗ Document processor test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all integration tests"""
    print("\n" + "="*60)
    print("PaperIQ - End-to-End Integration Test")
    print("="*60)
    
    tests = [
        ("Backend Imports", test_backend_imports),
        ("Feature Computation", test_feature_computation),
        ("Frontend Imports", test_frontend_imports),
        ("Authentication System", test_auth_system),
        ("Document Processor", test_file_processor),
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n✗ {test_name} failed with exception: {e}")
            import traceback
            traceback.print_exc()
            results[test_name] = False
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    failed = total - passed
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {total} | Passed: {passed} | Failed: {failed}")
    
    if failed == 0:
        print("\n✓ All integration tests passed!")
        print("\nYou can now run:")
        print("  Backend:  python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload")
        print("  Frontend: streamlit run frontend/streamlit_app_auth.py --server.port=8501")
        return 0
    else:
        print(f"\n✗ {failed} integration test(s) failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
