#!/usr/bin/env python3
"""
Test script for ZhipuAI integration.
"""
import os
import sys


def test_zhipuai_import():
    """Test if ZhipuAI can be imported."""
    print("Testing ZhipuAI import...")
    try:
        from zhipuai import ZhipuAI
        print("✅ ZhipuAI imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import ZhipuAI: {e}")
        return False


def test_config_loading():
    """Test if configuration loads correctly."""
    print("\nTesting configuration loading...")
    try:
        from src.utils.config import Config
        config = Config()

        provider = config.get('ai_provider', 'claude')
        print(f"✅ AI Provider: {provider}")

        if provider == 'zhipuai':
            api_key = config.get('zhipuai.api_key', '')
            model = config.get('zhipuai.model', 'glm-4-flash')
            print(f"✅ ZhipuAI Model: {model}")

            if api_key and api_key != 'your_zhipuai_key_here':
                print(f"✅ API Key configured: {api_key[:10]}...")
            else:
                print("⚠️  API Key not configured (needs your actual key)")
        else:
            print("ℹ️  Not using ZhipuAI")

        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False


def test_ai_factory():
    """Test AI client factory."""
    print("\nTesting AI client factory...")
    try:
        from src.utils.config import Config
        from src.analyzers.ai_factory import create_ai_client

        config = Config()
        client = create_ai_client(config)

        client_type = type(client).__name__
        print(f"✅ Created client: {client_type}")

        if 'ZhipuAI' in client_type:
            print("✅ Using ZhipuAI client")
        elif 'Claude' in client_type:
            print("✅ Using Claude client")

        return True
    except Exception as e:
        print(f"❌ Factory error: {e}")
        print("   This is expected if API keys are not configured")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("ZHIPUAI INTEGRATION TEST")
    print("=" * 60)
    print()

    results = []

    # Run tests
    results.append(("Import Test", test_zhipuai_import()))
    results.append(("Config Test", test_config_loading()))
    results.append(("Factory Test", test_ai_factory()))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")

    print(f"\nResult: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 ZhipuAI integration is ready!")
        print("\nNext steps:")
        print("1. Add your ZhipuAI API key to .env:")
        print("   ZHIPUAI_API_KEY=your_actual_key_here")
        print("2. Run test: python3 test_pipeline.py")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")

    return 0 if passed == total else 1


if __name__ == '__main__':
    sys.exit(main())
