"""
Quick test script to verify the setup is working correctly.
"""

import os
import sys

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("🔍 Checking dependencies...\n")
    
    dependencies = {
        'anthropic': 'Anthropic',
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'dotenv': 'python-dotenv'
    }
    
    missing = []
    for module, name in dependencies.items():
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - NOT INSTALLED")
            missing.append(name)
    
    if missing:
        print(f"\n❌ Missing dependencies: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies installed!")
    return True


def check_api_key():
    """Check if API key is configured."""
    print("\n🔑 Checking API key...\n")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.environ.get('ANTHROPIC_API_KEY')
    
    if not api_key:
        print("❌ ANTHROPIC_API_KEY not found in environment")
        print("Please set it in .env file")
        return False
    
    if api_key == 'your-api-key-here':
        print("❌ ANTHROPIC_API_KEY is still set to default value")
        print("Please update it in .env file with your actual API key")
        return False
    
    print(f"✅ API key configured (starts with: {api_key[:8]}...)")
    return True


def run_quick_test():
    """Run a quick test of the hallucination tester."""
    print("\n🧪 Running quick test...\n")
    
    try:
        from hallucination_tester import HallucinationTester
        
        # Simple test
        tester = HallucinationTester()
        
        sample_docs = "API limit: 100 requests per minute. Support: support@example.com"
        
        print("Parsing documentation...")
        doc_analysis = tester.parse_documentation(sample_docs)
        print(f"✅ Found {len(doc_analysis.get('topics', []))} topics")
        
        print("\n✅ Quick test passed!")
        print("\nYour setup is working correctly! 🎉")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        return False


def main():
    """Main test function."""
    print("=" * 60)
    print("RAG Hallucination Tester - Setup Verification")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check API key
    if not check_api_key():
        sys.exit(1)
    
    # Run quick test
    if not run_quick_test():
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("🚀 Ready to go! Try running:")
    print("   python hallucination_tester.py")
    print("   python app.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
