"""
Build script to create standalone Eazy executable
Run: python build_standalone.py
"""
import subprocess
import sys
import os

def build_executable():
    print("Building standalone Eazy executable...")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',              # Single executable
        '--name=eazy',            # Output name
        '--console',              # Console app
        '--clean',                # Clean build
        'eazy.py'
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("\n✅ Build successful!")
        print("\nExecutable location:")
        print("  - Windows: dist\\eazy.exe")
        print("  - Linux/Mac: dist/eazy")
        print("\nUsage:")
        print("  eazy run program.ez")
        print("  eazy build program.ez -t python")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Build failed: {e}")
        print("\nMake sure PyInstaller is installed:")
        print("  pip install pyinstaller")
        sys.exit(1)
    except FileNotFoundError:
        print("\n❌ PyInstaller not found!")
        print("\nInstall it with:")
        print("  pip install pyinstaller")
        sys.exit(1)

if __name__ == "__main__":
    build_executable()
