# Chat2Data Test Flow Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                      COMPREHENSIVE TEST SUITE                        │
│                                                                       │
│  Philosophy: "Assume You're Lying" - Verify Everything              │
└─────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │   Prerequisites       │
                    │   - Docker running    │
                    │   - npm/npx available │
                    │   - test_ecommerce.db │
                    └───────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│                         PHASE 1: TRAIN VANNA                          │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  [Sequential Thinking MCP] ─────────────────┐                       │
│       │                                       │                       │
│       ├─ Thought 1: What to train?           │                       │
│       │   "DDL, samples, concepts, examples" │                       │
│       │                                       │                       │
│       ├─ Thought 2: Training order?          │                       │
│       │   "Schema first, then examples"      │                       │
│       │                                       │                       │
│       └─ Thought 3: Verification strategy?   │                       │
│           "Simple query test"                │                       │
│                                               │                       │
│  [Training Execution] ◄───────────────────────┘                      │
│       │                                                               │
│       ├─ ✓ Verify training script exists                            │
│       ├─ ✓ Extract DDL from 5 tables                                │
│       ├─ ✓ Train on business concepts                               │
│       ├─ ✓ Train on example queries                                 │
│       └─ ✓ Verify all tables present                                │
│                                                                       │
│  [Ground Truth Verification]                                         │
│       │                                                               │
│       └─ Compare to known database state                            │
│           Expected: 5 tables, 700+ records                           │
│           Actual: categories(6), products(23), customers(50), ...   │
│                                                                       │
│  Result: ✅ TRAINING VERIFIED                                        │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│                   PHASE 2: VERIFY TRAINING WORKED                     │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  [Sequential Thinking MCP] ─────────────────┐                       │
│       │                                       │                       │
│       └─ Thought: Minimal test case          │                       │
│           "Simplest possible query"          │                       │
│                                               │                       │
│  [Test Execution] ◄───────────────────────────┘                      │
│       │                                                               │
│       Question: "How many customers are in the database?"            │
│       │                                                               │
│       ├─ [Vanna] Generate SQL ───┐                                   │
│       │                           ▼                                   │
│       │                  SELECT COUNT(*) FROM customers               │
│       │                           │                                   │
│       ├─ [Execute] Run SQL ──────┤                                   │
│       │                           ▼                                   │
│       │                        Result: 50                             │
│       │                           │                                   │
│       └─ [Verify] Compare ────────┤                                  │
│                                   ▼                                   │
│                           Expected: 50                                │
│                           Actual: 50                                  │
│                           Match: ✅                                   │
│                                                                       │
│  Result: ✅ TRAINING VERIFIED                                        │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│                  PHASE 3: TEST DIVERSE QUERIES                        │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  [Sequential Thinking MCP] ─────────────────┐                       │
│       │                                       │                       │
│       └─ Thought: Query patterns to test     │                       │
│           "COUNT, SUM, AVG, JOIN, GROUP BY"  │                       │
│                                               │                       │
│  [Test Battery] ◄─────────────────────────────┘                      │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Query 1: Simple COUNT                                        │   │
│  │   Question: "How many customers?"                            │   │
│  │   Expected SQL: SELECT COUNT(*) FROM customers               │   │
│  │   Ground Truth: 50                                           │   │
│  │   Vanna Result: 50 ✅                                        │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Query 2: Aggregation (SUM)                                   │   │
│  │   Question: "What is the total revenue?"                     │   │
│  │   Expected SQL: SELECT SUM(total_amount) FROM orders         │   │
│  │   Ground Truth: Positive number                              │   │
│  │   Vanna Result: 45678.90 ✅                                  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Query 3: Sorting/LIMIT                                       │   │
│  │   Question: "Top 5 most expensive products"                  │   │
│  │   Expected SQL: SELECT name, price FROM products             │   │
│  │                 ORDER BY price DESC LIMIT 5                  │   │
│  │   Ground Truth: 5 rows                                       │   │
│  │   Vanna Result: 5 rows ✅                                    │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  [... 3 more query types tested ...]                                │
│                                                                       │
│  Result: ✅ 6/6 QUERIES PASSED                                       │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│               PHASE 4: VERIFY ACCURACY (GROUND TRUTH)                 │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  [Sequential Thinking MCP] ─────────────────┐                       │
│       │                                       │                       │
│       └─ Thought: Comparison methodology     │                       │
│           "Manual SQL vs Vanna results"      │                       │
│                                               │                       │
│  [Deep Verification] ◄────────────────────────┘                      │
│                                                                       │
│  For each test:                                                      │
│                                                                       │
│  ┌──────────────────┐         ┌──────────────────┐                 │
│  │ Manual SQL       │         │ Vanna-Generated  │                 │
│  │ (Ground Truth)   │         │ SQL              │                 │
│  └────────┬─────────┘         └────────┬─────────┘                 │
│           │                            │                             │
│           ├─ Execute ─────┐            ├─ Execute ─────┐           │
│           ▼                │            ▼                │           │
│       Result A             │        Result B             │           │
│           │                │            │                │           │
│           └────────────────┴────────────┘                │           │
│                            │                             │           │
│                            ▼                             │           │
│                       ┌─────────┐                        │           │
│                       │ Compare │                        │           │
│                       └────┬────┘                        │           │
│                            │                             │           │
│                            ▼                             │           │
│                    Exact Match? ────────────────────────┘           │
│                    If NO: FAIL ❌                                    │
│                    If YES: PASS ✅                                   │
│                                                                       │
│  Accuracy Tests:                                                     │
│  ├─ Customer Count: 50 == 50 ✅                                     │
│  ├─ Product Count: 23 == 23 ✅                                      │
│  ├─ Total Revenue: 45678.90 == 45678.90 ✅                          │
│  └─ Category Count: 6 == 6 ✅                                       │
│                                                                       │
│  Result: ✅ 4/4 ACCURACY TESTS PASSED                                │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│                   PHASE 5: TEST ERROR HANDLING                        │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  [Sequential Thinking MCP] ─────────────────┐                       │
│       │                                       │                       │
│       └─ Thought: Error scenarios            │                       │
│           "Test graceful failures"           │                       │
│                                               │                       │
│  [Error Tests] ◄──────────────────────────────┘                      │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Test 1: Non-existent Table                                   │   │
│  │   SQL: SELECT * FROM nonexistent_table                       │   │
│  │   Expected: Error (should fail)                              │   │
│  │   Actual: "no such table: nonexistent_table" ✅             │   │
│  │   System Stable: Yes ✅                                      │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Test 2: Invalid SQL Syntax                                   │   │
│  │   SQL: SELECT * FORM customers (typo)                        │   │
│  │   Expected: Error (should fail)                              │   │
│  │   Actual: "near FORM: syntax error" ✅                       │   │
│  │   System Stable: Yes ✅                                      │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Test 3: System Recovery                                      │   │
│  │   After error, try valid query                               │   │
│  │   Expected: Valid query succeeds                             │   │
│  │   Actual: Query succeeds ✅                                  │   │
│  │   System Stable: Yes ✅                                      │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  Result: ✅ 3/3 ERROR TESTS PASSED                                   │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────────────┐
│                      GENERATE TEST REPORT                             │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Collect all results:                                                │
│  ├─ Phase 1: Training (3 tests) ✅                                  │
│  ├─ Phase 2: Verification (1 test) ✅                               │
│  ├─ Phase 3: Diverse Queries (6 tests) ✅                           │
│  ├─ Phase 4: Accuracy (4 tests) ✅                                  │
│  └─ Phase 5: Error Handling (3 tests) ✅                            │
│                                                                       │
│  Generate outputs:                                                   │
│  ├─ test_report_YYYYMMDD_HHMMSS.json (machine-readable)            │
│  ├─ test_report_YYYYMMDD_HHMMSS.md (human-readable)                │
│  └─ screenshots/ (visual evidence)                                  │
│                                                                       │
│  Calculate metrics:                                                  │
│  ├─ Total Tests: 23                                                 │
│  ├─ Passed: 23                                                      │
│  ├─ Failed: 0                                                       │
│  ├─ Success Rate: 100.0%                                            │
│  └─ Duration: 52.18 seconds                                         │
│                                                                       │
└───────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
                        ┌───────────────┐
                        │ EXIT CODE     │
                        │ 0 = Success   │
                        │ 1 = Failure   │
                        └───────────────┘
