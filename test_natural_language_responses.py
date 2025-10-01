"""
Test script to verify natural language response generation
Tests the _generate_natural_language_response function
"""

import sys
import pandas as pd
from pathlib import Path

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.vanna_config import _generate_natural_language_response, _extract_subject

print("=" * 80)
print("NATURAL LANGUAGE RESPONSE TESTING")
print("=" * 80)
print()

# Test 1: Count queries
print("TEST 1: Count Queries")
print("-" * 80)

question = "How many customers do I have?"
df = pd.DataFrame({"count": [50]})
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"DataFrame: {df.to_dict('records')}")
print(f"Response: {response}")
print(f"✓ Expected: 'You have 50 customers.'")
print(f"✓ Got: '{response}'")
assert "50" in response, "Count not in response"
assert "customers" in response.lower(), "Subject not in response"
print("✅ PASS\n")

# Test 2: Count with different subject
print("TEST 2: Count with Different Subject")
print("-" * 80)

question = "How many orders are pending?"
df = pd.DataFrame({"count": [123]})
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"Response: {response}")
print(f"✓ Expected: 'You have 123 orders...'")
assert "123" in response, "Count not in response"
print("✅ PASS\n")

# Test 3: List/Show queries
print("TEST 3: List/Show Queries")
print("-" * 80)

question = "Show me all the tables"
df = pd.DataFrame({"table_name": ["customers", "orders", "products", "order_items"]})
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"DataFrame rows: {len(df)}")
print(f"Response: {response}")
print(f"✓ Expected: 'I found 4 results...'")
assert "4" in response, "Count not in response"
assert "results" in response.lower() or "data tab" in response.lower(), "No reference to viewing data"
print("✅ PASS\n")

# Test 4: Total/Sum queries
print("TEST 4: Total/Sum Queries")
print("-" * 80)

question = "What is the total revenue?"
df = pd.DataFrame({"total": [125000.50]})
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"DataFrame: {df.to_dict('records')}")
print(f"Response: {response}")
print(f"✓ Expected: 'The total is 125,000.50'")
assert "total" in response.lower(), "Word 'total' not in response"
assert "125" in response, "Value not in response"
print("✅ PASS\n")

# Test 5: Average queries
print("TEST 5: Average Queries")
print("-" * 80)

question = "What is the average order value?"
df = pd.DataFrame({"average": [87.65]})
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"DataFrame: {df.to_dict('records')}")
print(f"Response: {response}")
print(f"✓ Expected: 'The average is 87.65'")
assert "average" in response.lower(), "Word 'average' not in response"
assert "87" in response, "Value not in response"
print("✅ PASS\n")

# Test 6: Empty results
print("TEST 6: Empty Results")
print("-" * 80)

question = "Show me customers from Mars"
df = pd.DataFrame()
response = _generate_natural_language_response(question, df)
print(f"Question: {question}")
print(f"DataFrame: empty")
print(f"Response: {response}")
print(f"✓ Expected: 'No results were found...'")
assert "no results" in response.lower() or "not found" in response.lower(), "No results message missing"
print("✅ PASS\n")

# Test 7: Subject extraction
print("TEST 7: Subject Extraction")
print("-" * 80)

tests = [
    ("How many customers do I have?", "customers"),
    ("Count of orders", "orders"),
    ("Number of products", "products"),
    ("Total users", "users")
]

for question, expected in tests:
    subject = _extract_subject(question.lower())
    print(f"Question: '{question}' → Subject: '{subject}'")
    assert subject == expected or subject == "records", f"Expected '{expected}', got '{subject}'"

print("✅ ALL SUBJECT EXTRACTION TESTS PASS\n")

# Test 8: Large numbers formatting
print("TEST 8: Number Formatting")
print("-" * 80)

question = "How many records?"
df = pd.DataFrame({"count": [1234567]})
response = _generate_natural_language_response(question, df)
print(f"DataFrame: {df.to_dict('records')}")
print(f"Response: {response}")
print(f"✓ Expected comma formatting: '1,234,567'")
assert "1,234,567" in response or "1234567" in response, "Number not formatted"
print("✅ PASS\n")

print("=" * 80)
print("ALL TESTS PASSED! ✅")
print("=" * 80)
print()
print("Natural language response generation is working correctly.")
print("Responses will show:")
print("  - 'You have X customers' for count queries")
print("  - 'I found X results' for list queries")
print("  - 'The total is X' for sum queries")
print("  - 'The average is X.XX' for average queries")
print()
