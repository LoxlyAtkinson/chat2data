"""Test API key validation with provided OpenAI key"""
import sys
import os

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.abspath('.'))
from src.api_validation import validate_openai_key

print("="*80)
print("TESTING API KEY VALIDATION")
print("="*80)

# Test with API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("[ERROR] OPENAI_API_KEY environment variable not set")
    print("Usage: set OPENAI_API_KEY=your_key_here && python test_api_key.py")
    sys.exit(1)

print(f"\nTesting OpenAI API key...")
print(f"Key format: {api_key[:10]}...{api_key[-10:]}")

success, message = validate_openai_key(api_key)

print(f"\nResult:")
print(f"  Success: {success}")
print(f"  Message: {message}")

if success:
    print("\n[OK] API key is valid and ready to use!")
else:
    print(f"\n[FAIL] API key validation failed: {message}")
    sys.exit(1)
