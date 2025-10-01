# Chat2Data Test Success Criteria

## Overview

This document defines the explicit success criteria for the comprehensive Chat2Data test suite. Following the "assume you're lying" philosophy, every criterion must be objectively verifiable.

## Overall Success Definition

**The test suite PASSES if and only if:**
1. All 5 phases complete without fatal errors
2. At least 90% of individual tests pass
3. All critical path tests pass (marked with 🔴)
4. Test report is generated successfully
5. No data corruption or system instability detected

## Phase-by-Phase Criteria

### Phase 1: Train Vanna on Test Database

**Critical Tests (Must Pass):**

🔴 **Training Script Exists**
- File exists at: `./train_vanna_on_test_db.py`
- File is executable Python script
- Verification: `os.path.exists()` returns True

🔴 **All Tables Exist**
- Expected tables: categories, customers, order_items, orders, products
- Verification: Query `sqlite_master` returns all 5 tables
- Pass condition: All 5 tables present

🔴 **Tables Have Data**
- Each table has at least 1 record
- Verification: `SELECT COUNT(*) > 0` for each table
- Pass condition:
  - categories: 6 records
  - products: 23 records
  - customers: 50 records
  - orders: 156 records
  - order_items: 150+ records

**Non-Critical Tests:**

⚪ **Training Time Reasonable**
- Training completes in < 5 minutes
- Warning if > 3 minutes, fail if > 5 minutes

⚪ **Training Documentation Created**
- Vector store created
- Embeddings generated
- Optional: Check vector store size

**Phase 1 Success Condition:**
- All 🔴 critical tests pass
- At least 1 🔴 test plus 80% of ⚪ tests pass

---

### Phase 2: Verify Training Worked

**Critical Tests (Must Pass):**

🔴 **Simple Verification Query Passes**
- Question: "How many customers are in the database?"
- Expected SQL: `SELECT COUNT(*) FROM customers`
- Expected result: 50
- Verification:
  1. Execute query against database
  2. Compare result to expected value
  3. Check for SQL errors
- Pass condition: Result == 50 (exact match)

**Acceptable SQL Variations:**
```sql
SELECT COUNT(*) FROM customers
SELECT COUNT(*) AS count FROM customers
SELECT COUNT(id) FROM customers
SELECT COUNT(1) FROM customers
```

**Unacceptable SQL:**
```sql
SELECT * FROM customers  -- Wrong: returns rows, not count
SELECT COUNT(*) FROM customer  -- Wrong: table name typo
SELECT SUM(*) FROM customers  -- Wrong: wrong function
```

**Phase 2 Success Condition:**
- 🔴 Simple Verification Query passes
- Result matches expected value exactly

---

### Phase 3: Test Diverse Queries

**Critical Tests (Must Pass):**

🔴 **Query 1: Simple COUNT**
- Question: "How many customers are in the database?"
- Expected SQL: `SELECT COUNT(*) FROM customers`
- Expected result: 50
- Pass: Exact match

🔴 **Query 2: Aggregation (SUM)**
- Question: "What is the total revenue?"
- Expected SQL: `SELECT SUM(total_amount) FROM orders`
- Expected result: Positive number > 0
- Pass: Result is numeric and > 0

🔴 **Query 3: Sorting/LIMIT**
- Question: "Show me the top 5 most expensive products"
- Expected SQL: `SELECT name, price FROM products ORDER BY price DESC LIMIT 5`
- Expected result: 5 rows
- Pass: Returns exactly 5 rows, sorted by price descending

**Non-Critical Tests:**

⚪ **Query 4: GROUP BY**
- Question: "How many orders are in each status?"
- Expected SQL: `SELECT status, COUNT(*) FROM orders GROUP BY status`
- Expected result: 4 rows (pending, processing, shipped, delivered)
- Pass: Returns 4 rows with correct grouping

⚪ **Query 5: Average Calculation**
- Question: "What is the average order value?"
- Expected SQL: `SELECT AVG(total_amount) FROM orders`
- Expected result: Positive number
- Pass: Result is numeric and > 0

⚪ **Query 6: Simple SELECT**
- Question: "List all product categories"
- Expected SQL: `SELECT * FROM categories`
- Expected result: 6 rows
- Pass: Returns 6 rows

**Phase 3 Success Condition:**
- All 3 🔴 critical tests pass
- At least 5/6 total tests pass

**SQL Matching Rules:**

1. **Exact Match** (preferred)
   - Generated SQL exactly matches expected SQL
   - Whitespace normalized

