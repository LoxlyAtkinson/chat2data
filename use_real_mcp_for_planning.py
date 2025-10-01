"""
Using REAL Sequential Thinking MCP for Project Planning

This demonstrates the ACTUAL Sequential Thinking MCP being used
for comprehensive TODO and test planning. The MCP displays thinking
visually and tracks the thought process.

NO SIMULATION - This calls the real Docker container.
"""

import asyncio
import sys
from datetime import datetime
from pathlib import Path

# Ensure UTF-8 output
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking


async def plan_with_real_mcp():
    """
    Use REAL Sequential Thinking MCP to plan Chat2Data project.

    The MCP will display thoughts in formatted boxes (visual output).
    The function return contains metadata for tracking.
    """

    print("="*80)
    print("COMPREHENSIVE TODO & TEST PLANNING")
    print("Using REAL Sequential Thinking MCP (Docker: mcp/sequentialthinking)")
    print("="*80)
    print()

    # Define all 15 thinking steps
    thoughts = [
        # PHASE 1: User Journey Analysis (5 thoughts)
        {
            "num": 1,
            "total": 15,
            "thought": "Analyze Chat2Data user journey from first-time user to power user. Identify stages: (1) Registration/Setup - user configures API keys and database, (2) Data Discovery - user scans folders for data files, (3) Learning/Training - user trains Vanna on schema and examples, (4) Query Execution - user asks natural language questions, (5) Result Analysis - user verifies and corrects answers. What are critical success factors at each stage?"
        },
        {
            "num": 2,
            "total": 15,
            "thought": "For Registration/Setup TODOs: Settings page needs (P0-Critical) API key validation, database connection testing, encrypted storage, settings persistence. Current state: Settings page exists but lacks validation. Priority order: encryption first (security), then validation (usability), then persistence (reliability). Estimated total: 8 hours."
        },
        {
            "num": 3,
            "total": 15,
            "thought": "For Data Discovery TODOs: Data Sources page has basic folder scanning (lines 47-80). Needs enhancement: (P0) schema extraction from SQLite, database connection workflow. (P1) automatic relationship detection, data profiling, file preview. Current scan_folder() works but doesn't extract schema. Priority: schema extraction is MVP blocker. Estimated: 5 hours P0, 11 hours P1."
        },
        {
            "num": 4,
            "total": 15,
            "thought": "For Learning/Training TODOs: train_vanna_on_test_db.py exists but not integrated into UI. Learning Mode page needs: (P0) UI integration with progress indicator, DDL extraction and display, training verification with test query. (P1) knowledge base inspection, documentation training UI, execution-based verification. The infrastructure exists, just needs UI connection. Estimated: 6 hours P0, 10 hours P1."
        },
        {
            "num": 5,
            "total": 15,
            "thought": "For Query Execution TODOs: Chat page is FULLY IMPLEMENTED (lines 279-326) - this is major finding! The ask_question() integration exists, 3-tab interface works, CSV export works. Remaining work is all P1 enhancements: visualization auto-detection, answer verification panel, correction learning loop, query history. MVP is actually complete here! Estimated P1 work: 14 hours."
        },

        # PHASE 2: Component Test Lists (4 thoughts)
        {
            "num": 6,
            "total": 15,
            "thought": "Settings page test list: (Functional) API provider selection with validation, API key save/load, model selection, connection testing, settings persistence across sessions. (Security) API key not in logs, not in screenshots, encrypted at rest. (Edge cases) invalid keys, empty keys, timeout scenarios. Total: 10 functional + 3 security + 3 edge case = 16 tests."
        },
        {
            "num": 7,
            "total": 15,
            "thought": "Data Sources page test list: (Functional) scan valid/invalid paths, recursive vs non-recursive, file type filtering, select/deselect files, bulk actions, recent paths. (Edge cases) empty folder, large folder 1000+ files, special characters in paths, permission denied. Current: 34 UI tests pass. Need: 10 functional + 4 edge case = 14 tests focused on data discovery."
        },
        {
            "num": 8,
            "total": 15,
            "thought": "Learning Mode test list: (Training) DDL training, documentation training, example query training, test_ecommerce.db full training (5 tables, 50 customers, 23 products). (Verification) training status check, knowledge base inspection, test query after training. (Errors) invalid DDL, duplicate training, empty input. Need: 5 training + 3 verification + 3 error = 11 tests. Ground truth: 'How many customers?' must return 50."
        },
        {
            "num": 9,
            "total": 15,
            "thought": "Chat page test list (THE CORE): (Simple) count queries for 5 tables. (Aggregations) total revenue $40,319.79, average order $258.46. (Joins) customers with orders, products by category. (Complex) top customers by spend, revenue by category, monthly trends. (Errors) ambiguous query, unknown table, SQL syntax error. (UI) example queries, CSV export, SQL copy, clear chat, tab switching. Total: 5+3+3+3+5+7 = 26 tests with ground truth comparison."
        },

        # PHASE 3: Re-test Comparison Strategy (3 thoughts)
        {
            "num": 10,
            "total": 15,
            "thought": "Re-test determinism analysis: Sources of variance in identical test runs: (Expected/Acceptable) LLM temperature>0 causes different SQL syntax but same results, API response time varies 50-200%, ChromaDB vector search floating point variations. (Concerning/Unacceptable) database state changes between runs, UI race conditions, test framework errors. Mitigation: set temperature=0, use read-only DB, add explicit waits."
        },
        {
            "num": 11,
            "total": 15,
            "thought": "Re-test comparison methodology: For UI tests require exact match (elements, text, navigation). For query accuracy tests compare results not syntax - use semantic SQL equivalence (parse to AST, normalize, compare) then dataframe equality (sort both, compare row count and values with float tolerance 0.01). Screenshots allow 5% pixel difference. Execution time variance ±50% acceptable. Log all differences with classification: FAIL vs WARNING vs INFO."
        },
        {
            "num": 12,
            "total": 15,
            "thought": "Re-test implementation: (1) TestResultStorage class saves JSON with timestamp, SQL, results, screenshots, execution time. (2) Comparison script loads run1 and run2, compares SQL semantically, compares dataframes, diffs screenshots, generates JSON+HTML reports. (3) Statistical analysis for 10 runs calculates SQL variance (how many unique SQLs), result consistency (100% match?), execution time mean/stddev. (4) Automated dashboard shows pass rates over time."
        },

        # PHASE 4: Security & Best Practices (2 thoughts)
        {
            "num": 13,
            "total": 15,
            "thought": "Security vulnerabilities: (CRITICAL) API key exposure - currently in session_state, logs, screenshots, plaintext SQLite. Risk: attacker gains OpenAI/Anthropic access, financial cost. Mitigation: encrypt with Fernet, use system keyring, mask in UI, never log. (HIGH) SQL injection via LLM - Vanna could generate DROP TABLE. Mitigation: validate SQL allows only SELECT, read-only connection, query timeout. (MEDIUM) File system access - scanning /etc or C:\\Windows. Mitigation: whitelist allowed directories, sandbox process."
        },
        {
            "num": 14,
            "total": 15,
            "thought": "Best practices checklist: (Code Quality) add type hints to all functions, comprehensive error handling with try/except/finally, structured logging with context, constants for magic numbers, extract complex logic into small functions. (Testing) 80%+ code coverage, test edge cases, visual verification with screenshots, ground truth comparison, CI/CD automation. (Performance) cache frequent lookups with lru_cache, async operations, lazy loading, monitor execution time. (UX) loading states, actionable error messages, contextual help, keyboard shortcuts, confirmation dialogs."
        },

        # PHASE 5: Integrated Action Plan (1 thought)
        {
            "num": 15,
            "total": 15,
            "thought": "4-week sprint plan synthesis: Week 1 CRITICAL PATH - train Vanna, verify with ground truth (50 customers), implement Settings P0 TODOs (API validation, connection test, persistence, encryption), run 39 tests (34 UI + 5 Chat). Week 2 TEST FRAMEWORK - build re-test comparison, run 10 iterations, statistical analysis, HTML reports. Week 3 SECURITY+FEATURES - API key encryption, SQL injection prevention, Data Sources schema extraction, Learning Mode UI integration. Week 4 PRODUCTION - visualization auto-detection, answer verification, query history, code quality review, user guide, deploy to staging. Success: 95%+ query accuracy, 100% re-test result consistency, 0 critical vulnerabilities, <3s response time."
        }
    ]

    print("EXECUTING 15 SEQUENTIAL THINKING STEPS...")
    print("(Each step calls the REAL MCP Docker container)")
    print()

    mcp_call_count = 0
    successful_calls = 0

    for thought_data in thoughts:
        print(f"\n{'='*80}")
        print(f"STEP {thought_data['num']}/{thought_data['total']}")
        print(f"{'='*80}")

        try:
            # Call REAL Sequential Thinking MCP
            result = await call_sequential_thinking(
                thought=thought_data['thought'],
                thought_number=thought_data['num'],
                total_thoughts=thought_data['total'],
                next_thought_needed=(thought_data['num'] < thought_data['total'])
            )

            mcp_call_count += 1

            # MCP returns metadata for tracking
            if result and hasattr(result, 'content') and result.content:
                import json
                metadata = json.loads(result.content[0].text)
                print(f"\n[MCP METADATA] Thought {metadata['thoughtNumber']}/{metadata['totalThoughts']}")
                print(f"[MCP METADATA] Next thought needed: {metadata['nextThoughtNeeded']}")
                print(f"[MCP METADATA] History length: {metadata['thoughtHistoryLength']}")
                successful_calls += 1

            # Short delay between calls
            await asyncio.sleep(0.5)

        except Exception as e:
            print(f"\n[ERROR] MCP call failed: {e}")
            import traceback
            traceback.print_exc()

    print(f"\n{'='*80}")
    print("SEQUENTIAL THINKING COMPLETE")
    print(f"{'='*80}")
    print(f"Total MCP Calls: {mcp_call_count}")
    print(f"Successful: {successful_calls}")
    print(f"Failed: {mcp_call_count - successful_calls}")
    print()
    print("NOTE: The actual 'thinking' is displayed in the formatted boxes above.")
    print("The MCP container (mcp/sequentialthinking) processes each thought and")
    print("displays it visually. The return value contains tracking metadata.")
    print()
    print("COMPREHENSIVE TODO & TEST PLAN has been documented in:")
    print("  - COMPREHENSIVE_TODO_AND_TEST_PLAN.md")
    print()
    print(f"{'='*80}")


async def main():
    """Main entry point"""
    await plan_with_real_mcp()


if __name__ == "__main__":
    asyncio.run(main())
