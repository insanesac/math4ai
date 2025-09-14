#!/usr/bin/env python3
"""
Quick verification script to check the Linear Algebra Foundations project structure
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists and print status"""
    if Path(filepath).exists():
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ Missing {description}: {filepath}")
        return False

def main():
    print("Linear Algebra Foundations - Project Structure Verification")
    print("=" * 60)
    
    # Define the base directory
    base_dir = Path(__file__).parent
    
    # Check essential files
    files_to_check = [
        (base_dir / "README.md", "README file"),
        (base_dir / "requirements.txt", "Requirements file"), 
        (base_dir / "setup.py", "Setup configuration"),
        (base_dir / "notebooks" / "linear_algebra_foundations.ipynb", "Main notebook"),
    ]
    
    all_good = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_good = False
    
    print("-" * 60)
    
    # Check if we can import required packages
    print("\nChecking required packages:")
    packages = ["numpy", "matplotlib"]
    
    for package in packages:
        try:
            __import__(package)
            print(f"✅ {package} is available")
        except ImportError:
            print(f"❌ {package} is missing (run: pip install {package})")
            all_good = False
    
    print("-" * 60)
    
    if all_good:
        print("🎉 All checks passed! Project is properly organized.")
        print("\nTo get started:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Launch Jupyter: jupyter notebook")
        print("3. Open notebooks/linear_algebra_foundations.ipynb")
    else:
        print("⚠️  Some issues found. Please fix them before proceeding.")
        sys.exit(1)

if __name__ == "__main__":
    main()