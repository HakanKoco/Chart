"""
Setup Verification Script for Smart Chart AI
Run this script to verify all Python dependencies are installed
Usage: python verify_setup.py
"""

import sys
import subprocess

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✅ {package_name} - INSTALLED")
        return True
    except ImportError:
        print(f"❌ {package_name} - NOT INSTALLED")
        return False

def check_rscript():
    """Check if Rscript is available"""
    try:
        result = subprocess.run(
            ["Rscript", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"✅ Rscript - AVAILABLE")
            print(f"   Version: {result.stdout.strip()}")
            return True
        else:
            print(f"❌ Rscript - NOT AVAILABLE")
            return False
    except FileNotFoundError:
        print(f"❌ Rscript - NOT FOUND (R may not be installed or not in PATH)")
        return False
    except Exception as e:
        print(f"⚠️  Rscript - ERROR: {e}")
        return False

def main():
    print("Checking Python dependencies for Smart Chart AI...\n")
    
    packages = [
        ("streamlit", "streamlit"),
        ("pandas", "pandas"),
        ("google-generativeai", "google.generativeai"),
        ("python-dotenv", "dotenv"),
        ("Pillow", "PIL"),
    ]
    
    missing_packages = []
    
    for package_name, import_name in packages:
        if not check_package(package_name, import_name):
            missing_packages.append(package_name)
    
    print("\n" + "="*50)
    print("Checking R installation...\n")
    
    rscript_available = check_rscript()
    
    print("\n" + "="*50)
    
    if missing_packages:
        print("\n⚠️  Missing Python packages detected!")
        print("Install them with:")
        print(f"pip install {' '.join(missing_packages)}")
        print("\nOr install all requirements:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    
    if not rscript_available:
        print("\n⚠️  R/Rscript not found!")
        print("Please install R from https://www.r-project.org/")
        print("Make sure Rscript is in your system PATH")
        sys.exit(1)
    
    print("\n✅ All checks passed!")
    print("You're ready to use Smart Chart AI!")
    print("\nStart the app with: streamlit run app.py")
    sys.exit(0)

if __name__ == "__main__":
    main()




