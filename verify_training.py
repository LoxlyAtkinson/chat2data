"""
Verify Vanna Training Succeeded
Checks ChromaDB has training data WITHOUT requiring API key
"""

import sys
import os

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.abspath('.'))

from src.vanna_config import get_vanna, initialize_vanna
import sqlite3

print("="*80)
print("VANNA TRAINING VERIFICATION")
print("="*80)

# Initialize Vanna (doesn't need API key for getting training data)
print("\n[1/4] Initializing Vanna...")
vn = initialize_vanna(
    provider="openai",
    model="gpt-4",
    api_key="dummy-key-for-verification"  # Not needed for get_training_data()
)

if vn is None:
    print("[FAIL] Failed to initialize Vanna")
    sys.exit(1)

print("[OK] Vanna initialized")

# Connect to database
print("\n[2/4] Connecting to test database...")
db_path = "./data/test_ecommerce.db"

if not os.path.exists(db_path):
    print(f"[FAIL] Database not found: {db_path}")
    sys.exit(1)

vn.connect_to_sqlite(db_path)
print(f"[OK] Connected to {db_path}")

# Get training data from ChromaDB
print("\n[3/4] Checking ChromaDB for training data...")

try:
    training_data = vn.get_training_data()

    if training_data is None or training_data.empty:
        print("[FAIL] No training data found in ChromaDB")
        sys.exit(1)

    print(f"[OK] Found {len(training_data)} training items in ChromaDB")

    # Analyze what was trained
    if 'training_data_type' in training_data.columns:
        data_types = training_data['training_data_type'].value_counts()
        print("\nTraining data breakdown:")
        for dtype, count in data_types.items():
            print(f"  - {dtype}: {count} items")

    # Show sample DDL
    if 'training_data_type' in training_data.columns:
        ddl_items = training_data[training_data['training_data_type'] == 'ddl']
        if not ddl_items.empty:
            print("\nSample DDL trained:")
            sample = ddl_items.iloc[0]
            if 'content' in sample:
                content = str(sample['content'])[:200]
                print(f"  {content}...")

        # Show sample questions
        sql_items = training_data[training_data['training_data_type'] == 'sql']
        if not sql_items.empty:
            print(f"\nFound {len(sql_items)} example query/SQL pairs")
            if 'question' in sql_items.columns and 'content' in sql_items.columns:
                for idx, row in sql_items.head(3).iterrows():
                    q = row.get('question', 'N/A')
                    print(f"  - {q}")

except Exception as e:
    print(f"[FAIL] Error checking training data: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Verify database schema
print("\n[4/4] Verifying database schema...")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [row[0] for row in cursor.fetchall()]

print(f"[OK] Found {len(tables)} tables: {', '.join(tables)}")

# Get row counts
print("\nDatabase statistics:")
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"  - {table}: {count} rows")

conn.close()

# Final summary
print("\n" + "="*80)
print("VERIFICATION COMPLETE")
print("="*80)
print(f"""
[OK] Vanna training verified successfully!

Training Summary:
  - Training items in ChromaDB: {len(training_data)}
  - Database tables: {len(tables)}
  - Database ready for queries

Next Steps:
  1. Provide real OpenAI API key in environment variable OPENAI_API_KEY
  2. Test with query: "How many customers are there?" (expected: 50)
  3. Run comprehensive test suite

Note: Query testing requires real API key, but training is COMPLETE.
""")
