#!/usr/bin/env python3
"""
Math4AI Project Structure Verification Script
Verifies that all phases are properly organized and ready to use.
"""

import os
import sys
from pathlib import Path

def check_phase_structure(phase_dir, phase_name, notebook_name):
    """Check if a phase has the required structure"""
    print(f"\n🔍 Checking {phase_name}...")
    
    base_path = Path(phase_dir)
    if not base_path.exists():
        print(f"❌ Missing phase directory: {phase_dir}")
        return False
    
    # Required files
    required_files = {
        "README.md": "README documentation",
        "requirements.txt": "Python dependencies",
        f"notebooks/{notebook_name}": "Main notebook"
    }
    
    all_good = True
    for file_path, description in required_files.items():
        full_path = base_path / file_path
        if full_path.exists():
            print(f"  ✅ {description}")
        else:
            print(f"  ❌ Missing {description}: {file_path}")
            all_good = False
    
    return all_good

def main():
    print("=" * 60)
    print("🚀 Math4AI Project Structure Verification")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("README.md").exists():
        print("❌ Please run this script from the project root directory")
        sys.exit(1)
    
    # Define all phases
    phases = [
        ("phase1-linear-algebra-foundations", "Phase 1: Linear Algebra", "linear_algebra_foundations.ipynb"),
        ("phase2-probability-statistics-foundations", "Phase 2: Probability & Statistics", "probability_statistics_foundations.ipynb"),
        ("phase3-calculus-optimization-theory", "Phase 3: Calculus & Optimization", "calculus_optimization_foundations.ipynb"),
        ("phase4-numerical-methods-advanced-topics", "Phase 4: Numerical Methods", "numerical_methods_advanced_topics.ipynb"),
        ("phase5-computer-vision-mathematics", "Phase 5: Computer Vision", "computer_vision_mathematics.ipynb"),
        ("phase6-nlp-language-model-mathematics", "Phase 6: NLP & Language Models", "nlp_language_model_mathematics.ipynb"),
    ]
    
    all_phases_good = True
    
    # Check each phase
    for phase_dir, phase_name, notebook_name in phases:
        if not check_phase_structure(phase_dir, phase_name, notebook_name):
            all_phases_good = False
    
    print("\n" + "=" * 60)
    
    # Check master files
    print("🔍 Checking master project files...")
    master_files = ["README.md", ".gitignore"]
    for file_name in master_files:
        if Path(file_name).exists():
            print(f"  ✅ {file_name}")
        else:
            print(f"  ❌ Missing {file_name}")
            all_phases_good = False
    
    # Final verdict
    print("\n" + "=" * 60)
    if all_phases_good:
        print("🎉 All phases are properly structured!")
        print("\n📚 Learning Path Ready:")
        print("1. Start with Phase 1: Linear Algebra Foundations")
        print("2. Progress sequentially through all 6 phases")
        print("3. Each phase builds on the previous ones")
        print("\n🚀 To begin:")
        print("   cd phase1-linear-algebra-foundations")
        print("   pip install -r requirements.txt")
        print("   jupyter notebook")
        print("\n📖 See README.md for detailed instructions")
    else:
        print("⚠️  Some issues found. Please fix them before starting.")
        sys.exit(1)

if __name__ == "__main__":
    main()