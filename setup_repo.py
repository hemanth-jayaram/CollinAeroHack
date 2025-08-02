#!/usr/bin/env python3
"""
Setup script for CollinAeroHack Rubik's Cube Solver
This script helps initialize the Git repository and prepare for upload.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description}: {e}")
        print(f"Command output: {e.stdout}")
        print(f"Error output: {e.stderr}")
        return None

def check_git_installed():
    """Check if Git is installed."""
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def initialize_git_repo():
    """Initialize Git repository and make initial commit."""
    if not check_git_installed():
        print("❌ Git is not installed. Please install Git first.")
        print("Download from: https://git-scm.com/downloads")
        return False
    
    # Check if already a Git repository
    if os.path.exists(".git"):
        print("ℹ️  Git repository already exists")
        return True
    
    # Initialize Git repository
    if not run_command("git init", "Initializing Git repository"):
        return False
    
    # Add all files
    if not run_command("git add .", "Adding files to Git"):
        return False
    
    # Make initial commit
    if not run_command('git commit -m "Initial commit: Rubik\'s Cube Solver - AeroHack\'25"', "Making initial commit"):
        return False
    
    print("✅ Git repository initialized successfully!")
    return True

def create_github_repo_instructions():
    """Print instructions for creating GitHub repository."""
    print("\n" + "="*60)
    print("🚀 NEXT STEPS TO CREATE GITHUB REPOSITORY")
    print("="*60)
    print("1. Go to https://github.com/new")
    print("2. Repository name: CollinAeroHack")
    print("3. Description: Rubik's Cube Solver - AeroHack'25")
    print("4. Make it Public")
    print("5. Don't initialize with README (we already have one)")
    print("6. Click 'Create repository'")
    print("\n7. After creating, run these commands:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/CollinAeroHack.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    print("\n8. Or use GitHub CLI:")
    print("   gh repo create CollinAeroHack --public --source=. --remote=origin --push")
    print("="*60)

def check_project_structure():
    """Check if all essential files are present."""
    essential_files = [
        "main.py",
        "README.md",
        "requirements.txt",
        "LICENSE",
        ".gitignore",
        "cube.py",
        "cube_2x2.py", 
        "cube_4x4.py",
        "cube_selector.py",
        "visualizer.py",
        "visualizer_2x2.py",
        "visualizer_4x4.py",
        "solver.py",
        "solver_2x2.py",
        "solver_4x4.py"
    ]
    
    missing_files = []
    for file in essential_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing essential files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    else:
        print("✅ All essential files are present")
        return True

def main():
    """Main setup function."""
    print("🎯 CollinAeroHack Rubik's Cube Solver - Repository Setup")
    print("="*60)
    
    # Check project structure
    if not check_project_structure():
        print("❌ Setup failed: Missing essential files")
        return
    
    # Initialize Git repository
    if not initialize_git_repo():
        print("❌ Setup failed: Could not initialize Git repository")
        return
    
    # Show next steps
    create_github_repo_instructions()
    
    print("\n🎉 Setup completed successfully!")
    print("Your project is ready to be uploaded to GitHub!")

if __name__ == "__main__":
    main() 