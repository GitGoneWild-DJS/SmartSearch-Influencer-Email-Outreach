#!/usr/bin/env python3
"""
Setup script for SmartSearch Influencer Email Outreach
This script helps set up the development environment
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def print_header(message):
    """Print a formatted header message"""
    print("\n" + "=" * 60)
    print(f"  {message}")
    print("=" * 60 + "\n")


def check_python_version():
    """Check if Python version is 3.7 or higher"""
    print_header("Checking Python Version")
    
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version.split()[0]}")


def create_virtual_environment():
    """Create a virtual environment"""
    print_header("Creating Virtual Environment")
    
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("⚠️  Virtual environment already exists")
        response = input("   Do you want to recreate it? (y/n): ").lower()
        if response == 'y':
            print("   Removing existing virtual environment...")
            shutil.rmtree(venv_path)
        else:
            print("   Using existing virtual environment")
            return
    
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
    print("✅ Virtual environment created")


def get_pip_command():
    """Get the appropriate pip command based on OS"""
    if sys.platform == "win32":
        return os.path.join("venv", "Scripts", "pip.exe")
    else:
        return os.path.join("venv", "bin", "pip")


def install_dependencies():
    """Install project dependencies"""
    print_header("Installing Dependencies")
    
    pip_cmd = get_pip_command()
    
    print("Upgrading pip...")
    subprocess.run([pip_cmd, "install", "--upgrade", "pip"], check=True)
    
    print("Installing requirements...")
    subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
    
    print("✅ Dependencies installed")


def setup_environment_file():
    """Create .env file from .env.example"""
    print_header("Setting Up Environment File")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("⚠️  .env file already exists")
        return
    
    if env_example.exists():
        shutil.copy(env_example, env_file)
        print("✅ Created .env file from .env.example")
        print("⚠️  Remember to update the SECRET_KEY in .env file!")
    else:
        print("⚠️  .env.example not found, skipping...")


def initialize_database():
    """Initialize the database"""
    print_header("Initializing Database")
    
    python_cmd = sys.executable
    if sys.platform == "win32":
        python_cmd = os.path.join("venv", "Scripts", "python.exe")
    else:
        python_cmd = os.path.join("venv", "bin", "python")
    
    print("Creating database...")
    subprocess.run([python_cmd, "create_db.py"], check=True)
    print("✅ Database initialized")


def print_next_steps():
    """Print next steps for the user"""
    print_header("Setup Complete! 🎉")
    
    print("Next steps:")
    print("\n1. Activate the virtual environment:")
    
    if sys.platform == "win32":
        print("   .\\venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("\n2. Update the SECRET_KEY in .env file (important for production!)")
    
    print("\n3. Run the application:")
    print("   python app.py")
    
    print("\n4. Open your browser and navigate to:")
    print("   http://localhost:5000")
    
    print("\n5. Login with your configured credentials from .env file")
    print("   (Set DEMO_USERNAME and DEMO_PASSWORD in .env)")
    
    print("\n⚠️  Remember to use strong credentials, even for development!")
    print("\n" + "=" * 60 + "\n")


def main():
    """Main setup function"""
    print_header("SmartSearch Influencer Email Outreach - Setup")
    
    try:
        check_python_version()
        create_virtual_environment()
        install_dependencies()
        setup_environment_file()
        initialize_database()
        print_next_steps()
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error during setup: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