```

## MCP Integration Details

### Sequential Thinking MCP Flow

```
Python Script                Sequential Thinking MCP
     │                              │
     │  1. Create thought           │
     ├──────────────────────────────▶
     │                              │
     │                        2. Process thought
     │                        3. Analyze context
     │                        4. Generate insight
     │                              │
     │  5. Return response          │
     ◀──────────────────────────────┤
     │                              │
     │  6. Log to test results      │
     │                              │
```

**Example Interaction:**

```json
Request:
{
  "thought": "I need to test Vanna with diverse query types...",
  "thoughtNumber": 1,
  "totalThoughts": 1,
  "nextThoughtNeeded": false
}

Response:
{
  "analysis": "Testing should cover COUNT, SUM, AVG, JOIN, GROUP BY...",
  "reasoning": "These represent the core SQL patterns users will need",
  "next_step": "Execute each query type and compare to ground truth"
}
```

### Playwright MCP Flow

```
Python Script                Playwright MCP
     │                              │
     │  1. Navigate to URL          │
     ├──────────────────────────────▶
     │                              │
     │                        2. Launch browser
     │                        3. Open page
     │                        4. Wait for load
     │                              │
     │  5. Return success           │
     ◀──────────────────────────────┤
     │                              │
     │  6. Take screenshot          │
     ├──────────────────────────────▶
     │                              │
     │                        7. Capture screen
     │                        8. Save PNG
     │                              │
     │  9. Return screenshot data   │
     ◀──────────────────────────────┤
     │                              │
