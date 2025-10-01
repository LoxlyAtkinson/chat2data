# Quick Start: Running Chat2Data Comprehensive Tests

## TL;DR - Just Run It!

```bash
# 1. Make sure prerequisites are met
docker ps  # Verify Docker is running
npx --version  # Verify npm/npx available

# 2. Create test database (if not exists)
python create_test_database.py

# 3. Run comprehensive tests
python comprehensive_mcp_test.py
```

That's it! The test will:
- Use Sequential Thinking MCP to plan each phase
- Use Playwright MCP for browser automation
- Test all 5 phases automatically
- Generate comprehensive report

## Prerequisites Check

### 1. Docker (for Sequential Thinking MCP)

```bash
# Check Docker is running
docker ps

# Test Sequential Thinking MCP
docker run -i --rm mcp/sequentialthinking
# (Press Ctrl+C to exit)
```

**If Docker not working:**
- Windows: Start Docker Desktop
- Mac: Start Docker Desktop
- Linux: `sudo systemctl start docker`

### 2. Node.js/npm (for Playwright MCP)

```bash
# Check npm/npx available
npx --version

# Test Playwright MCP
npx -y playwright-mcp
# (Press Ctrl+C to exit)
```

**If npm not working:**
- Download from: https://nodejs.org/
- Or use nvm: `nvm install node`

### 3. Python Dependencies

```bash
# Install required packages
pip install mcp pandas streamlit vanna openai anthropic chromadb
```

### 4. Test Database

```bash
# Create test database (takes ~10 seconds)
python create_test_database.py

# Verify it exists
ls -l ./data/test_ecommerce.db
```

**Expected output:**
```
Test E-Commerce Database Created Successfully!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tables Created:
  • categories: 6 records
  • products: 23 records
  • customers: 50 records
  • orders: 156 records
  • order_items: 467 records
```

## Running the Tests

### Option 1: Full Test Suite (Recommended)

```bash
python comprehensive_mcp_test.py
```

**What happens:**
1. Checks database exists
2. Runs Phase 1: Train Vanna (uses Sequential Thinking to plan)
3. Runs Phase 2: Verify training (simple test)
4. Runs Phase 3: Diverse queries (6 different query types)
5. Runs Phase 4: Accuracy verification (ground truth comparison)
6. Runs Phase 5: Error handling
7. Generates comprehensive report

**Expected duration:** 1-2 minutes

**Expected output:**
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
  ...

✅ Phase 1 Complete

[... more phases ...]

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
```

### Option 2: Quick Smoke Test

If you just want to verify things work:

```bash
python -c "
import sqlite3
import os

db_path = './data/test_ecommerce.db'
if not os.path.exists(db_path):
    print('❌ Database not found')
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) FROM customers')
count = cursor.fetchone()[0]
conn.close()

if count == 50:
    print('✅ Quick test passed: 50 customers found')
else:
    print(f'❌ Quick test failed: Expected 50, got {count}')
"
```

## Understanding Test Results

### Success Example

```
================================================================================
TEST SUMMARY
================================================================================

Total Phases: 5
Total Tests: 23
Passed: 23
Failed: 0
Success Rate: 100.0%
```

**What this means:**
- ✅ All 5 phases completed
- ✅ All 23 individual tests passed
- ✅ System is working correctly
- ✅ Safe to use in production

### Failure Example

```
================================================================================
TEST SUMMARY
================================================================================

Total Phases: 5
Total Tests: 23
Passed: 20
Failed: 3
Success Rate: 87.0%
```

**What to do:**
1. Check test report: `./test_results/test_report_*.md`
2. Look for "❌ FAIL" entries
3. Review failed test details
4. Common fixes:
   - Training data needs update
   - API key issue
   - Database corruption

## Test Report Location

After running tests, find reports here:

```
./test_results/
├── test_report_20240115_103045.json   # Machine-readable
├── test_report_20240115_103045.md     # Human-readable
└── screenshots/                        # Visual evidence
    ├── phase1_training.png
    ├── phase2_verification.png
    └── ...
```

### Reading the Markdown Report

Open `test_report_*.md` in any markdown viewer:

```markdown
# Chat2Data Comprehensive Test Report

**Generated:** 2024-01-15 10:30:45
**Duration:** 45.32 seconds

## Summary
- Total Phases: 5
- Total Tests: 23
- Passed: 23
- Failed: 0
- Success Rate: 100.0%

## Phase: Phase 1: Vanna Training

**Duration:** 12.5 seconds

### Planning (Sequential Thinking MCP)

**Thought:** I need to train Vanna on the test_ecommerce.db database...

```json
{
  "analysis": "...",
  "next_step": "..."
}
```

### Tests

