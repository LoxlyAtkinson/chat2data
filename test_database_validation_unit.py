"""
Unit Test for Database Validation
Tests src/database_validation.py functions directly
"""

import sys
import os

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.abspath('.'))
from src.database_validation import test_sqlite_connection

print("="*80)
print("UNIT TEST: DATABASE VALIDATION")
print("="*80)

# Test 1: Invalid path (file doesn't exist)
print("\n[TEST 1/3] Invalid database path")
print("Testing: './nonexistent.db'")
success, message, info = test_sqlite_connection('./nonexistent.db')

print(f"  Success: {success}")
print(f"  Message: {message}")
print(f"  Info: {info}")

if not success and "not found" in message.lower():
    print("  [PASS] Correctly rejected invalid path")
else:
    print("  [FAIL] Should reject invalid path")
    sys.exit(1)

# Test 2: Empty path
print("\n[TEST 2/3] Empty database path")
print("Testing: ''")
success, message, info = test_sqlite_connection('')

print(f"  Success: {success}")
print(f"  Message: {message}")
print(f"  Info: {info}")

if not success and "empty" in message.lower():
    print("  [PASS] Correctly rejected empty path")
else:
    print("  [FAIL] Should reject empty path")
    sys.exit(1)

# Test 3: Valid database (test_ecommerce.db)
print("\n[TEST 3/3] Valid database path")
print("Testing: './data/test_ecommerce.db'")
success, message, info = test_sqlite_connection('./data/test_ecommerce.db')

print(f"  Success: {success}")
print(f"  Message: {message}")
print(f"  Info: {info}")

if success:
    print("  [PASS] Successfully connected to database")

    # Verify details
    if info.get('table_count') == 5:
        print("  [PASS] Correct table count: 5")
    else:
        print(f"  [FAIL] Expected 5 tables, got {info.get('table_count')}")
        sys.exit(1)

    expected_tables = ['categories', 'customers', 'order_items', 'orders', 'products']
    actual_tables = sorted(info.get('tables', []))

    if actual_tables == expected_tables:
        print(f"  [PASS] Correct tables: {', '.join(actual_tables)}")
    else:
        print(f"  [FAIL] Expected {expected_tables}, got {actual_tables}")
        sys.exit(1)

    if 'size_kb' in info:
        print(f"  [PASS] Database size: {info['size_kb']} KB")
    else:
        print("  [FAIL] Missing size_kb info")
        sys.exit(1)

else:
    print(f"  [FAIL] Should successfully connect to valid database")
    print(f"  Error: {message}")
    sys.exit(1)

print("\n" + "="*80)
print("UNIT TEST COMPLETE")
print("="*80)
print("""
[OK] All 3 tests PASSED!

Verified:
  - Invalid paths are rejected with appropriate error
  - Empty paths are rejected
  - Valid database connects successfully
  - Returns correct table count (5)
  - Returns correct table names
  - Returns database size information

Database validation logic is CORRECT!

Next: Test UI integration
""")
