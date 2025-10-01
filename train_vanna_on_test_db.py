"""
Train Vanna on test_ecommerce.db
This prepares the system for Chat testing
"""

import sys
import os

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.abspath('.'))

from src.vanna_config import get_vanna, initialize_vanna
from src.database import connect_to_database
import sqlite3

# Initialize Vanna if needed
print("Initializing Vanna...")
vn = initialize_vanna(
    provider="openai",
    model="gpt-4",  # Use GPT-4 for better SQL generation
    api_key=os.environ.get("OPENAI_API_KEY", "sk-test-key")  # Replace with real key
)

if vn is None:
    print("[FAIL] Failed to initialize Vanna")
    sys.exit(1)

print("[OK] Vanna initialized")

# Connect to test database
print("\nConnecting to test database...")
db_path = "./data/test_ecommerce.db"

# Verify database file exists
if not os.path.exists(db_path):
    print(f"[FAIL] Database file not found: {db_path}")
    sys.exit(1)

# Connect Vanna to database
vn.connect_to_sqlite(db_path)
print(f"[OK] Vanna connected to {db_path}")

# Get schema information
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [row[0] for row in cursor.fetchall()]

print(f"\nFound {len(tables)} tables: {', '.join(tables)}")

# Train on DDL for each table
print("\nTraining Vanna on database schema...")

for table in tables:
    # Get CREATE TABLE statement
    cursor.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table}'")
    ddl = cursor.fetchone()[0]

    # Train on DDL
    vn.train(ddl=ddl)
    print(f"  [OK] Trained on {table} schema")

    # Get sample data
    cursor.execute(f"SELECT * FROM {table} LIMIT 3")
    rows = cursor.fetchall()
    cursor.execute(f"PRAGMA table_info({table})")
    columns = [row[1] for row in cursor.fetchall()]

    # Add documentation with sample data
    sample_str = f"Sample data from {table}:\n"
    for row in rows[:2]:
        sample_str += f"  {dict(zip(columns, row))}\n"

    vn.train(documentation=sample_str)
    print(f"  [OK] Trained on {table} sample data")

# Train on common business concepts
print("\nTraining on business concepts...")

business_concepts = [
    {
        "documentation": """
        Business Concept: Revenue
        Definition: Total revenue is calculated as SUM(order_items.unit_price * order_items.quantity)
        The orders table contains order-level information, while order_items contains the line items.
        To calculate total revenue, join orders with order_items and sum the line item totals.
        """
    },
    {
        "documentation": """
        Business Concept: Customer Orders
        Customers are in the 'customers' table with id, first_name, last_name, email.
        Orders are in the 'orders' table with customer_id as foreign key.
        To get customer orders, JOIN customers and orders ON customers.id = orders.customer_id
        """
    },
    {
        "documentation": """
        Business Concept: Product Catalog
        Products are in the 'products' table with category_id linking to 'categories' table.
        Each product has: name, price, stock_quantity, sku (unique identifier).
        Categories have: name and description fields.
        """
    }
]

for concept in business_concepts:
    vn.train(**concept)
    print(f"  [OK] Trained on business concept")

# Train on example queries
print("\nTraining on example queries...")

example_queries = [
    {
        "question": "How many customers are there?",
        "sql": "SELECT COUNT(*) as customer_count FROM customers"
    },
    {
        "question": "Show me all product categories",
        "sql": "SELECT * FROM categories ORDER BY name"
    },
    {
        "question": "What is the total revenue?",
        "sql": "SELECT SUM(unit_price * quantity) as total_revenue FROM order_items"
    },
    {
        "question": "List all orders with customer names",
        "sql": """
        SELECT o.id, o.order_date, o.total_amount, c.first_name, c.last_name
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        ORDER BY o.order_date DESC
        LIMIT 10
        """
    },
    {
        "question": "Which products are low in stock?",
        "sql": "SELECT name, stock_quantity FROM products WHERE stock_quantity < 10 ORDER BY stock_quantity"
    }
]

for example in example_queries:
    vn.train(**example)
    print(f"  [OK] Trained on: {example['question'][:50]}...")

conn.close()

print("\n" + "="*80)
print("VANNA TRAINING COMPLETE!")
print("="*80)
print(f"""
[OK] Schema trained: {len(tables)} tables
[OK] Business concepts: {len(business_concepts)} concepts
[OK] Example queries: {len(example_queries)} queries

The Chat interface is now ready to answer questions about the test database!

Test with these questions:
  - "How many customers do we have?"
  - "What's the total revenue?"
  - "Show me recent orders"
  - "Which products are bestsellers?"
  - "List all product categories"
""")

# Test a query to verify
print("\nTesting Vanna with a sample query...")
test_question = "How many customers are in the database?"
print(f"\nQuestion: {test_question}")

sql = vn.generate_sql(test_question)
print(f"Generated SQL: {sql}")

result = vn.run_sql(sql)
print(f"Result: {result}")

print("\n[OK] Vanna is working! Ready to use the Chat interface.")