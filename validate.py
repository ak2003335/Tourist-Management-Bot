#!/usr/bin/env python3
"""Pre-presentation validation script."""

import os
import sys
import importlib.util
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists."""
    if os.path.exists(filepath):
        print(f"✅ {description}: Found")
        return True
    else:
        print(f"❌ {description}: Missing - {filepath}")
        return False

def check_import(module_name, description):
    """Check if a module can be imported."""
    try:
        __import__(module_name)
        print(f"✅ {description}: Available")
        return True
    except ImportError as e:
        print(f"❌ {description}: Missing - {e}")
        return False

def check_env_variable(var_name, description):
    """Check if environment variable is set."""
    value = os.getenv(var_name)
    if value and value != "your_api_key_here":
        print(f"✅ {description}: Configured")
        return True
    else:
        print(f"❌ {description}: Not configured")
        return False

def main():
    """Run pre-presentation validation."""
    
    print("🔍 PRE-PRESENTATION VALIDATION")
    print("=" * 40)
    print()
    
    issues = []
    
    # Check Python version
    print("🐍 PYTHON ENVIRONMENT:")
    if sys.version_info >= (3, 8):
        print(f"✅ Python Version: {sys.version_info.major}.{sys.version_info.minor}")
    else:
        print(f"❌ Python Version: {sys.version_info.major}.{sys.version_info.minor} (Need 3.8+)")
        issues.append("Python version too old")
    print()
    
    # Check core files
    print("📁 CORE FILES:")
    files_to_check = [
        ("main.py", "Main application"),
        ("tour_orchestrator.py", "Tour orchestrator"),
        ("booking_agent.py", "Booking agent server"),
        ("mcp_server.py", "MCP tools server"),
        ("test.py", "Test suite"),
        ("demo.py", "Client demo script"),
        ("requirements.txt", "Dependencies"),
        (".env", "Environment config"),
        ("README.md", "Documentation"),
        ("setup.bat", "Setup script"),
        ("run.bat", "Run script")
    ]
    
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            issues.append(f"Missing file: {filepath}")
    print()
    
    # Check agent files
    print("🤖 AGENT FILES:")
    agent_files = [
        ("agents/booking_agent.py", "Booking agent"),
        ("agents/expense_agent.py", "Expense agent"),
        ("agents/disruption_agent.py", "Disruption agent")
    ]
    
    for filepath, description in agent_files:
        if not check_file_exists(filepath, description):
            issues.append(f"Missing agent: {filepath}")
    print()
    
    # Check tool files
    print("🔧 TOOL FILES:")
    tool_files = [
        ("tools/inventory_tools.py", "Inventory tools"),
        ("tools/database_tools.py", "Database tools"),
        ("tools/utility_tools.py", "Utility tools")
    ]
    
    for filepath, description in tool_files:
        if not check_file_exists(filepath, description):
            issues.append(f"Missing tools: {filepath}")
    print()
    
    # Check model files
    print("📊 MODEL FILES:")
    model_files = [
        ("models/travel_models.py", "Travel models")
    ]
    
    for filepath, description in model_files:
        if not check_file_exists(filepath, description):
            issues.append(f"Missing models: {filepath}")
    print()
    
    # Check dependencies
    print("📦 DEPENDENCIES:")
    dependencies = [
        ("vertexai", "Google Vertex AI"),
        ("fastapi", "FastAPI framework"),
        ("uvicorn", "ASGI server"),
        ("httpx", "HTTP client"),
        ("pydantic", "Data validation"),
        ("dotenv", "Environment loader")
    ]
    
    for module, description in dependencies:
        if not check_import(module, description):
            issues.append(f"Missing dependency: {module}")
    print()
    
    # Check environment
    print("🌍 ENVIRONMENT:")
    env_vars = [
        ("GOOGLE_API_KEY", "Google API Key"),
        ("GOOGLE_CLOUD_PROJECT", "Google Cloud Project")
    ]
    
    for var, description in env_vars:
        if not check_env_variable(var, description):
            issues.append(f"Missing environment variable: {var}")
    print()
    
    # Summary
    print("📋 VALIDATION SUMMARY:")
    print("-" * 25)
    
    if not issues:
        print("🎉 ALL CHECKS PASSED!")
        print("✅ System is ready for client presentation")
        print()
        print("🚀 To start the demo:")
        print("   python demo.py")
        print()
        print("🧪 To run tests:")
        print("   python test.py")
        print()
        print("🤖 To start interactive mode:")
        print("   python main.py")
    else:
        print(f"❌ {len(issues)} ISSUES FOUND:")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue}")
        print()
        print("💡 Please fix these issues before presentation:")
        print("   1. Run setup.bat to install dependencies")
        print("   2. Configure Google API key in .env file")
        print("   3. Ensure all files are present")
    
    print()
    return len(issues) == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)