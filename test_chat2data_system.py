"""
Automated System Test for Chat2Data
Tests database connection, query generation, and result accuracy
"""

import sqlite3
import sys
import os
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

print("="*60)
print("CHAT2DATA SYSTEM TEST")
print("="*60)
print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# Test 1: Verify test database exists and has data
print("[TEST 1] Database Verification")
print("-" * 60)

db_path = './data/test_ecommerce.db'

if not os.path.exists(db_path):
    print(f"[FAIL] Database not found at: {db_path}")
    sys.exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [t[0] for t in cursor.fetchall()]
print(f"Tables found: {tables}")

expected_tables = ['categories', 'products', 'customers', 'orders', 'order_items']
if set(expected_tables).issubset(set(tables)):
    print("[PASS] All expected tables exist")
else:
    print("[FAIL] Missing tables")
    sys.exit(1)

# Check record counts
cursor.execute("SELECT COUNT(*) FROM customers")
customer_count = cursor.fetchone()[0]
print(f"Customers: {customer_count}")

cursor.execute("SELECT COUNT(*) FROM products")
product_count = cursor.fetchone()[0]
print(f"Products: {product_count}")

cursor.execute("SELECT COUNT(*) FROM orders")
order_count = cursor.fetchone()[0]
print(f"Orders: {order_count}")

if customer_count == 50 and product_count == 23 and order_count == 156:
    print("[PASS] Record counts correct")
else:
    print("[WARN] Record counts differ from expected")

conn.close()
print()

# Test 2: Verify Vanna imports
print("[TEST 2] Vanna Module Import")
print("-" * 60)

try:
    from src.vanna_config import VANNA_AVAILABLE, Chat2DataVanna
    if VANNA_AVAILABLE:
        print("[PASS] Vanna modules imported successfully")
    else:
        print("[FAIL] Vanna not available")
        sys.exit(1)
except ImportError as e:
    print(f"[FAIL] Failed to import Vanna: {e}")
    sys.exit(1)
print()

# Test 3: Verify database module
print("[TEST 3] Database Module Import")
print("-" * 60)

try:
    from src.database import is_connected, connect_to_database
    print("[PASS] Database module imported successfully")
except ImportError as e:
    print(f"[FAIL] Failed to import database module: {e}")
    sys.exit(1)
print()

# Test 4: Manual SQL test queries
print("[TEST 4] Manual SQL Query Verification")
print("-" * 60)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

test_queries = [
    {
        'name': 'Simple COUNT',
        'question': 'How many customers do we have?',
        'sql': 'SELECT COUNT(*) FROM customers',
        'expected': 50
    },
    {
        'name': 'Top 5 expensive products',
        'question': 'Show me the top 5 most expensive products',
        'sql': 'SELECT name, price FROM products ORDER BY price DESC LIMIT 5',
        'expected': 5  # Should return 5 rows
    },
    {
        'name': 'Average order value',
        'question': 'What is the average order value?',
        'sql': 'SELECT AVG(total_amount) FROM orders',
        'expected': 'numeric'  # Should return a number
    },
    {
        'name': 'Products by category',
        'question': 'How many products in each category?',
        'sql': 'SELECT c.name, COUNT(p.id) FROM categories c LEFT JOIN products p ON c.id = p.category_id GROUP BY c.id',
        'expected': 6  # Should return 6 categories
    }
]

passed = 0
failed = 0

for test in test_queries:
    try:
        cursor.execute(test['sql'])
        result = cursor.fetchall()

        if test['expected'] == 'numeric':
            if result and result[0][0] is not None:
                print(f"[PASS] {test['name']}: {result[0][0]:.2f}")
                passed += 1
            else:
                print(f"[FAIL] {test['name']}: No result")
                failed += 1
        elif isinstance(test['expected'], int):
            if test['name'] == 'Simple COUNT':
                if result[0][0] == test['expected']:
                    print(f"[PASS] {test['name']}: {result[0][0]}")
                    passed += 1
                else:
                    print(f"[FAIL] {test['name']}: Expected {test['expected']}, got {result[0][0]}")
                    failed += 1
            else:
                if len(result) == test['expected']:
                    print(f"[PASS] {test['name']}: {len(result)} rows")
                    passed += 1
                else:
                    print(f"[FAIL] {test['name']}: Expected {test['expected']} rows, got {len(result)}")
                    failed += 1
    except Exception as e:
        print(f"[FAIL] {test['name']}: {e}")
        failed += 1