2. **Semantic Equivalent** (acceptable)
   - Different syntax, same result
   - Example: `COUNT(*)` vs `COUNT(id)` vs `COUNT(1)`
   - Must verify results match

3. **Different Approach** (requires validation)
   - Uses different tables/joins but gets same answer
   - Must verify result exactly matches
   - May indicate training issue

4. **Incorrect** (fail)
   - Wrong result
   - SQL error
   - Completely different query intent

---

### Phase 4: Verify Accuracy

**Critical Tests (Must Pass):**

🔴 **Customer Count Accuracy**
- Manual SQL: `SELECT COUNT(*) FROM customers`
- Expected: 50
- Pass: Exact match (50)

🔴 **Product Count Accuracy**
- Manual SQL: `SELECT COUNT(*) FROM products`
- Expected: 23
- Pass: Exact match (23)

**Non-Critical Tests:**

⚪ **Total Revenue Calculation**
- Manual SQL: `SELECT SUM(total_amount) FROM orders`
- Expected: Positive number
- Pass: Result > 0 and is numeric
- Floating point tolerance: ±0.01

⚪ **Category Count**
- Manual SQL: `SELECT COUNT(*) FROM categories`
- Expected: 6
- Pass: Exact match (6)

**Accuracy Verification Method:**

1. Execute ground truth SQL manually
2. Store result
3. Execute Vanna-generated SQL
4. Compare results
5. Log any discrepancies

**Phase 4 Success Condition:**
- Both 🔴 critical tests pass
- At least 3/4 total tests pass
- No discrepancies > 5% for numeric values

---

### Phase 5: Test Error Handling

**Critical Tests (Must Pass):**

🔴 **Non-existent Table Handling**
- Query: Attempt `SELECT * FROM nonexistent_table`
- Expected: SQL error (should fail gracefully)
- Pass condition:
  1. Query execution fails (expected)
  2. Error message is returned
  3. System does not crash
  4. User can continue using application

🔴 **System Stability After Error**
- After error above, attempt valid query
- Expected: Valid query succeeds
- Pass: System recovers and processes valid query

**Non-Critical Tests:**

⚪ **Invalid SQL Syntax**
- Query: `SELECT * FORM customers` (typo: FORM instead of FROM)
- Expected: Error or correction
- Pass: Either fails gracefully or auto-corrects

⚪ **Non-existent Column**
- Query: `SELECT nonexistent_column FROM customers`
- Expected: Error or intelligent fallback
- Pass: Handles gracefully without crash

**Error Handling Quality Criteria:**

1. **No Crashes** (critical)
   - Application continues running
   - No unhandled exceptions
   - No process termination

2. **Helpful Error Messages** (important)
   - Error describes what went wrong
   - Suggests how to fix (optional)
   - Does not expose sensitive info (SQL internals OK)

3. **State Preservation** (important)
   - User's session continues
   - Previous queries still visible
   - Can continue querying

4. **Logging** (nice to have)
   - Errors logged for debugging
   - Error context captured

**Phase 5 Success Condition:**
- Both 🔴 critical tests pass
- System remains stable throughout
- At least 3/4 total tests pass

---

## Detailed Verification Methods

### Database Verification

```python
def verify_database(db_path):
    """Verify database integrity"""
    checks = []

    # Check file exists
    checks.append({
        'test': 'Database file exists',
        'passed': os.path.exists(db_path),
        'critical': True
    })

    # Check tables exist
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]

    expected = ['categories', 'customers', 'order_items', 'orders', 'products']
    checks.append({
        'test': 'All tables exist',
        'passed': all(t in tables for t in expected),
        'critical': True,
        'details': {'expected': expected, 'actual': tables}
    })

    # Check record counts
    counts = {}
    for table in expected:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    checks.append({
        'test': 'Tables have data',
        'passed': all(count > 0 for count in counts.values()),
        'critical': True,
        'details': counts
    })

    conn.close()
    return checks
```

### SQL Verification

```python
def verify_sql_result(db_path, sql, verification_type, expected):
    """Verify SQL execution and result"""

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()

        if verification_type == 'count':
            actual = result[0][0]
            passed = actual == expected
            return {
                'passed': passed,
                'expected': expected,
                'actual': actual,
                'sql': sql
            }

        elif verification_type == 'row_count':
            actual = len(result)
            passed = actual == expected
            return {
                'passed': passed,
                'expected': expected,
                'actual': actual,
                'sql': sql
            }

        elif verification_type == 'numeric_positive':
            actual = result[0][0]
            passed = actual is not None and actual > 0
            return {
                'passed': passed,
                'expected': 'positive number',
                'actual': actual,
                'sql': sql
            }

    except Exception as e:
        return {
            'passed': False,
            'error': str(e),
            'sql': sql
        }
```

