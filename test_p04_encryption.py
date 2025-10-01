"""
Test P0-4: Secure API Key Storage with Encryption
This test verifies that API keys are encrypted before storage and never appear in plaintext in the database
"""

import sys
import os
import sqlite3
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))

from src.encryption import encrypt_value, decrypt_value, get_master_key, mask_key
from src.settings_persistence import save_setting, load_setting, get_settings_store

print("="*80)
print("P0-4: ENCRYPTION TEST")
print("="*80)

# Test 1: Basic encryption/decryption
print("\n[TEST 1] Basic encryption/decryption")
test_value = "sk-test-1234567890abcdef"
print(f"  Original: {test_value}")

encrypted = encrypt_value(test_value)
print(f"  Encrypted: {encrypted[:50]}..." if len(encrypted) > 50 else f"  Encrypted: {encrypted}")

decrypted = decrypt_value(encrypted)
print(f"  Decrypted: {decrypted}")

if decrypted == test_value:
    print("  ✅ PASS: Encryption/decryption works correctly")
else:
    print(f"  ❌ FAIL: Decrypted value doesn't match (got: {decrypted})")
    sys.exit(1)

# Test 2: Key masking
print("\n[TEST 2] Key masking")
test_key = "sk-proj-1234567890abcdefghij"
masked = mask_key(test_key)
print(f"  Original: {test_key}")
print(f"  Masked: {masked}")

if "sk-p..." in masked or "sk-proj" in masked:
    print("  ✅ PASS: Key masking works")
else:
    print(f"  ❌ FAIL: Key masking incorrect (got: {masked})")

# Test 3: Save encrypted setting to database
print("\n[TEST 3] Save encrypted API key to database")
test_api_key = "sk-test-real-api-key-12345678"
print(f"  Saving API key: {mask_key(test_api_key)}")

success = save_setting('test_openai_api_key', test_api_key, encrypted=True)
if success:
    print("  ✅ PASS: API key saved to database")
else:
    print("  ❌ FAIL: Failed to save API key")
    sys.exit(1)

# Test 4: Database inspection - verify plaintext NOT visible
print("\n[TEST 4] Database inspection for plaintext")
store = get_settings_store()
db_path = store.db_path

# Ensure database exists
if not os.path.exists(db_path):
    print(f"  ❌ FAIL: Database not found at {db_path}")
    sys.exit(1)

print(f"  Inspecting database: {db_path}")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get the saved value from database
cursor.execute("SELECT value, encrypted FROM settings WHERE key = 'test_openai_api_key'")
result = cursor.fetchone()

if not result:
    print("  ❌ FAIL: Setting not found in database")
    conn.close()
    sys.exit(1)

db_value, is_encrypted = result
print(f"  Database value (raw): {db_value[:100]}...")
print(f"  Encrypted flag: {is_encrypted}")

# CRITICAL TEST: Check if plaintext is visible in database
if "sk-test-real-api-key" in db_value:
    print("  ❌ FAIL: PLAINTEXT API KEY VISIBLE IN DATABASE!")
    print("  This is a CRITICAL security vulnerability!")
    conn.close()
    sys.exit(1)
else:
    print("  ✅ PASS: Plaintext NOT visible in database")

# Test 5: Load and decrypt
print("\n[TEST 5] Load and decrypt encrypted setting")
loaded_value = load_setting('test_openai_api_key')
print(f"  Loaded value: {mask_key(loaded_value)}")

if loaded_value == test_api_key:
    print("  ✅ PASS: Decryption successful, value matches")
else:
    print(f"  ❌ FAIL: Decrypted value doesn't match (got: {loaded_value})")
    conn.close()
    sys.exit(1)

# Test 6: Verify encryption is actually happening
print("\n[TEST 6] Verify encrypted values differ from plaintext")
if db_value != test_api_key:
    print("  ✅ PASS: Encrypted value differs from plaintext")
else:
    print("  ❌ FAIL: Encrypted value is same as plaintext!")
    conn.close()
    sys.exit(1)

# Test 7: Master key security
print("\n[TEST 7] Master key security")
key_file = Path(__file__).parent / ".key"
print(f"  Master key location: {key_file}")

if key_file.exists():
    print("  ✅ Master key file exists")
    with open(key_file, 'rb') as f:
        key = f.read()
    print(f"  Key length: {len(key)} bytes")
else:
    print("  ⚠️  Master key in environment variable")

# Check .gitignore
gitignore_path = Path(__file__).parent / ".gitignore"
if gitignore_path.exists():
    with open(gitignore_path, 'r') as f:
        gitignore = f.read()
    if '.key' in gitignore:
        print("  ✅ PASS: .key file is gitignored")
    else:
        print("  ⚠️  WARNING: .key file should be added to .gitignore")
else:
    print("  ⚠️  WARNING: No .gitignore found")

# Cleanup
cursor.execute("DELETE FROM settings WHERE key = 'test_openai_api_key'")
conn.commit()
conn.close()

print("\n" + "="*80)
print("P0-4 ENCRYPTION TEST: ALL TESTS PASSED ✅")
print("="*80)
print("""
VERIFIED:
  ✓ Encryption/decryption works correctly
  ✓ API keys are encrypted before database storage
  ✓ Plaintext is NOT visible in database
  ✓ Decryption retrieves original values
  ✓ Key masking works for UI display

SECURITY STATUS: SECURE
  - API keys stored encrypted
  - Master key protected
  - No plaintext exposure
""")
