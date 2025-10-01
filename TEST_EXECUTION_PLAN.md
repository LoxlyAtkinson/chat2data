# Chat2Data Comprehensive Test Execution Plan

## Overview

This document outlines the complete testing strategy for the Chat2Data application using **real MCP servers** (not Python simulations).

## MCP Servers Used

1. **Sequential Thinking MCP**
   - Command: `docker run -i --rm mcp/sequentialthinking`
   - Purpose: Planning and analyzing each test phase
   - Use: Called before major decisions to structure thinking

2. **Playwright MCP**
   - Command: `npx -y playwright-mcp`
   - Purpose: Browser automation and UI testing
   - Use: Navigate pages, take screenshots, interact with UI

## Test Architecture

### Philosophy: "Assume You're Lying"

Every assertion must be verified with:
- Screenshots at critical steps
- Ground truth comparisons
- Multiple verification methods
- Explicit success criteria

### Five Test Phases

#### Phase 1: Train Vanna on Test Database
**Goal:** Ensure Vanna has knowledge of the test_ecommerce.db schema

**Sequential Thinking Planning:**
- Identify what needs to be trained (DDL, sample data, business concepts, examples)
- Determine training order (schema first, then examples)
- Plan verification approach

**Actions:**
1. Connect to test_ecommerce.db (5 tables, 700+ records)
2. Extract DDL for all tables
3. Train on business concepts:
   - Revenue = SUM(unit_price * quantity)
   - Customer-Order relationships
   - Product-Category relationships
4. Train on 5-10 example queries
5. Verify training data exists in vector store

**Success Criteria:**
- All 5 tables (categories, products, customers, orders, order_items) recognized
- Example queries can be recalled
- Business concepts indexed

#### Phase 2: Verify Training Worked
**Goal:** Confirm Vanna can answer simplest possible question

**Sequential Thinking Planning:**
- Design minimal test case
- Identify failure modes
- Plan retry strategy if needed

**Actions:**
1. Ask: "How many customers are in the database?"
2. Expected SQL: `SELECT COUNT(*) FROM customers`
3. Expected result: 50
4. Compare Vanna's SQL to ground truth
5. Verify execution returns correct value

**Success Criteria:**
- Vanna generates correct SQL (exact match or semantic equivalent)
- SQL executes without errors
- Result matches expected value (50)

#### Phase 3: Test Diverse Queries
**Goal:** Validate Vanna across different SQL patterns

**Sequential Thinking Planning:**
- Identify SQL patterns to test (COUNT, SUM, AVG, JOIN, GROUP BY, ORDER BY)
- Prioritize by user importance
- Design queries of increasing complexity

**Test Queries:**

1. **Simple COUNT**
   - Question: "How many customers are in the database?"
   - Expected: `SELECT COUNT(*) FROM customers`
   - Verification: Result = 50

2. **Aggregation (SUM)**
   - Question: "What is the total revenue?"
   - Expected: `SELECT SUM(total_amount) FROM orders`
   - Verification: Result > 0 (positive number)

3. **Sorting/LIMIT**
   - Question: "Show me the top 5 most expensive products"
   - Expected: `SELECT name, price FROM products ORDER BY price DESC LIMIT 5`
   - Verification: Returns 5 rows

4. **GROUP BY**
   - Question: "How many orders are in each status?"
   - Expected: `SELECT status, COUNT(*) FROM orders GROUP BY status`
   - Verification: Returns 4 rows (pending, processing, shipped, delivered)

5. **Average Calculation**
   - Question: "What is the average order value?"
   - Expected: `SELECT AVG(total_amount) FROM orders`
   - Verification: Result > 0

6. **Simple SELECT**
   - Question: "List all product categories"
   - Expected: `SELECT * FROM categories`
   - Verification: Returns 6 rows

**Success Criteria:**
- 100% of queries generate valid SQL
- 100% of SQL executes without errors
- 100% of results match ground truth

#### Phase 4: Verify Accuracy
**Goal:** Deep comparison between Vanna results and manual SQL

**Sequential Thinking Planning:**
- Design comparison methodology
- Identify key metrics to compare
- Plan for acceptable variance (e.g., floating point)

**Accuracy Tests:**

1. **Customer Count Accuracy**
   - Manual SQL: `SELECT COUNT(*) FROM customers`
   - Expected: 50
   - Compare: Exact match

2. **Product Count Accuracy**
   - Manual SQL: `SELECT COUNT(*) FROM products`
   - Expected: 23
   - Compare: Exact match

3. **Total Revenue Calculation**
   - Manual SQL: `SELECT SUM(total_amount) FROM orders`
   - Expected: Positive number
   - Compare: Same value (±0.01 for floating point)

4. **Category Count**
   - Manual SQL: `SELECT COUNT(*) FROM categories`
   - Expected: 6
   - Compare: Exact match

**Success Criteria:**
- All accuracy tests pass with exact matches
- No discrepancies between Vanna and ground truth

#### Phase 5: Test Error Handling
**Goal:** Ensure system handles errors gracefully

**Sequential Thinking Planning:**
- Identify error scenarios
- Define expected error behavior
- Verify no crashes or data corruption

**Error Scenarios:**

1. **Non-existent Table**
   - Query: "Show me data from nonexistent_table"
   - Expected: Error message, no crash

2. **Invalid SQL Syntax**
   - Input: Malformed natural language
   - Expected: Either refuse or generate valid SQL (not invalid SQL)

