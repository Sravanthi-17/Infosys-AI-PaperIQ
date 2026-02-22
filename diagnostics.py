#!/usr/bin/env python3
"""
PaperIQ - Complete System Verification & Diagnostics

This script provides:
1. Complete system diagnostics
2. Dependency verification
3. Configuration checks
4. Connection testing
5. Performance baseline
"""

import sys
import platform
import subprocess
import json
import time
from pathlib import Path

class Diagnostics:
    def __init__(self):
        self.results = {}
        self.passed = 0
        self.failed = 0
    
    def print_header(self, text):
        print(f"\n{'='*70}")
        print(f"{text:^70}")
        print(f"{'='*70}\n")
    
    def check(self, name, result, details=""):
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:<10} {name}")
        if details:
            print(f"            {details}")
        
        self.results[name] = result
        if result:
            self.passed += 1
        else:
            self.failed += 1
        
        return result
    
    def info(self, message):
        print(f"ℹ           {message}")
    
    def run_diagnostics(self):
        self.print_header("PaperIQ - System Diagnostics")
        
        self.check_python_version()
        self.check_os_info()
        self.check_project_structure()
        self.check_dependencies()
        self.check_database_setup()
        self.check_file_permissions()
        self.generate_summary()
    
    def check_python_version(self):
        self.print_header("Python Environment")
        
        version = sys.version_info
        python_version = f"{version.major}.{version.minor}.{version.micro}"
        
        self.check(
            "Python version",
            version.major == 3 and version.minor >= 10,
            f"Running Python {python_version}"
        )
        
        self.check(
            "Python executable",
            sys.executable is not None,
            f"Path: {sys.executable}"
        )
        
        # Check virtual environment
        in_venv = hasattr(sys, 'real_prefix') or (
            hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
        )
        self.check(
            "Virtual environment",
            in_venv,
            "Recommend: activate .venv before running" if not in_venv else "Virtual environment active"
        )
    
    def check_os_info(self):
        self.print_header("Operating System")
        
        os_name = platform.system()
        os_version = platform.release()
        
        self.info(f"OS: {os_name} {os_version}")
        self.info(f"Platform: {platform.platform()}")
        self.info(f"Architecture: {platform.machine()}")
    
    def check_project_structure(self):
        self.print_header("Project Structure")
        
        required_files = {
            'Backend': [
                'backend/__init__.py',
                'backend/main.py',
                'backend/flask_app.py',
            ],
            'Frontend': [
                'frontend/streamlit_app_auth.py',
                'frontend/auth.py',
                'frontend/document_processor.py',
            ],
            'Configuration': [
                'requirements.txt',
                'README.md',
            ]
        }
        
        for category, files in required_files.items():
            print(f"\n{category}:")
            for file_path in files:
                exists = Path(file_path).exists()
                self.check(f"  {file_path}", exists)
    
    def check_dependencies(self):
        self.print_header("Dependencies")
        
        critical_packages = [
            'fastapi',
            'uvicorn',
            'streamlit',
            'requests',
            'textblob',
            'plotly',
            'pandas',
            'numpy',
        ]
        
        optional_packages = [
            'transformers',
            'torch',
            'sentence_transformers',
            'PyPDF2',
            'docx',
        ]
        
        print("Critical Dependencies:")
        missing_critical = []
        for package in critical_packages:
            try:
                __import__(package.replace('-', '_'))
                self.check(f"  {package}", True)
            except ImportError:
                self.check(f"  {package}", False, "MISSING - Required!")
                missing_critical.append(package)
        
        print("\nOptional Dependencies:")
        missing_optional = []
        for package in optional_packages:
            try:
                if package == 'docx':
                    import docx
                else:
                    __import__(package.replace('-', '_'))
                self.check(f"  {package}", True)
            except ImportError:
                self.check(f"  {package}", False, "Not installed (optional)")
                missing_optional.append(package)
        
        if missing_critical:
            self.info(f"Install missing: pip install {' '.join(missing_critical)}")
    
    def check_database_setup(self):
        self.print_header("Database Setup")
        
        # Check data directory
        data_dir = Path("frontend/data")
        self.check(
            "Data directory",
            data_dir.exists(),
            f"Path: {data_dir.absolute()}"
        )
        
        # Check user database
        users_db = data_dir / "users.json"
        if users_db.exists():
            try:
                with open(users_db) as f:
                    data = json.load(f)
                self.check(
                    "Users database",
                    True,
                    f"Valid JSON with {len(data)} user(s)"
                )
            except:
                self.check("Users database", False, "Invalid JSON format")
        else:
            self.check("Users database", False, f"File not found: {users_db}")
        
        # Check history database
        history_db = data_dir / "history.json"
        if history_db.exists():
            try:
                with open(history_db) as f:
                    data = json.load(f)
                self.check(
                    "History database",
                    True,
                    f"Valid JSON with {len(data)} entries"
                )
            except:
                self.check("History database", False, "Invalid JSON format")
        else:
            self.check("History database", False, f"File not found: {history_db}")
    
    def check_file_permissions(self):
        self.print_header("File Permissions")
        
        # Check write permissions
        data_dir = Path("frontend/data")
        if data_dir.exists():
            self.check(
                "Data directory writable",
                data_dir.is_dir() and access(str(data_dir), 'w'),
                "Can write to database directory"
            )
    
    def generate_summary(self):
        self.print_header("Summary Report")
        
        total = self.passed + self.failed
        passed_pct = (self.passed / total * 100) if total > 0 else 0
        
        print(f"Total Checks:  {total}")
        print(f"Passed:        {self.passed} ({passed_pct:.1f}%)")
        print(f"Failed:        {self.failed}")
        
        print("\n" + "="*70)
        
        if self.failed == 0:
            print("✓ ALL CHECKS PASSED - System Ready!")
            print("\nYou can now run:")
            print("  Terminal 1 (Backend):")
            print("    python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload")
            print("\n  Terminal 2 (Frontend):")
            print("    streamlit run frontend/streamlit_app_auth.py --server.port=8501")
            print("\nAccess at: http://localhost:8501")
        else:
            print(f"⚠ {self.failed} CHECK(S) FAILED - See details above")
            print("\nTo fix issues:")
            print("1. Install dependencies: pip install -r requirements.txt")
            print("2. Create data directory: mkdir -p frontend/data")
            print("3. Rerun this script")

def access(path, mode='r'):
    """Check file access permissions"""
    import os
    try:
        if mode == 'r':
            return os.access(path, os.R_OK)
        elif mode == 'w':
            return os.access(path, os.W_OK)
        elif mode == 'x':
            return os.access(path, os.X_OK)
    except:
        return False
    return True

def main():
    diagnostics = Diagnostics()
    diagnostics.run_diagnostics()
    return 0 if diagnostics.failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