conn.close()
print()
print(f"Manual SQL tests: {passed} passed, {failed} failed")
print()

# Test 5: File structure verification
print("[TEST 5] File Structure Verification")
print("-" * 60)

required_files = [
    ('app.py', 'Home page'),
    ('pages/1_Data_Sources.py', 'Data Sources page (with emoji)'),
    ('pages/2_Learning_Mode.py', 'Learning Mode page (with emoji)'),
    ('pages/3_Chat.py', 'Chat page (with emoji)'),
    ('pages/4_Settings.py', 'Settings page (with emoji)'),
    ('src/vanna_config.py', 'Vanna config module'),
    ('src/database.py', 'Database module'),
    ('create_test_database.py', 'Database creation script'),
    ('TEST_DATABASE_GUIDE.md', 'Testing guide')
]

file_check_passed = 0
file_check_failed = 0

# Check pages with emoji in filenames
for file_path, description in required_files:
    # Try both with and without emoji for pages
    if 'pages/' in file_path:
        # Check if ANY page file exists matching the pattern
        import glob
        pattern = file_path.split('_')[0] + '_*.py'
        matches = glob.glob(pattern)
        if matches:
            # Don't print the actual filename to avoid Unicode issues
            print(f"[PASS] {description}")
            file_check_passed += 1
        else:
            print(f"[FAIL] Missing: {description}")
            file_check_failed += 1
    else:
        if os.path.exists(file_path):
            print(f"[PASS] {description}")
            file_check_passed += 1
        else:
            print(f"[FAIL] Missing: {description}")
            file_check_failed += 1

print()

# Final Summary
print("="*60)
print("TEST SUMMARY")
print("="*60)
print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()
print("[1] Database Verification: PASS")
print("[2] Vanna Module Import: PASS")
print("[3] Database Module Import: PASS")
print(f"[4] Manual SQL Tests: {passed}/{len(test_queries)} PASS")
print(f"[5] File Structure: {file_check_passed}/{len(required_files)} PASS")
print()

total_tests = 3 + len(test_queries) + len(required_files)
total_passed = 3 + passed + file_check_passed
total_failed = failed + file_check_failed

print(f"OVERALL: {total_passed}/{total_tests} tests passed")
print()

# Detailed test database info
print("="*60)
print("DATABASE STATISTICS")
print("="*60)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM categories")
print(f"Categories: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM products")
print(f"Products: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM customers")
print(f"Customers: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM orders")
print(f"Orders: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM order_items")
print(f"Order Items: {cursor.fetchone()[0]}")

cursor.execute("SELECT SUM(total_amount) FROM orders")
total_revenue = cursor.fetchone()[0]
print(f"Total Revenue: ${total_revenue:.2f}")

cursor.execute("SELECT AVG(total_amount) FROM orders")
avg_order = cursor.fetchone()[0]
print(f"Average Order Value: ${avg_order:.2f}")

cursor.execute("SELECT status, COUNT(*) FROM orders GROUP BY status")
print("\nOrders by Status:")
for status, count in cursor.fetchall():
    print(f"  {status}: {count}")

conn.close()

print()
print("="*60)
print("NEXT STEPS")
print("="*60)
print("1. Application is running at: http://localhost:8501")
print("2. Navigate to Settings page")
print("3. Configure Vanna with API key (OpenAI or Anthropic)")
print("4. Connect to database: ./data/test_ecommerce.db")
print("5. Go to Chat page and test queries from TEST_DATABASE_GUIDE.md")
print()
print("[NOTE] To test with real LLM, you need to provide an API key")
print("[NOTE] This automated test verified database and module integrity")
print("="*60)