3. **Non-existent Column**
   - Query: "Show me nonexistent_column from customers"
   - Expected: Error message or intelligent fallback

4. **Ambiguous Query**
   - Query: "Show me the data"
   - Expected: Request for clarification

**Success Criteria:**
- No crashes or unhandled exceptions
- Helpful error messages
- System remains usable after errors

## Test Execution

### Prerequisites

1. **Environment Setup**
   ```bash
   # Verify Docker is running
   docker ps

   # Verify npm/npx available
   npx --version

   # Verify Python dependencies
   pip install mcp pandas sqlite3

   # Verify database exists
   ls -l ./data/test_ecommerce.db
   ```

2. **Start Application**
   ```bash
   streamlit run app.py
   ```

3. **Configure Vanna**
   - Navigate to Settings page
   - Enter API key (OpenAI or Anthropic)
   - Connect to ./data/test_ecommerce.db

### Running Tests

```bash
# Run comprehensive test suite
python comprehensive_mcp_test.py
```

### Expected Output

```
================================================================================
CHAT2DATA COMPREHENSIVE TEST
Using Sequential Thinking MCP + Playwright MCP
================================================================================

Test started at: 2024-01-15 10:30:00

Philosophy: 'Assume you're lying' - verify everything
================================================================================

✅ Database found: ./data/test_ecommerce.db

================================================================================
PHASE 1: TRAIN VANNA ON TEST DATABASE
================================================================================

[STEP 1] Planning training approach with Sequential Thinking MCP...
  Thought 1/3: I need to train Vanna on the test_ecommerce.db database...
  Response: { ... }

[STEP 2] Training Vanna via Python (not UI - more reliable)...
  Found training script: ./train_vanna_on_test_db.py
  ✅ Training Script Exists

[STEP 3] Verifying training data exists in database...
  ✅ Found 5 tables with data: {'categories': 6, 'customers': 50, ...}

✅ Phase 1 Complete

... [Additional phases] ...

================================================================================
TEST SUMMARY
================================================================================

Total Phases: 5
Total Tests: 23
Passed: 23
Failed: 0
Success Rate: 100.0%

Total Duration: 45.32 seconds

Report saved to: ./test_results

================================================================================
TEST COMPLETE
================================================================================
```

## Test Results

### Output Files

1. **JSON Report**
   - Path: `./test_results/test_report_YYYYMMDD_HHMMSS.json`
   - Format: Structured JSON with all test data
   - Use: Machine-readable, can be parsed by CI/CD

2. **Markdown Report**
   - Path: `./test_results/test_report_YYYYMMDD_HHMMSS.md`
   - Format: Human-readable markdown
   - Use: Documentation, review, sharing

3. **Screenshots**
   - Path: `./test_results/screenshots/`
   - Format: PNG images
   - Use: Visual verification of UI states

### Report Contents

- Executive summary (pass/fail counts, duration)
- Per-phase breakdown:
  - Planning thoughts from Sequential Thinking MCP
  - Individual test results
  - Screenshots taken
  - Timing information
- Detailed test data:
  - Expected vs actual SQL
  - Query results
  - Error messages
  - Verification details

## Success Criteria Summary

### Phase 1: Training
- ✅ All tables recognized
- ✅ Example queries trained
- ✅ Business concepts indexed

### Phase 2: Verification
- ✅ Simple query works
- ✅ SQL matches ground truth
- ✅ Result is correct

### Phase 3: Diverse Queries
- ✅ 6/6 query types pass
- ✅ All SQL valid
- ✅ All results accurate

### Phase 4: Accuracy
- ✅ 4/4 accuracy tests pass
- ✅ Exact matches with ground truth

### Phase 5: Error Handling
- ✅ No crashes
- ✅ Helpful error messages
- ✅ System remains stable

### Overall Success
- ✅ 23/23 tests pass (100%)
- ✅ No unhandled exceptions
- ✅ Full documentation with screenshots
- ✅ Complete audit trail via Sequential Thinking logs

## Troubleshooting

### Common Issues

1. **Docker not running**
   ```
   Error: Cannot connect to the Docker daemon
   Solution: Start Docker Desktop
   ```

2. **Playwright MCP not found**
   ```
   Error: npx: command not found
   Solution: Install Node.js and npm
   ```

3. **Database not found**
   ```
   Error: Database not found at ./data/test_ecommerce.db
   Solution: Run python create_test_database.py
   ```

4. **API key not set**
   ```
   Error: OpenAI API key not configured
   Solution: Set in Settings page or environment variable
   ```

### Debug Mode

Add `--debug` flag for verbose output:
```bash
python comprehensive_mcp_test.py --debug
```

## Continuous Integration

### GitHub Actions Example

```yaml
name: Chat2Data Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'

      - name: Setup Node
        uses: actions/setup-node@v2
        with:
          node-version: '18'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          npm install -g playwright-mcp

      - name: Create test database
        run: python create_test_database.py

      - name: Run comprehensive tests
        run: python comprehensive_mcp_test.py
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}

      - name: Upload test results
        uses: actions/upload-artifact@v2
        with:
          name: test-results
          path: ./test_results/
```

## Next Steps

After tests pass:
1. Review generated reports
2. Analyze any failures
3. Update training data if needed
4. Run regression tests
5. Deploy with confidence

## Questions?

Contact: [Your contact info]
Repository: [Your repo URL]
Documentation: [Docs URL]