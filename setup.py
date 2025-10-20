"""
Quick setup script for the Cooking AI Agent
Run this to install dependencies and set up the environment
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def main():
    print("🍳 Setting up Cooking AI Agent...")
    print("=" * 50)
    
    # Check if .env file exists
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found!")
        print("Please create a .env file with your GitHub token:")
        print("GITHUB_TOKEN=your_github_personal_access_token_here")
        return
    
    # Read .env file to check for token
    try:
        with open(env_file, 'r') as f:
            env_content = f.read()
            if "your_github_personal_access_token_here" in env_content:
                print("⚠️  Please update your GitHub token in the .env file")
                print("Get your token from: https://github.com/settings/tokens")
                return
    except Exception as e:
        print(f"Error reading .env file: {e}")
        return
    
    print("✅ .env file looks good!")
    
    # Install requirements
    print("\n📦 Installing dependencies...")
    success, stdout, stderr = run_command("pip install agent-framework-azure-ai --pre")
    if not success:
        print(f"❌ Failed to install agent-framework: {stderr}")
        return
    
    success, stdout, stderr = run_command("pip install -r requirements.txt")
    if not success:
        print(f"❌ Failed to install requirements: {stderr}")
        return
    
    print("✅ Dependencies installed!")
    
    # Test the installation
    print("\n🧪 Testing installation...")
    try:
        import agent_framework
        import rich
        import openai
        print("✅ All packages imported successfully!")
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return
    
    print("\n🎉 Setup complete!")
    print("\nTo run the cooking agent:")
    print("python cooking_agent.py")
    print("\nOr use the launcher:")
    print("python run_agent.py")

if __name__ == "__main__":
    main()