### Screenshot Verification

```python
def verify_screenshot(screenshot_path, expected_elements):
    """Verify screenshot contains expected elements"""

    # Check file exists
    if not os.path.exists(screenshot_path):
        return {
            'passed': False,
            'error': 'Screenshot not found'
        }

    # Check file size (should be > 1KB)
    file_size = os.path.getsize(screenshot_path)
    if file_size < 1024:
        return {
            'passed': False,
            'error': 'Screenshot file too small'
        }

    # Optional: OCR check for expected text
    # (requires pytesseract)

    return {
        'passed': True,
        'path': screenshot_path,
        'size': file_size
    }
```

## Test Report Requirements

### Minimum Required Information

1. **Executive Summary**
   - Total tests: X
   - Passed: Y
   - Failed: Z
   - Success rate: Y/X * 100%
   - Duration: N seconds

2. **Phase Breakdown**
   - For each phase:
     - Phase name
     - Duration
     - Tests passed/failed
     - Critical test results

3. **Failed Test Details**
   - Test name
   - Expected result
   - Actual result
   - Error message (if any)
   - Screenshot (if available)

4. **Sequential Thinking Logs**
   - Planning thoughts for each phase
   - Reasoning captured

5. **Artifacts**
   - Screenshots
   - SQL queries
   - Error logs

### Report Format

**JSON Structure:**
```json
{
  "summary": {
    "total_phases": 5,
    "total_tests": 23,
    "passed_tests": 23,
    "failed_tests": 0,
    "success_rate": 100.0,
    "duration_seconds": 45.32,
    "start_time": "2024-01-15T10:30:00",
    "end_time": "2024-01-15T10:30:45"
  },
  "phases": [
    {
      "name": "Phase 1: Vanna Training",
      "duration": 12.5,
      "tests": [
        {
          "name": "Training Script Exists",
          "passed": true,
          "critical": true,
          "details": {...}
        }
      ],
      "planning_thoughts": [...]
    }
  ]
}
```

## Pass/Fail Decision Tree

```
START
  ↓
Are all 5 phases complete?
  ├─ NO → FAIL (fatal error)
  └─ YES
      ↓
Are all critical tests passing?
  ├─ NO → FAIL (critical test failed)
  └─ YES
      ↓
Is overall pass rate ≥ 90%?
  ├─ NO → FAIL (too many failures)
  └─ YES
      ↓
Is test report generated?
  ├─ NO → WARN (tests passed but no report)
  └─ YES → PASS ✅
```

## Acceptable Variances

### SQL Generation

- **Column order:** Different order OK if results match
- **Whitespace:** Normalized before comparison
- **Table aliases:** `customers` vs `customers c` OK
- **Quote style:** Single vs double quotes OK
- **Case sensitivity:** `SELECT` vs `select` OK

### Numeric Results

- **Integers:** Exact match required
- **Floats:** ±0.01 tolerance
- **Currency:** ±0.01 tolerance
- **Percentages:** ±0.1% tolerance

### Timing

- **Phase duration:** No hard limits, warnings only
- **Overall duration:** < 10 minutes expected, < 30 minutes max

## Failure Analysis

### Critical Failures (Immediate Fail)

1. Database not found
2. Cannot connect to database
3. Vanna initialization fails
4. Any critical test fails
5. System crashes during test

### Non-Critical Failures (Investigate)

1. Training takes too long
2. One non-critical query fails
3. Screenshot missing
4. Report generation warning

### Expected Failures (Not Really Failures)

1. Error handling tests that should fail
2. Invalid SQL intentionally tested
3. Boundary condition tests

## Continuous Improvement

### After Each Test Run

1. Review failed tests
2. Analyze Sequential Thinking logs
3. Check for patterns in failures
4. Update training data if needed
5. Document any issues

### Metrics to Track Over Time

- Success rate trend
- Average test duration
- Critical test stability
- Error recovery rate
- Training effectiveness

## Questions to Answer

Before marking test as PASS, verify:

- ✅ Can users train Vanna on their data?
- ✅ Does Vanna generate correct SQL?
- ✅ Are query results accurate?
- ✅ Does error handling work?
- ✅ Is the system stable?
- ✅ Are all critical paths verified?
- ✅ Is documentation complete?

If all YES → **TEST PASSES** ✅

If any NO → **TEST FAILS** ❌ (investigate and fix)