"""
Test script for DBISam integration
Tests detection, ODBC driver check, and conversion capabilities
"""

import sys
from pathlib import Path

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.dbisam_detector import (
    DBISamDetector,
    scan_for_dbisam,
    is_dbisam_installed,
    get_dbisam_driver_info
)
from src.dbisam_converter import (
    DBISamConverter,
    check_conversion_capability
)

print("=" * 80)
print("DBISAM INTEGRATION TESTING")
print("=" * 80)
print()

# Test 1: ODBC Driver Detection
print("TEST 1: ODBC Driver Detection")
print("-" * 80)

driver_info = get_dbisam_driver_info()
print(f"Driver Installed: {driver_info['installed']}")
print(f"Driver Name: {driver_info['driver_name']}")
print(f"Driver Version: {driver_info['driver_version']}")
print(f"PyODBC Available: {driver_info['pyodbc_available']}")
print(f"Can Connect: {driver_info['can_connect']}")

if driver_info['installed']:
    print("✅ PASS - DBISam ODBC driver detected")
else:
    print("⚠️  WARNING - DBISam ODBC driver NOT installed")
    print("   Download from: https://www.elevatesoft.com/products?category=odbc")

print()

# Test 2: Folder Scanning
print("TEST 2: Folder Scanning for DBISam Files")
print("-" * 80)

# Test on current directory
test_folder = Path(__file__).parent / "data"
if test_folder.exists():
    print(f"Scanning: {test_folder}")
    databases = scan_for_dbisam(str(test_folder), recursive=True)

    if databases:
        print(f"✅ Found {len(databases)} DBISam database(s):")
        for name, db in databases.items():
            print(f"  - {db.name}")
            print(f"    Path: {db.base_path}")
            print(f"    Size: {db.get_total_size() / 1024:.2f} KB")
            print(f"    Has DAT: {'✓' if db.data_file else '✗'}")
            print(f"    Has IDX: {'✓' if db.index_file else '✗'}")
            print(f"    Has BLB: {'✓' if db.blob_file else '✗'}")
    else:
        print("ℹ️  No DBISam databases found in data folder")
        print("   (This is expected if you don't have DBISam files)")
else:
    print(f"⚠️  Test folder not found: {test_folder}")

print()

# Test 3: Conversion Capability Check
print("TEST 3: Conversion Capability Check")
print("-" * 80)

conv_info = check_conversion_capability()
print(f"ODBC Available: {conv_info['odbc_available']}")
print(f"Can Convert via ODBC: {conv_info['can_convert_via_odbc']}")
print(f"Can Convert Direct: {conv_info['can_convert_direct']}")
print(f"Recommended Method: {conv_info['recommended_method']}")

if conv_info['can_convert_via_odbc']:
    print("✅ PASS - Ready to convert DBISam databases")
else:
    print("⚠️  WARNING - ODBC driver required for conversion")
    print(f"   Download: {conv_info['odbc_download_url']}")

print()

# Test 4: File Type Detection
print("TEST 4: File Type Detection")
print("-" * 80)

detector = DBISamDetector()
print(f"Data extensions: {detector.DATA_EXTENSIONS}")
print(f"Index extensions: {detector.INDEX_EXTENSIONS}")
print(f"BLOB extensions: {detector.BLOB_EXTENSIONS}")
print("✅ PASS - File type detection configured")

print()

# Summary
print("=" * 80)
print("TEST SUMMARY")
print("=" * 80)

all_good = driver_info['installed'] and driver_info['can_connect']

if all_good:
    print("✅ ALL SYSTEMS GO - Ready for DBISam integration")
    print()
    print("You can now:")
    print("  1. Scan folders for DBISam databases")
    print("  2. Convert DBISam to SQLite via ODBC")
    print("  3. Use natural language queries on converted data")
else:
    print("⚠️  SETUP REQUIRED")
    print()
    print("To enable full DBISam support:")
    if not driver_info['installed']:
        print("  1. Install DBISam ODBC driver")
        print("     https://www.elevatesoft.com/products?category=odbc")
    if not driver_info['pyodbc_available']:
        print("  2. Install pyodbc: pip install pyodbc")
    print()
    print("After installation, you can:")
    print("  - Scan for DBISam files (works without ODBC)")
    print("  - Convert to SQLite (requires ODBC)")
    print("  - Query with natural language (requires conversion)")

print()