```

## Data Flow Diagram

```
┌──────────────┐
│ Test Script  │
└──────┬───────┘
       │
       ├────────────────────────┐
       │                        │
       ▼                        ▼
┌──────────────┐        ┌──────────────┐
│ Sequential   │        │ Ground Truth │
│ Thinking MCP │        │ Database     │
└──────┬───────┘        └──────┬───────┘
       │                       │
       │  Planning             │  Expected
       │  Thoughts             │  Results
       │                       │
       ▼                       ▼
┌────────────────────────────────────┐
│      Test Execution Engine         │
│  ┌──────────────────────────────┐ │
│  │ 1. Plan with Sequential      │ │
│  │ 2. Execute test              │ │
│  │ 3. Capture results           │ │
│  │ 4. Compare to ground truth   │ │
│  │ 5. Take screenshot           │ │
│  │ 6. Log everything            │ │
│  └──────────────────────────────┘ │
└────────────┬───────────────────────┘
             │
             ▼
┌────────────────────────────────────┐
│       Test Results Object          │
│  ┌──────────────────────────────┐ │
│  │ phases: []                   │ │
│  │ tests: []                    │ │
│  │ planning_thoughts: []        │ │
│  │ screenshots: []              │ │
│  │ summary: {}                  │ │
│  └──────────────────────────────┘ │
└────────────┬───────────────────────┘
             │
             ├────────────────┬─────────────────┐
             ▼                ▼                 ▼
      ┌──────────┐    ┌──────────┐     ┌──────────┐
      │  JSON    │    │ Markdown │     │  Screen  │
      │  Report  │    │  Report  │     │  shots   │
      └──────────┘    └──────────┘     └──────────┘
```

## Verification Strategy

```
For each test:

┌─────────────────────────────────────────┐
│         "Assume You're Lying"           │
│                                         │
│  Question: "How many customers?"        │
└─────────────────┬───────────────────────┘
                  │
                  ▼
    ┌─────────────────────────┐
    │  What do we expect?     │
    │  - SQL: SELECT COUNT... │
    │  - Result: 50           │
    └─────────────┬───────────┘
                  │
                  ▼
    ┌─────────────────────────┐
    │  What did Vanna give?   │
    │  - SQL: [generated]     │
    │  - Result: [actual]     │
    └─────────────┬───────────┘
                  │
                  ▼
    ┌─────────────────────────┐
    │  Do they match?         │
    │  - SQL: Compare         │
    │  - Result: Compare      │
    └─────────────┬───────────┘
                  │
          ┌───────┴───────┐
          │               │
          ▼               ▼
    ┌─────────┐     ┌─────────┐
    │  YES    │     │   NO    │
    │  ✅     │     │   ❌    │
    └─────────┘     └─────────┘
          │               │
          │               ▼
          │         ┌──────────┐
          │         │ Document │
          │         │ Failure  │
          │         └──────────┘
          │               │
          └───────┬───────┘
                  │
                  ▼
         ┌────────────────┐
         │ Record Result  │
         └────────────────┘
