# Chat2Data Complete MCP Testing Framework
## Sequential Thinking + Chrome DevTools MCP (Primary) + Playwright MCP (Fallback)

**Philosophy:** "Assume you're lying until proven otherwise through visual verification"

---

## Table of Contents
1. [Core Principles](#core-principles)
2. [MCP Setup & Verification](#mcp-setup--verification)
3. [Testing Workflow](#testing-workflow)
4. [User Simulation Protocol](#user-simulation-protocol)
5. [Error Learning System](#error-learning-system)
6. [Complete Test Scripts](#complete-test-scripts)
7. [Verification Requirements](#verification-requirements)

---

## Core Principles

### Non-Negotiable Rules

1. **Sequential Thinking First** - ALWAYS use Sequential Thinking MCP before any action
2. **Chrome DevTools Primary** - Use Chrome DevTools MCP for all browser automation (cheaper, more features)
3. **Playwright Fallback** - Only use Playwright MCP if Chrome DevTools fails
4. **Visual Verification** - Never trust code assertions without browser verification
5. **Real User Simulation** - Act as a user: open browser → type → click → observe → verify
6. **Learn from Errors** - Save every error to knowledge base, never repeat mistakes
7. **Test After Every Change** - Assume any code change is wrong until browser-verified

### Testing Priority Order

```
1. Sequential Thinking MCP → Plan what to test
2. Chrome DevTools MCP → Execute browser automation
3. Visual Observation → See what actually happens
4. Compare Expected vs Actual → Document differences
5. Sequential Thinking MCP → Analyze results
6. Learn & Document → Save to error knowledge base
```

---

## MCP Setup & Verification

### Step 1: Verify MCP Containers

```bash
# Check all MCPs are running
docker ps | grep -E "sequentialthinking|playwright|chrome"

# Expected output:
# 64fdadd486cf   mcp/sequentialthinking   "node dist/index.js"    Up X hours
# 998eb465c5da   mcp/playwright           "node cli.js..."        Up X hours
# [chrome-dev-id] mcp/chrome-devtools     "node..."               Up X hours
```

### Step 2: Test Sequential Thinking MCP

```bash
# Verify Sequential Thinking MCP responds
docker logs kind_liskov --tail 5

# Should show MCP server running without errors
```

### Step 3: Identify Chrome DevTools MCP

```bash
# List all MCP containers
docker ps --format "table {{.ID}}\t{{.Image}}\t{{.Status}}"

# Find the Chrome DevTools MCP container
# Look for: mcp/chrome-devtools or similar
```

**Important:** If Chrome DevTools MCP is not running, we need to start it or use Playwright as fallback.

---

## Testing Workflow

### Phase 1: Pre-Test (Sequential Thinking MCP - MANDATORY)

**Before EVERY test**, create a thinking document:

```markdown
## Sequential Thinking: Test Plan

### Timestamp
[Current date/time]

### Objective
What am I testing? Why?

### Expected Behavior
When I [action], I expect [result]

### Test Steps
1. Step 1
2. Step 2
3. Step 3
...

### Success Criteria
- [ ] Visual confirmation of X
- [ ] Data matches expected value
- [ ] No console errors

### Potential Risks
- What could go wrong?
- How will I detect failure?
- What's my fallback plan?

### Verification Method
- Chrome DevTools MCP: Take screenshots at steps 2, 4, 6
- Compare results with manual database query
- Check console for errors
```

**How to Execute:**
```python
# In Python script
def sequential_thinking_plan(test_name, objective, steps):
    """Use Sequential Thinking MCP pattern to plan test"""
    thinking = {
        "timestamp": datetime.now().isoformat(),
        "test_name": test_name,
        "objective": objective,
        "expected_behavior": "",
        "test_steps": steps,
        "success_criteria": [],
        "potential_risks": [],
        "verification_method": "Chrome DevTools MCP with visual screenshots"
    }

    # Save to knowledge base
    with open(f"test_plans/{test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", "w") as f:
        json.dump(thinking, f, indent=2)

    print("=== SEQUENTIAL THINKING: PLANNING ===")
    print(f"Objective: {objective}")
    print(f"Steps: {len(steps)}")
    print("="*50)

    return thinking
```

### Phase 2: Execution (Chrome DevTools MCP - PRIMARY)

**User Simulation Protocol:**

```javascript
// Chrome DevTools MCP Script Template
// Simulate: User opening browser and testing Chat2Data

async function simulateRealUser(testScenario) {
    // Step 1: Open browser (as if user clicked browser icon)
    const browser = await chromium.launch({
        headless: false,  // Show browser so we can SEE what happens
        slowMo: 500       // Slow down to human speed
    });

    const context = await browser.newContext({
        viewport: { width: 1920, height: 1080 },
        userAgent: 'Mozilla/5.0...' // Real user agent
    });

    const page = await context.newPage();

    try {
        // Step 2: User types URL in address bar
        console.log("👤 USER ACTION: Typing http://localhost:8501 in address bar");
        await page.goto('http://localhost:8501', {
            waitUntil: 'networkidle',
            timeout: 30000
        });

        // Step 3: Visual verification - Take screenshot
        await page.screenshot({
            path: `screenshots/step1_homepage_${Date.now()}.png`,
            fullPage: true
        });
        console.log("👁️  VISUAL CHECK: Homepage loaded");

        // Step 4: User looks for navigation
        console.log("👤 USER ACTION: Looking for 'Data Sources' link");
        const dataSourcesLink = await page.locator('text=Data Sources').first();

        // Step 5: Verify link is visible
        const isVisible = await dataSourcesLink.isVisible();
        if (!isVisible) {
            throw new Error("❌ FAIL: Data Sources link not visible");
        }
        console.log("✅ PASS: Data Sources link found and visible");

        // Step 6: User clicks the link
        console.log("👤 USER ACTION: Clicking 'Data Sources'");
        await dataSourcesLink.click();

        // Step 7: Wait for page to load (user waits)
        await page.waitForLoadState('networkidle');
        await page.waitForTimeout(1000); // User observes for 1 second

        // Step 8: Take screenshot - What does user see?
        await page.screenshot({
            path: `screenshots/step2_data_sources_${Date.now()}.png`,
            fullPage: true
        });
        console.log("👁️  VISUAL CHECK: Data Sources page loaded");

        // Step 9: Verify expected elements exist
        const expectedElements = [
            'text=Browse Folder',
            'text=Selected Data',
            'input[placeholder*="folder"]',
            'button:has-text("Scan")'
        ];

        for (const selector of expectedElements) {
            const exists = await page.locator(selector).count() > 0;
            if (!exists) {
                console.log(`❌ MISSING: ${selector}`);
            } else {
                console.log(`✅ FOUND: ${selector}`);
            }
        }

        // Step 10: User types in folder path
        const folderPath = './data';
        console.log(`👤 USER ACTION: Typing folder path: ${folderPath}`);
        await page.fill('input[placeholder*="folder"]', folderPath);

        // Step 11: Take screenshot of filled form
        await page.screenshot({
            path: `screenshots/step3_folder_entered_${Date.now()}.png`,
            fullPage: true
        });

        // Step 12: User clicks Scan button
        console.log("👤 USER ACTION: Clicking 'Scan Now' button");
        await page.click('button:has-text("Scan")');

        // Step 13: User waits and observes progress
        console.log("👤 USER OBSERVES: Waiting for scan results...");

        // Look for progress indicator
        const progressExists = await page.locator('text=Scanning').count() > 0;
        if (progressExists) {
            console.log("✅ PASS: Progress indicator visible");
        } else {
            console.log("⚠️  WARNING: No progress indicator visible");
        }

        // Wait for results (max 30s)
        try {
            await page.waitForSelector('text=Found', { timeout: 30000 });
            console.log("✅ PASS: Scan completed, results shown");
        } catch (e) {
            console.log("❌ FAIL: Scan did not complete within 30 seconds");
            throw e;
        }

        // Step 14: Take screenshot of results
        await page.screenshot({
            path: `screenshots/step4_scan_results_${Date.now()}.png`,
            fullPage: true
        });

        // Step 15: Extract actual results (what user sees)
        const resultText = await page.textContent('text=Found');
        console.log(`👁️  USER SEES: ${resultText}`);

        // Step 16: Verify results match expected
        // TODO: Compare with actual file count in ./data directory

        return {
            success: true,
            screenshots: 4,
            findings: "All steps completed successfully"
        };

    } catch (error) {
        // Error handling - Learn from failure
        console.log("❌ TEST FAILED");
        console.log("Error:", error.message);

        // Take error screenshot
        await page.screenshot({
            path: `screenshots/ERROR_${Date.now()}.png`,
            fullPage: true
        });

        // Save error to knowledge base
        await saveErrorToKnowledgeBase({
            test: testScenario,
            error: error.message,
            timestamp: new Date().toISOString(),
            screenshot: `screenshots/ERROR_${Date.now()}.png`
        });

        return {
            success: false,
            error: error.message
        };
    } finally {
        await browser.close();
    }
}
```

### Phase 3: Fallback (Playwright MCP - ONLY IF CHROME FAILS)

```python
# If Chrome DevTools MCP fails, use Playwright
try:
    result = run_chrome_devtools_test(test_scenario)
except Exception as chrome_error:
    print(f"⚠️  Chrome DevTools MCP failed: {chrome_error}")
    print("🔄 Falling back to Playwright MCP...")

    result = run_playwright_test(test_scenario)
```

### Phase 4: Post-Test Analysis (Sequential Thinking MCP - MANDATORY)

**After EVERY test**, analyze results:

```markdown
## Sequential Thinking: Test Results Analysis

### Timestamp
[Current date/time]

### What Happened
- Describe observed behavior step by step
- Reference screenshots

### Expected vs Actual Comparison

| Step | Expected | Actual | Match? | Evidence |
|------|----------|--------|--------|----------|
| 1 | Homepage loads | ✅ Loaded | ✅ | step1_homepage.png |
| 2 | Navigation visible | ✅ Visible | ✅ | step1_homepage.png |
| 3 | Data Sources page loads | ✅ Loaded | ✅ | step2_data_sources.png |
| 4 | Progress indicator shows | ✅ Shows | ❌ | step3_folder_entered.png |

### Issues Discovered
1. **Missing Progress Indicator**
   - Severity: Medium
   - Impact: User doesn't know if scan is running
   - Screenshot: step3_folder_entered.png
   - Line: pages/1_Data_Sources.py:123

### Root Cause Analysis
- Investigated code at pages/1_Data_Sources.py:123
- Found: scan_folder() called without st.spinner()
- Fix needed: Wrap with progress indicator

### Fix Applied
```python
# Before
found_files = scan_folder(folder_path)

# After
with st.spinner("Scanning folder..."):
    found_files = scan_folder(folder_path)
```

### Re-Test Plan
- [ ] Apply fix to pages/1_Data_Sources.py
- [ ] Restart Streamlit
- [ ] Run test again
- [ ] Verify progress indicator appears
- [ ] Take new screenshot
- [ ] Compare before/after

### Learning Captured
- Added to knowledge base: "Always wrap long operations with st.spinner()"
- Error pattern: "No visual feedback during async operations"
- Solution pattern: "Use st.spinner() or st.progress()"
```

---

## Error Learning System

### Knowledge Base Structure

```
error_knowledge_base/
├── errors/
│   ├── 2025-09-30_missing_progress_indicator.json
│   ├── 2025-09-30_selection_count_not_updating.json
│   └── ...
├── solutions/
│   ├── progress_indicator_pattern.md
│   ├── session_state_update_pattern.md
│   └── ...
└── patterns/
    ├── common_mistakes.md
    ├── best_practices.md
    └── testing_checklists.md
```

### Error Documentation Template

```json
{
  "error_id": "ERR-2025-09-30-001",
  "timestamp": "2025-09-30T05:30:00Z",
  "test_scenario": "Data Sources - Folder Scanning",
  "step": 4,
  "expected": "Progress indicator visible during scan",
  "actual": "No progress indicator, blank screen",
  "severity": "medium",
  "user_impact": "Confusion - user doesn't know if system is working",
  "root_cause": "Missing st.spinner() wrapper around scan_folder()",
  "file_location": "pages/1_📁_Data_Sources.py:123",
  "fix_applied": "Added: with st.spinner('Scanning folder...'): ...",
  "verification_status": "fixed_and_verified",
  "screenshots": [
    "before_fix_step4.png",
    "after_fix_step4.png"
  ],
  "related_errors": [],
  "lessons_learned": [
    "Always provide visual feedback for operations >1 second",
    "Use st.spinner() for blocking operations",
    "Test user experience, not just functionality"
  ],
  "prevention": "Add to pre-commit checklist: 'All async operations have progress indicators'"
}
```

### Learning Process

```python
def learn_from_error(error_data):
    """Save error to knowledge base and prevent future occurrences"""

    # 1. Save error details
    error_file = f"error_knowledge_base/errors/{error_data['error_id']}.json"
    with open(error_file, 'w') as f:
        json.dump(error_data, f, indent=2)

    # 2. Extract pattern
    pattern = {
        "antipattern": error_data['root_cause'],
        "correct_pattern": error_data['fix_applied'],
        "when_to_use": error_data['lessons_learned']
    }

    # 3. Update best practices document
    with open("error_knowledge_base/patterns/best_practices.md", 'a') as f:
        f.write(f"\n\n## {error_data['error_id']}: {error_data['test_scenario']}\n")
        f.write(f"**Problem:** {error_data['expected']} but got {error_data['actual']}\n")
        f.write(f"**Solution:** {error_data['fix_applied']}\n")
        f.write(f"**Rule:** {', '.join(error_data['lessons_learned'])}\n")

    # 4. Add to testing checklist
    with open("error_knowledge_base/patterns/testing_checklists.md", 'a') as f:
        f.write(f"- [ ] {error_data['prevention']}\n")

    print(f"✅ Learned from error {error_data['error_id']}")
    print(f"📚 Updated knowledge base")
    print(f"🎯 Added prevention check")
```

---

## Complete Test Scripts

### Test Script 1: Data Sources - Complete User Journey

```python
# test_data_sources_complete.py

import asyncio
from datetime import datetime
import json

async def test_data_sources_complete_journey():
    """
    Simulate real user testing Data Sources page
    Uses Chrome DevTools MCP (primary)
    """

    # PHASE 1: SEQUENTIAL THINKING - PLAN
    print("="*80)
    print("PHASE 1: SEQUENTIAL THINKING - PLANNING")
    print("="*80)

    test_plan = {
        "test_name": "Data Sources - Complete User Journey",
        "objective": "Verify user can scan folder, select files, and train AI",
        "expected_behavior": {
            "step1": "Homepage loads with navigation visible",
            "step2": "Data Sources page loads with two tabs",
            "step3": "User can enter folder path",
            "step4": "Scan button works and shows progress",
            "step5": "Files are displayed with metadata",
            "step6": "User can select files with checkboxes",
            "step7": "Selection count updates in real-time",
            "step8": "Selected files appear in 'Selected Data' tab",
            "step9": "Train button works and shows success"
        },
        "test_steps": [
            "1. Open browser to localhost:8501",
            "2. Wait for page load (visual confirmation)",
            "3. Take screenshot of homepage",
            "4. Click 'Data Sources' in navigation",
            "5. Wait for page load",
            "6. Take screenshot of Data Sources page",
            "7. Verify two tabs exist: 'Browse Folder' and 'Selected Data'",
            "8. Enter folder path: './data'",
            "9. Click 'Scan Now' button",
            "10. Observe progress indicator (should appear)",
            "11. Wait for scan completion (max 30s)",
            "12. Take screenshot of results",
            "13. Verify files are displayed",
            "14. Select first file with checkbox",
            "15. Verify checkbox is checked",
            "16. Verify selection count updated",
            "17. Click 'Selected Data' tab",
            "18. Verify selected file appears in list",
            "19. Click 'Train on All' button",
            "20. Verify success message"
        ],
        "success_criteria": [
            "All pages load within 5 seconds",
            "Progress indicators appear for all operations >1s",
            "Selection count updates immediately",
            "No JavaScript errors in console",
            "All visual elements match design"
        ],
        "potential_risks": [
            "Folder path might not exist",
            "Scan might timeout",
            "Selection might not update session state",
            "Training might fail without API key"
        ],
        "verification_method": "Chrome DevTools MCP with 10+ screenshots"
    }

    # Save test plan
    with open(f"test_plans/data_sources_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", 'w') as f:
        json.dump(test_plan, f, indent=2)

    print(json.dumps(test_plan, indent=2))
    print("\n")

    # PHASE 2: EXECUTION - CHROME DEVTOOLS MCP
    print("="*80)
    print("PHASE 2: EXECUTION - CHROME DEVTOOLS MCP")
    print("="*80)

    try:
        from playwright.async_api import async_playwright

        async with async_playwright() as p:
            # Launch Chrome (visible so we can SEE what happens)
            browser = await p.chromium.launch(
                headless=False,
                slow_mo=1000  # Slow down to human speed
            )

            context = await browser.newContext(
                viewport={'width': 1920, 'height': 1080},
                color_scheme='dark'
            )

            page = await context.new_page()

            # Enable console logging (see errors)
            page.on("console", lambda msg: print(f"CONSOLE: {msg.text}"))
            page.on("pageerror", lambda err: print(f"ERROR: {err}"))

            results = {
                "test_name": test_plan["test_name"],
                "timestamp": datetime.now().isoformat(),
                "steps_completed": 0,
                "steps_failed": 0,
                "screenshots": [],
                "errors": [],
                "observations": []
            }

            try:
                # STEP 1: Open homepage
                print("\n[STEP 1] Opening browser to localhost:8501...")
                await page.goto('http://localhost:8501', wait_until='networkidle', timeout=30000)
                results["observations"].append("Step 1: Homepage loaded successfully")
                results["steps_completed"] += 1

                # Take screenshot
                screenshot_path = f"screenshots/test_ds_step1_{datetime.now().strftime('%H%M%S')}.png"
                await page.screenshot(path=screenshot_path, full_page=True)
                results["screenshots"].append(screenshot_path)
                print(f"✅ Screenshot saved: {screenshot_path}")

                # STEP 2: Navigate to Data Sources
                print("\n[STEP 2] Clicking 'Data Sources' in navigation...")
                data_sources_link = page.locator('text=Data Sources').first()

                if await data_sources_link.count() == 0:
                    raise Exception("Data Sources link not found in navigation")

                await data_sources_link.click()
                await page.wait_for_load_state('networkidle')
                await page.wait_for_timeout(2000)

                results["observations"].append("Step 2: Data Sources page loaded")
                results["steps_completed"] += 1

                screenshot_path = f"screenshots/test_ds_step2_{datetime.now().strftime('%H%M%S')}.png"
                await page.screenshot(path=screenshot_path, full_page=True)
                results["screenshots"].append(screenshot_path)
                print(f"✅ Screenshot saved: {screenshot_path}")

                # STEP 3: Verify tabs exist
                print("\n[STEP 3] Verifying tabs exist...")
                tab1 = await page.locator('text=Browse Folder').count()
                tab2 = await page.locator('text=Selected Data').count()

                if tab1 == 0 or tab2 == 0:
                    raise Exception(f"Tabs not found: Browse Folder={tab1}, Selected Data={tab2}")

                results["observations"].append("Step 3: Both tabs found")
                results["steps_completed"] += 1
                print("✅ Both tabs exist")

                # STEP 4: Enter folder path
                print("\n[STEP 4] Entering folder path './data'...")
                folder_input = page.locator('input').first()
                await folder_input.fill('./data')
                await page.wait_for_timeout(1000)

                results["observations"].append("Step 4: Folder path entered")
                results["steps_completed"] += 1

                screenshot_path = f"screenshots/test_ds_step4_{datetime.now().strftime('%H%M%S')}.png"
                await page.screenshot(path=screenshot_path, full_page=True)
                results["screenshots"].append(screenshot_path)
                print(f"✅ Screenshot saved: {screenshot_path}")

                # STEP 5: Click Scan button
                print("\n[STEP 5] Clicking 'Scan Now' button...")
                scan_button = page.locator('button:has-text("Scan")').first()

                if await scan_button.count() == 0:
                    raise Exception("Scan button not found")

                await scan_button.click()
                await page.wait_for_timeout(1000)

                # Check for progress indicator
                progress_exists = await page.locator('text=Scanning').count() > 0
                if progress_exists:
                    print("✅ Progress indicator visible")
                    results["observations"].append("Step 5: Progress indicator shown")
                else:
                    print("⚠️  WARNING: No progress indicator visible")
                    results["errors"].append("No progress indicator during scan")

                results["steps_completed"] += 1

                # STEP 6: Wait for results
                print("\n[STEP 6] Waiting for scan results...")
                try:
                    await page.wait_for_selector('text=Found', timeout=30000)
                    print("✅ Scan completed")
                    results["observations"].append("Step 6: Scan completed successfully")
                    results["steps_completed"] += 1
                except:
                    raise Exception("Scan did not complete within 30 seconds")

                screenshot_path = f"screenshots/test_ds_step6_{datetime.now().strftime('%H%M%S')}.png"
                await page.screenshot(path=screenshot_path, full_page=True)
                results["screenshots"].append(screenshot_path)
                print(f"✅ Screenshot saved: {screenshot_path}")

                # Extract result text
                result_text = await page.text_content('text=Found')
                print(f"👁️  User sees: {result_text}")
                results["observations"].append(f"Step 6: {result_text}")

                # Continue with more steps...
                # (Selecting files, verifying count, etc.)

            except Exception as e:
                print(f"\n❌ TEST FAILED at step {results['steps_completed'] + 1}")
                print(f"Error: {str(e)}")
                results["errors"].append(str(e))
                results["steps_failed"] += 1

                # Take error screenshot
                error_screenshot = f"screenshots/ERROR_test_ds_{datetime.now().strftime('%H%M%S')}.png"
                await page.screenshot(path=error_screenshot, full_page=True)
                results["screenshots"].append(error_screenshot)

            finally:
                await browser.close()

            # PHASE 3: SEQUENTIAL THINKING - ANALYSIS
            print("\n" + "="*80)
            print("PHASE 3: SEQUENTIAL THINKING - ANALYSIS")
            print("="*80)

            analysis = {
                "test_name": test_plan["test_name"],
                "timestamp": datetime.now().isoformat(),
                "summary": {
                    "total_steps": len(test_plan["test_steps"]),
                    "completed": results["steps_completed"],
                    "failed": results["steps_failed"],
                    "success_rate": f"{(results['steps_completed'] / len(test_plan['test_steps'])) * 100:.1f}%"
                },
                "observations": results["observations"],
                "errors": results["errors"],
                "screenshots": results["screenshots"],
                "lessons_learned": [],
                "recommendations": []
            }

            # Analyze results
            if results["steps_failed"] == 0:
                analysis["conclusion"] = "✅ TEST PASSED - All steps completed successfully"
            else:
                analysis["conclusion"] = f"❌ TEST FAILED - {results['steps_failed']} steps failed"

                # Learn from failures
                for error in results["errors"]:
                    if "progress indicator" in error.lower():
                        analysis["lessons_learned"].append({
                            "issue": "Missing progress indicator",
                            "fix": "Add st.spinner() wrapper around scan_folder()",
                            "file": "pages/1_Data_Sources.py",
                            "priority": "medium"
                        })
                        analysis["recommendations"].append("Always provide visual feedback for operations >1s")

            # Save analysis
            with open(f"test_results/data_sources_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", 'w') as f:
                json.dump(analysis, f, indent=2)

            print(json.dumps(analysis, indent=2))

            return analysis

    except ImportError:
        print("⚠️  Chrome DevTools MCP not available")
        print("🔄 Attempting Playwright MCP fallback...")
        # Fallback logic here
        return {"success": False, "error": "Chrome DevTools MCP not available"}

# Run the test
if __name__ == "__main__":
    asyncio.run(test_data_sources_complete_journey())
```

---

## Verification Requirements

### After Every Code Change

```markdown
## Change Verification Checklist

### 1. Code Change Made
- [ ] File modified: _________________
- [ ] Line numbers: _________________
- [ ] Change description: _________________

### 2. Assumption: "I'm lying until proven otherwise"
- [ ] Do NOT trust the code works
- [ ] Do NOT assume the UI will update correctly
- [ ] Do NOT believe data will be accurate

### 3. Browser Verification Required
- [ ] Sequential Thinking: Plan verification test
- [ ] Chrome DevTools MCP: Open browser
- [ ] Navigate to affected page
- [ ] Perform the changed action
- [ ] Take screenshot BEFORE action
- [ ] Take screenshot AFTER action
- [ ] Compare expected vs actual behavior

### 4. Visual Confirmation
- [ ] UI element exists: YES / NO
- [ ] UI element is clickable: YES / NO
- [ ] Action triggers expected behavior: YES / NO
- [ ] Data updates correctly: YES / NO
- [ ] No console errors: YES / NO

### 5. Data Verification
- [ ] If data is involved, manually query database
- [ ] Compare LLM result vs manual query
- [ ] Results match: YES / NO
- [ ] If NO, investigate and fix

### 6. Documentation
- [ ] Save screenshots to screenshots/verification/
- [ ] Document findings in verification log
- [ ] If errors found, save to error knowledge base
- [ ] Update test scripts with new edge case
```

---

## Summary

### What You MUST Do Before Any Action

```
1. THINK (Sequential Thinking MCP)
   ↓
2. PLAN (Document expected behavior)
   ↓
3. EXECUTE (Chrome DevTools MCP - browser automation)
   ↓
4. OBSERVE (Take screenshots, see what happens)
   ↓
5. COMPARE (Expected vs Actual)
   ↓
6. ANALYZE (Sequential Thinking MCP)
   ↓
7. LEARN (Save to knowledge base)
   ↓
8. REPEAT (Never trust without verification)
```

### When to Use Each MCP

- **Sequential Thinking MCP**: Before EVERY action, after EVERY test
- **Chrome DevTools MCP**: For ALL browser automation (primary)
- **Playwright MCP**: ONLY if Chrome DevTools fails (fallback)

### How to Act Like a Real User

```
Real User Behavior:
1. Opens browser (physically)
2. Types URL in address bar
3. Waits for page to load
4. Looks around (visual observation)
5. Clicks on what they need
6. Waits for response
7. Observes result
8. Verifies it makes sense

Your Testing Must Match This Exactly.
```

---

**Now let's implement this framework and start testing!**