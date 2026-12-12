# Master Site Generator for ScutariLabs (Apple 2030 Design System)
import os
import subprocess

PROTECTED_PATHS = [
    'studio/index.html',
    'css/studio.css',
    'security/index.html',
    'security.html',
    'portfolio/index.html',
    'css/portfolio.css',
]

def verify_protected_paths():
    for path in PROTECTED_PATHS:
        if not os.path.exists(path):
            raise SystemExit(f"CRITICAL ERROR: Protected path '{path}' is missing.")

def main():
    print("ScutariLabs master build script executing...")
    verify_protected_paths()
    subprocess.run(["python", "build.py"], check=True)
    verify_protected_paths()
    print("All blog publications built and protected static routes verified successfully.")

if __name__ == "__main__":
    main()