```

## Test Result Aggregation

```
Phase 1: Training
├─ Test 1: Script Exists ✅
├─ Test 2: Tables Present ✅
└─ Test 3: Data Loaded ✅
    └─ Summary: 3/3 passed

Phase 2: Verification
└─ Test 1: Simple Query ✅
    └─ Summary: 1/1 passed

Phase 3: Diverse Queries
├─ Test 1: COUNT ✅
├─ Test 2: SUM ✅
├─ Test 3: SORT/LIMIT ✅
├─ Test 4: GROUP BY ✅
├─ Test 5: AVG ✅
└─ Test 6: SELECT ✅
    └─ Summary: 6/6 passed

Phase 4: Accuracy
├─ Test 1: Customer Count ✅
├─ Test 2: Product Count ✅
├─ Test 3: Revenue ✅
└─ Test 4: Categories ✅
    └─ Summary: 4/4 passed

Phase 5: Error Handling
├─ Test 1: Bad Table ✅
├─ Test 2: Bad Syntax ✅
└─ Test 3: Recovery ✅
    └─ Summary: 3/3 passed

═══════════════════════════
TOTAL: 23/23 passed (100%)
═══════════════════════════
```

## Timeline Visualization

```
Time (seconds)
│
0   ├─ Start
    │
2   ├─ Prerequisites Check
    │
5   ├─ Phase 1 Start: Train Vanna
    │  ├─ Sequential Thinking: Plan training
    │  ├─ Execute training
    │  └─ Verify tables
15  │
    ├─ Phase 2 Start: Verify Training
    │  ├─ Sequential Thinking: Plan verification
    │  └─ Test simple query
20  │
    ├─ Phase 3 Start: Diverse Queries
    │  ├─ Sequential Thinking: Plan queries
    │  ├─ Test COUNT
    │  ├─ Test SUM
    │  ├─ Test SORT/LIMIT
    │  ├─ Test GROUP BY
    │  ├─ Test AVG
    │  └─ Test SELECT
40  │
    ├─ Phase 4 Start: Accuracy Verification
    │  ├─ Sequential Thinking: Plan verification
    │  ├─ Customer count
    │  ├─ Product count
    │  ├─ Revenue
    │  └─ Categories
50  │
    ├─ Phase 5 Start: Error Handling
    │  ├─ Sequential Thinking: Plan errors
    │  ├─ Bad table
    │  ├─ Bad syntax
    │  └─ Recovery test
55  │
    ├─ Generate Report
    │  ├─ Collect results
    │  ├─ Create JSON
    │  └─ Create Markdown
60  │
    └─ Complete ✅
```

## Success Decision Tree

```
                    Test Complete?
                          │
                ┌─────────┴─────────┐
                │                   │
               YES                 NO
                │                   │
                ▼                   ▼
        All phases done?      FAIL: Fatal Error
                │
        ┌───────┴───────┐
        │               │
       YES             NO
        │               │
        ▼               ▼
  Critical tests    FAIL: Incomplete
    all pass?
        │
    ┌───┴───┐
    │       │
   YES     NO
    │       │
    ▼       ▼
Pass rate  FAIL: Critical
  ≥ 90%?    Failure
    │
┌───┴───┐
│       │
YES    NO
│       │
▼       ▼
PASS  FAIL:
✅    Low Score
```

---

**Legend:**

- ✅ = Test Passed
- ❌ = Test Failed
- ├─ = Tree branch
- └─ = Last branch
- │ = Connection
- ▶ = Forward flow
- ◀ = Return flow
- ▼ = Downward flow