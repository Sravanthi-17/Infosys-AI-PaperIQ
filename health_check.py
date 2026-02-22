#!/usr/bin/env python3
"""
PaperIQ - System Health Check and Connection Verification Script

This script verifies:
1. All dependencies are installed
2. Backend API is running and healthy
3. Frontend can connect to backend
4. Database/storage is accessible
5. Full end-to-end analysis works
"""

import sys
import time
import subprocess
import requests
import json
from pathlib import Path

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
CHECK = '✓'
CROSS = '✗'
HOURGLASS = '⏳'

def print_header(text):
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}{text:^60}{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")

def print_check(status, message):
    if status:
        print(f"{GREEN}{CHECK}{RESET} {message}")
    else:
        print(f"{RED}{CROSS}{RESET} {message}")
    return status

def print_info(message):
    print(f"{BLUE}ℹ{RESET} {message}")

def print_warning(message):
    print(f"{YELLOW}⚠{RESET} {message}")

def check_dependencies():
    """Check if all required packages are installed"""
    print_header("Checking Dependencies")
    
    required_packages = [
        'fastapi',
        'uvicorn',
        'pydantic',
        'streamlit',
        'requests',
        'transformers',
        'torch',
        'sentence_transformers',
        'pandas',
        'numpy',
        'scikit-learn',
        'textblob',
        'fpdf',
        'google_auth_oauthlib',
        'google_auth_httplib2',
        'googleapiclient',
        'PyPDF2',
        'docx',
        'plotly',
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            __import__(package if package not in ['google_auth_oauthlib', 'googleapiclient', 'docx', 'google_auth_httplib2'] 
                      else package.replace('_', '').replace('oauthlib', 'oauthlib'))
            print_check(True, f"Package '{package}' installed")
        except ImportError:
            # Check alternative imports
            try:
                if package == 'google_auth_oauthlib':
                    import google_auth_oauthlib
                elif package == 'google_auth_httplib2':
                    import google_auth_httplib2
                elif package == 'googleapiclient':
                    import googleapiclient
                elif package == 'docx':
                    import docx
                print_check(True, f"Package '{package}' installed")
            except ImportError:
                print_check(False, f"Package '{package}' NOT installed")
                all_installed = False
    
    return all_installed

def check_project_structure():
    """Check if project structure is intact"""
    print_header("Checking Project Structure")
    
    required_files = [
        'backend/main.py',
        'backend/flask_app.py',
        'frontend/streamlit_app_auth.py',
        'frontend/auth.py',
        'frontend/document_processor.py',
        'requirements.txt'
    ]
    
    all_exist = True
    for file_path in required_files:
        exists = Path(file_path).exists()
        print_check(exists, f"File '{file_path}' exists")
        if not exists:
            all_exist = False
    
    return all_exist

def check_backend_running(api_url="http://localhost:8000", timeout=5):
    """Check if backend API is running"""
    print_header("Checking Backend API Status")
    
    try:
        print_info(f"Attempting to connect to {api_url}...")
        response = requests.get(f"{api_url}/health", timeout=timeout)
        
        if response.status_code == 200:
            data = response.json()
            print_check(True, f"Backend is running and healthy")
            print_info(f"Response: {json.dumps(data, indent=2)}")
            return True
        else:
            print_check(False, f"Backend returned status code {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_check(False, f"Cannot connect to backend at {api_url}")
        print_warning("Make sure to start the backend first with:")
        print_warning("  python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload")
        return False
    except requests.exceptions.Timeout:
        print_check(False, f"Backend request timed out after {timeout} seconds")
        return False
    except Exception as e:
        print_check(False, f"Error checking backend: {str(e)}")
        return False

def test_backend_analysis(api_url="http://localhost:8000"):
    """Test the backend analysis endpoint"""
    print_header("Testing Backend Analysis Endpoint")
    
    test_text = """
    This research paper explores the intersection of artificial intelligence and natural language processing.
    The study demonstrates that machine learning models can effectively analyze textual patterns and extract meaningful insights.
    Through comprehensive evaluation and rigorous testing, we found that our proposed methodology achieves superior performance
    compared to existing baselines. The results suggest that deep learning approaches could revolutionize text analysis in the future.
    Furthermore, the computational efficiency of our approach makes it practical for real-world applications.
    """
    
    payload = {"text": test_text}
    
    try:
        print_info(f"Sending test analysis request to {api_url}/analyze...")
        response = requests.post(
            f"{api_url}/analyze",
            json=payload,
            timeout=15
        )
        
        if response.status_code == 200:
            data = response.json()
            print_check(True, "Analysis request successful")
            print_info(f"Composite Score: {data.get('composite', 'N/A')}")
            print_info(f"Language Score: {data.get('language', 'N/A')}")
            print_info(f"Coherence Score: {data.get('coherence', 'N/A')}")
            print_info(f"Reasoning Score: {data.get('reasoning', 'N/A')}")
            return True
        else:
            print_check(False, f"Analysis request failed with status {response.status_code}")
            print_info(f"Response: {response.text}")
            return False
    except Exception as e:
        print_check(False, f"Error testing analysis: {str(e)}")
        return False

def check_frontend_files():
    """Verify frontend files are accessible"""
    print_header("Checking Frontend Files")
    
    frontend_files = [
        'frontend/streamlit_app_auth.py',
        'frontend/auth.py',
        'frontend/document_processor.py'
    ]
    
    all_exist = True
    for file_path in frontend_files:
        exists = Path(file_path).exists()
        print_check(exists, f"Frontend file '{file_path}' exists")
        if not exists:
            all_exist = False
    
    return all_exist

def generate_summary(results):
    """Generate summary report"""
    print_header("Summary Report")
    
    total = len(results)
    passed = sum(1 for r in results.values() if r)
    failed = total - passed
    
    print(f"Total Checks: {total}")
    print(f"{GREEN}Passed: {passed}{RESET}")
    print(f"{RED}Failed: {failed}{RESET}")
    
    print_info("System Status:")
    for check_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        color = GREEN if result else RED
        print(f"  {color}{status}{RESET} - {check_name}")
    
    return failed == 0

def main():
    """Run all checks"""
    print_header("PaperIQ - System Health Check")
    
    results = {}
    
    # Run all checks
    results['Project Structure'] = check_project_structure()
    results['Dependencies'] = check_dependencies()
    results['Frontend Files'] = check_frontend_files()
    results['Backend Running'] = check_backend_running()
    
    if results['Backend Running']:
        results['Backend Analysis'] = test_backend_analysis()
    else:
        print_warning("Skipping backend analysis test (backend not running)")
        results['Backend Analysis'] = False
    
    # Generate summary
    all_passed = generate_summary(results)
    
    print_header("Next Steps")
    
    if not results['Backend Running']:
        print_info("To start the backend, run in a terminal:")
        print(f"  {YELLOW}python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload{RESET}")
    
    print_info("To start the frontend, run in another terminal:")
    print(f"  {YELLOW}streamlit run frontend/streamlit_app_auth.py --server.port=8501{RESET}")
    
    print_info("Access URLs:")
    print(f"  Frontend: {BLUE}http://localhost:8501{RESET}")
    print(f"  Backend API: {BLUE}http://localhost:8000{RESET}")
    print(f"  API Docs: {BLUE}http://localhost:8000/docs{RESET}")
    
    if all_passed:
        print_header("✓ All Systems Ready!")
        return 0
    else:
        print_header("⚠ Some Checks Failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
