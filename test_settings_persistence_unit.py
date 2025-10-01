"""
Unit Test for Settings Persistence
Tests src/settings_persistence.py functions directly
"""

import sys
import os

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.abspath('.'))
from src.settings_persistence import SettingsStore

print("="*80)
print("UNIT TEST: SETTINGS PERSISTENCE")
print("="*80)

# Use test database
test_db = "./data/config_test.db"
if os.path.exists(test_db):
    os.remove(test_db)

store = SettingsStore(db_path=test_db)

# Test 1: Save and load simple string
print("\n[TEST 1/6] Save and load simple string")
success = store.save_setting("test_key", "test_value")
if success:
    print("  [PASS] Setting saved")
else:
    print("  [FAIL] Failed to save setting")
    sys.exit(1)

loaded = store.load_setting("test_key")
if loaded == "test_value":
    print(f"  [PASS] Loaded value matches: '{loaded}'")
else:
    print(f"  [FAIL] Expected 'test_value', got '{loaded}'")
    sys.exit(1)

# Test 2: Save and load complex object
print("\n[TEST 2/6] Save and load complex object")
complex_value = {
    "provider": "openai",
    "model": "gpt-4",
    "params": {"temperature": 0, "max_tokens": 1000}
}
success = store.save_setting("complex_key", complex_value)
if success:
    print("  [PASS] Complex object saved")
else:
    print("  [FAIL] Failed to save complex object")
    sys.exit(1)

loaded = store.load_setting("complex_key")
if loaded == complex_value:
    print(f"  [PASS] Loaded object matches")
    print(f"    Provider: {loaded['provider']}")
    print(f"    Model: {loaded['model']}")
else:
    print(f"  [FAIL] Object mismatch")
    print(f"    Expected: {complex_value}")
    print(f"    Got: {loaded}")
    sys.exit(1)

# Test 3: Load non-existent key with default
print("\n[TEST 3/6] Load non-existent key with default")
loaded = store.load_setting("nonexistent_key", default="default_value")
if loaded == "default_value":
    print(f"  [PASS] Default value returned: '{loaded}'")
else:
    print(f"  [FAIL] Expected 'default_value', got '{loaded}'")
    sys.exit(1)

# Test 4: Update existing setting
print("\n[TEST 4/6] Update existing setting")
store.save_setting("test_key", "updated_value")
loaded = store.load_setting("test_key")
if loaded == "updated_value":
    print(f"  [PASS] Setting updated: '{loaded}'")
else:
    print(f"  [FAIL] Expected 'updated_value', got '{loaded}'")
    sys.exit(1)

# Test 5: Load all settings
print("\n[TEST 5/6] Load all settings")
all_settings = store.load_all_settings()
if "test_key" in all_settings and "complex_key" in all_settings:
    print(f"  [PASS] Loaded {len(all_settings)} settings")
    print(f"    Keys: {', '.join(all_settings.keys())}")
else:
    print(f"  [FAIL] Missing expected settings")
    sys.exit(1)

# Test 6: Persistence across instances (simulates app restart)
print("\n[TEST 6/6] Persistence across instances (simulates restart)")
# Create new instance with same database
store2 = SettingsStore(db_path=test_db)
loaded = store2.load_setting("test_key")
if loaded == "updated_value":
    print(f"  [PASS] Setting persisted across instances: '{loaded}'")
else:
    print(f"  [FAIL] Setting not persisted")
    sys.exit(1)

# Cleanup
print("\n[CLEANUP] Removing test database")
if os.path.exists(test_db):
    os.remove(test_db)
    print("  [OK] Test database removed")

print("\n" + "="*80)
print("UNIT TEST COMPLETE")
print("="*80)
print("""
[OK] All 6 tests PASSED!

Verified:
  - Save and load simple strings
  - Save and load complex objects (dicts)
  - Default values for non-existent keys
  - Update existing settings
  - Load all settings at once
  - Persistence across instances (restart simulation)

Settings persistence logic is CORRECT!

Next: Integrate into Settings UI and test actual app restart
""")