- ✅ PASS Training Script Exists
- ✅ PASS All Tables Exist
- ✅ PASS Tables Have Data

[... more content ...]
```

## Troubleshooting

### Problem: "Docker not running"

```
Error: Cannot connect to the Docker daemon
```

**Fix:**
- Windows/Mac: Open Docker Desktop
- Linux: `sudo systemctl start docker`
- Verify: `docker ps` shows running containers

### Problem: "npx command not found"

```
Error: npx: command not found
```

**Fix:**
1. Install Node.js: https://nodejs.org/
2. Verify: `node --version` and `npm --version`
3. Try again: `npx --version`

### Problem: "Database not found"

```
Error: Database not found at ./data/test_ecommerce.db
```

**Fix:**
```bash
python create_test_database.py
```

### Problem: "Import Error: No module named 'mcp'"

```
ImportError: No module named 'mcp'
```

**Fix:**
```bash
pip install mcp
```

### Problem: "Tests hang or timeout"

**Possible causes:**
1. Docker container not responding
   - Fix: `docker restart $(docker ps -q)`
2. Network issue with npm
   - Fix: Check internet connection
3. Database locked
   - Fix: Close any SQLite browsers/tools

### Problem: "All tests fail"

**Check these:**
1. Database has data: `python -c "import sqlite3; print(sqlite3.connect('./data/test_ecommerce.db').execute('SELECT COUNT(*) FROM customers').fetchone())"`
2. Docker works: `docker run hello-world`
3. npm works: `npx cowsay "test"`
4. Python version: `python --version` (should be 3.8+)

## Advanced Usage

### Running Specific Phases

Edit `comprehensive_mcp_test.py` to comment out phases:

```python
# Phase 1: Train Vanna
await phase1_train_vanna(results, db_path, base_url)

# Phase 2: Verify Training
await phase2_verify_training(results, db_path)

# Phase 3: Test Diverse Queries (comment out to skip)
# await phase3_test_diverse_queries(results, db_path)

# Phase 4: Verify Accuracy
# await phase4_verify_accuracy(results, db_path)

# Phase 5: Test Error Handling
# await phase5_test_error_handling(results, db_path)
```

### Debug Mode

Add print statements to see what's happening:

```python
# At top of comprehensive_mcp_test.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Custom Database

Test with your own database:

```python
# In comprehensive_mcp_test.py, change:
db_path = "./data/test_ecommerce.db"

# To:
db_path = "./data/YOUR_DATABASE.db"
```

## Integration with CI/CD

### GitHub Actions

Create `.github/workflows/test.yml`:

```yaml
name: Chat2Data Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      docker:
        image: docker:dind
        options: --privileged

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

      - name: Create test database
        run: python create_test_database.py

      - name: Run tests
        run: python comprehensive_mcp_test.py

      - name: Upload results
        uses: actions/upload-artifact@v2
        if: always()
        with:
          name: test-results
          path: ./test_results/
```

## Next Steps

After tests pass:

1. **Review Report**
   - Open `./test_results/test_report_*.md`
   - Check all phases passed
   - Review Sequential Thinking logs

2. **Verify Screenshots**
   - Look at `./test_results/screenshots/`
   - Ensure UI looks correct

3. **Run Manual Test**
   - Start app: `streamlit run app.py`
   - Navigate to Chat page
   - Try a query: "How many customers?"

4. **Deploy with Confidence**
   - Tests passing = system working
   - All critical paths verified
   - Error handling tested

## Getting Help

### Check Documentation

- `TEST_EXECUTION_PLAN.md` - Detailed test plan
- `SUCCESS_CRITERIA.md` - What defines success
- `COMPREHENSIVE_MCP_TEST.md` - This file

### Common Questions

**Q: How long should tests take?**
A: 1-2 minutes normally, up to 5 minutes if slow network

**Q: Can I run tests without Streamlit running?**
A: Most tests yes, but Playwright tests need Streamlit at http://localhost:8501

**Q: Are tests destructive?**
A: No, tests use `./data/test_ecommerce.db` (read-only for tests)

**Q: Can I run tests in parallel?**
A: Not recommended - Sequential Thinking MCP needs sequential execution

**Q: What if one phase fails?**
A: Test continues to next phase, all results in report

### Still Need Help?

1. Check the full logs in test report
2. Review error messages carefully
3. Try running each prerequisite check manually
4. Check GitHub Issues for similar problems

## Success Checklist

Before considering tests "passing":

- [ ] All prerequisites installed
- [ ] Test database created
- [ ] All 5 phases complete
- [ ] Success rate ≥ 90%
- [ ] Test report generated
- [ ] No critical test failures
- [ ] Screenshots captured
- [ ] Ready to deploy!

---

**Happy Testing!** 🚀

If tests pass, your Chat2Data application is ready for production use.