"""
Simple launcher for the Cooking AI Agent
This provides an easy way to start the agent with error handling
"""

import asyncio
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if all required packages are installed"""
    required_packages = {
        'agent_framework': 'agent-framework-azure-ai --pre',
        'rich': 'rich',
        'openai': 'openai',
        'dotenv': 'python-dotenv'
    }
    
    missing_packages = []
    
    for package, install_name in required_packages.items():
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(install_name)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   pip install {package}")
        print("\nRun setup.py first: python setup.py")
        return False
    
    return True

def check_env_file():
    """Check if .env file is properly configured"""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("❌ .env file not found!")
        print("Please create a .env file with:")
        print("GITHUB_TOKEN=your_github_personal_access_token_here")
        return False
    
    try:
        with open(env_file, 'r') as f:
            content = f.read()
            if "your_github_personal_access_token_here" in content:
                print("⚠️  Please update your GitHub token in the .env file")
                print("Get your token from: https://github.com/settings/tokens")
                return False
    except Exception as e:
        print(f"Error reading .env file: {e}")
        return False
    
    return True

async def main():
    """Main launcher function"""
    print("🍳 Cooking AI Agent Launcher")
    print("=" * 40)
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check environment
    if not check_env_file():
        return
    
    print("✅ All checks passed! Starting the cooking agent...\n")
    
    try:
        # Import and run the cooking agent
        from cooking_agent import main as cooking_main
        await cooking_main()
    except KeyboardInterrupt:
        print("\n👋 Thanks for using the Cooking AI Agent!")
    except Exception as e:
        print(f"\n❌ Error running the agent: {e}")
        print("Try running: python setup.py")

if __name__ == "__main__":
    asyncio.run(main())