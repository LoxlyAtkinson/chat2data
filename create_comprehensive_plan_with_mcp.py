"""
Create Comprehensive TODO and Test Lists using Sequential Thinking MCP

This script uses the real Sequential Thinking MCP to systematically plan:
1. User Journey analysis and TODO breakdown
2. Component-specific test lists
3. Re-test comparison methodology
4. Security & best practices requirements
5. Comprehensive integrated plan

Author: Claude with Sequential Thinking MCP
Date: 2025-01-XX
"""

import asyncio
import sys
import json
from datetime import datetime
from pathlib import Path

# Ensure UTF-8 output on Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add src to path for MCP utilities
sys.path.insert(0, str(Path(__file__).parent))

from use_mcp_servers import call_sequential_thinking

class ComprehensivePlanner:
    def __init__(self):
        self.mcp_calls = 0
        self.plan = {
            'user_journey': {},
            'component_todos': {},
            'test_lists': {},
            'retest_strategy': {},
            'security': {},
            'timestamp': datetime.now().isoformat()
        }

    async def mcp_think(self, thought: str, step: int, total: int):
        """Use Sequential Thinking MCP"""
        print(f"\n{'='*80}")
        print(f"MCP CALL #{step}/{total}")
        print(f"{'='*80}")
        print(f"THOUGHT: {thought}")

        result = await call_sequential_thinking(
            thought=thought,
            thought_number=step,
            total_thoughts=total,
            next_thought_needed=(step < total)
        )

        self.mcp_calls += 1

        # Extract content - result.content is a list of TextContent objects
        if result and hasattr(result, 'content') and result.content:
            content = result.content[0].text if hasattr(result.content[0], 'text') else str(result.content[0])
            print(f"\nMCP RESPONSE:\n{content}\n")
            return content
        return ""

    async def phase1_user_journey_analysis(self):
        """Phase 1: Analyze user journey and create TODO list"""
        print("\n" + "="*80)
        print("PHASE 1: USER JOURNEY ANALYSIS & TODO LIST")
        print("="*80)

        # Step 1: Identify user journey stages
        response1 = await self.mcp_think(
            "Analyze the Chat2Data application user journey. Identify all stages from first-time user to power user: (1) Registration/Setup, (2) Data Discovery, (3) Learning/Training, (4) Query Execution, (5) Result Analysis. What are the key actions and requirements at each stage?",
            1, 15
        )
        self.plan['user_journey']['stages'] = response1

        # Step 2: Registration/Setup TODOs
        response2 = await self.mcp_think(
            "For Registration/Setup stage: What TODOs are needed? Consider: API key configuration (OpenAI/Anthropic/Ollama), database connection setup, initial Vanna configuration, Settings page validation. List specific implementation tasks with priorities (P0=critical, P1=important, P2=nice-to-have).",
            2, 15
        )
        self.plan['component_todos']['registration_setup'] = response2

        # Step 3: Data Discovery TODOs
        response3 = await self.mcp_think(
            "For Data Discovery stage (Data Sources page): What TODOs are needed? Consider: folder scanning, file type detection, schema extraction, automatic relationship detection, data profiling. The scan_folder function exists (lines 47-80 in Data_Sources.py) - what enhancements are needed?",
            3, 15
        )
        self.plan['component_todos']['data_discovery'] = response3

        # Step 4: Learning/Training TODOs
        response4 = await self.mcp_think(
            "For Learning/Training stage (Learning Mode page): What TODOs are needed? Consider: DDL training, documentation training, example query training, knowledge graph visualization, execution-based verification. We have train_vanna_on_test_db.py - what additional features are needed?",
            4, 15
        )
        self.plan['component_todos']['learning_training'] = response4

        # Step 5: Query Execution TODOs
        response5 = await self.mcp_think(
            "For Query Execution stage (Chat page): The chat interface is FULLY implemented (lines 279-326 in Chat.py). What TODOs remain? Consider: visualization auto-detection, answer verification panel, correction learning loop, query history, query optimization suggestions.",
            5, 15
        )
        self.plan['component_todos']['query_execution'] = response5

    async def phase2_component_test_lists(self):
        """Phase 2: Create component-specific test lists"""
        print("\n" + "="*80)
        print("PHASE 2: COMPONENT-SPECIFIC TEST LISTS")
        print("="*80)

        # Step 6: Settings Page Tests
        response6 = await self.mcp_think(
            "Create comprehensive test list for Settings page (pages/4_⚙️_Settings.py). Consider: (1) API provider selection, (2) API key validation, (3) Model selection, (4) Database connection testing, (5) Settings persistence, (6) Error handling for invalid keys. List specific test cases with expected results.",
            6, 15
        )
        self.plan['test_lists']['settings_page'] = response6

        # Step 7: Data Sources Page Tests
        response7 = await self.mcp_think(
            "Create comprehensive test list for Data Sources page (pages/1_📁_Data_Sources.py). Consider: (1) Folder path validation, (2) Recursive vs non-recursive scanning, (3) File type filtering, (4) File selection/deselection, (5) Bulk actions (select all, clear all), (6) Recent paths functionality. Test with valid/invalid paths, empty folders, large folders.",
            7, 15
        )
        self.plan['test_lists']['data_sources_page'] = response7

        # Step 8: Learning Mode Tests
        response8 = await self.mcp_think(
            "Create comprehensive test list for Learning Mode page (pages/2_🎓_Learning_Mode.py). Consider: (1) DDL extraction and training, (2) Documentation training, (3) Example query training, (4) Training status verification, (5) Knowledge base inspection, (6) Training errors. Include tests for the actual Vanna training process using test_ecommerce.db (50 customers, 23 products, 156 orders).",
            8, 15
        )
        self.plan['test_lists']['learning_mode_page'] = response8

        # Step 9: Chat Interface Tests
        response9 = await self.mcp_think(
            "Create comprehensive test list for Chat page (pages/3_💬_Chat.py). The interface is FULLY implemented with ask_question() integration (line 301). Test categories: (1) Simple queries ('How many customers?'), (2) Aggregations ('Total revenue?'), (3) Joins ('List customers with orders'), (4) Complex analytics, (5) Error handling (ambiguous questions, SQL errors), (6) UI functionality (example queries, clear chat, CSV export, SQL copy). Include ground truth comparisons.",
            9, 15
        )
        self.plan['test_lists']['chat_page'] = response9

    async def phase3_retest_comparison_strategy(self):
        """Phase 3: Define re-test comparison methodology"""
        print("\n" + "="*80)
        print("PHASE 3: RE-TEST COMPARISON STRATEGY")
        print("="*80)

        # Step 10: Determinism analysis
        response10 = await self.mcp_think(
            "Analyze what could cause Test Run 1 and Test Run 2 (identical tests) to produce different results in Chat2Data. Consider: (1) LLM non-determinism (temperature, sampling), (2) ChromaDB vector search variations, (3) Database state changes, (4) UI timing/race conditions, (5) Network/API variability. Which differences are acceptable vs concerning?",
            10, 15
        )
        self.plan['retest_strategy']['determinism_analysis'] = response10

        # Step 11: Comparison methodology
        response11 = await self.mcp_think(
            "Design re-test comparison methodology. For each test: (1) What to compare (SQL generated, results returned, execution time, UI state), (2) How to compare (exact match, semantic equivalence, result set equality), (3) Acceptable variance thresholds, (4) How to log differences, (5) When to flag as failure vs warning. Create specific comparison rules for UI tests vs query accuracy tests.",
            11, 15
        )
        self.plan['retest_strategy']['comparison_methodology'] = response11

        # Step 12: Implementation approach
        response12 = await self.mcp_think(
            "How to implement re-test comparison? Consider: (1) Test result storage format (JSON with timestamps, SQL, results, screenshots), (2) Diff generation (text diff for SQL, set comparison for results), (3) Automated comparison script, (4) Visual diff reports, (5) Statistical analysis (if 10 runs, what's the variance?). Provide concrete implementation steps.",
            12, 15
        )
        self.plan['retest_strategy']['implementation'] = response12

    async def phase4_security_and_best_practices(self):
        """Phase 4: Security & best practices checklist"""
        print("\n" + "="*80)
        print("PHASE 4: SECURITY & BEST PRACTICES")
        print("="*80)

        # Step 13: Security vulnerabilities
        response13 = await self.mcp_think(
            "Identify security vulnerabilities in Chat2Data. Consider: (1) API key exposure (st.session_state, logs, screenshots), (2) SQL injection (Vanna generates SQL from user input), (3) Database access control, (4) File system access (Data Sources scanning), (5) LLM prompt injection attacks. Rate each risk (Critical/High/Medium/Low) and suggest mitigations.",
            13, 15
        )
        self.plan['security']['vulnerabilities'] = response13

        # Step 14: Best practices checklist
        response14 = await self.mcp_think(
            "Create best practices checklist for Chat2Data. Categories: (1) Code quality (error handling, logging, type hints), (2) Testing (coverage, edge cases, visual verification), (3) Performance (query optimization, caching, async operations), (4) User experience (loading states, error messages, help text), (5) Documentation (code comments, user guides, API docs). Prioritize improvements.",
            14, 15
        )
        self.plan['security']['best_practices'] = response14

    async def phase5_integrated_plan(self):
        """Phase 5: Synthesize comprehensive integrated plan"""
        print("\n" + "="*80)
        print("PHASE 5: COMPREHENSIVE INTEGRATED PLAN")
        print("="*80)

        # Step 15: Final synthesis
        response15 = await self.mcp_think(
            "Synthesize all analysis into prioritized action plan. Group TODOs into: (1) Critical Path (must-have for MVP), (2) Important (needed for production), (3) Enhancement (nice-to-have). For testing, group into: (1) Smoke tests (basic functionality), (2) Integration tests (component interactions), (3) Accuracy tests (ground truth comparison), (4) Security tests. Create 4-week sprint plan with weekly goals.",
            15, 15
        )
        self.plan['integrated_plan'] = response15

    async def generate_reports(self):
        """Generate comprehensive reports"""
        print("\n" + "="*80)
        print("GENERATING REPORTS")
        print("="*80)

        # Save JSON report
        json_path = Path(__file__).parent / 'comprehensive_plan.json'
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.plan, f, indent=2, ensure_ascii=False)
        print(f"✓ JSON report saved: {json_path}")

        # Generate markdown report
        md_path = Path(__file__).parent / 'COMPREHENSIVE_PLAN.md'
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write("# Chat2Data: Comprehensive TODO and Test Plan\n\n")
            f.write(f"**Generated:** {self.plan['timestamp']}\n\n")
            f.write(f"**MCP Calls:** {self.mcp_calls}\n\n")
            f.write("---\n\n")

            # User Journey
            f.write("## 1. User Journey Analysis\n\n")
            f.write(self.plan['user_journey'].get('stages', 'No data') + "\n\n")

            # Component TODOs
            f.write("## 2. Component-Specific TODOs\n\n")
            f.write("### 2.1 Registration/Setup\n\n")
            f.write(self.plan['component_todos'].get('registration_setup', 'No data') + "\n\n")
            f.write("### 2.2 Data Discovery\n\n")
            f.write(self.plan['component_todos'].get('data_discovery', 'No data') + "\n\n")
            f.write("### 2.3 Learning/Training\n\n")
            f.write(self.plan['component_todos'].get('learning_training', 'No data') + "\n\n")
            f.write("### 2.4 Query Execution\n\n")
            f.write(self.plan['component_todos'].get('query_execution', 'No data') + "\n\n")

            # Test Lists
            f.write("## 3. Comprehensive Test Lists\n\n")
            f.write("### 3.1 Settings Page Tests\n\n")
            f.write(self.plan['test_lists'].get('settings_page', 'No data') + "\n\n")
            f.write("### 3.2 Data Sources Page Tests\n\n")
            f.write(self.plan['test_lists'].get('data_sources_page', 'No data') + "\n\n")
            f.write("### 3.3 Learning Mode Tests\n\n")
            f.write(self.plan['test_lists'].get('learning_mode_page', 'No data') + "\n\n")
            f.write("### 3.4 Chat Page Tests\n\n")
            f.write(self.plan['test_lists'].get('chat_page', 'No data') + "\n\n")

            # Re-test Strategy
            f.write("## 4. Re-Test Comparison Strategy\n\n")
            f.write("### 4.1 Determinism Analysis\n\n")
            f.write(self.plan['retest_strategy'].get('determinism_analysis', 'No data') + "\n\n")
            f.write("### 4.2 Comparison Methodology\n\n")
            f.write(self.plan['retest_strategy'].get('comparison_methodology', 'No data') + "\n\n")
            f.write("### 4.3 Implementation\n\n")
            f.write(self.plan['retest_strategy'].get('implementation', 'No data') + "\n\n")

            # Security
            f.write("## 5. Security & Best Practices\n\n")
            f.write("### 5.1 Security Vulnerabilities\n\n")
            f.write(self.plan['security'].get('vulnerabilities', 'No data') + "\n\n")
            f.write("### 5.2 Best Practices Checklist\n\n")
            f.write(self.plan['security'].get('best_practices', 'No data') + "\n\n")

            # Integrated Plan
            f.write("## 6. Integrated Action Plan\n\n")
            f.write(self.plan.get('integrated_plan', 'No data') + "\n\n")

            f.write("---\n\n")
            f.write(f"**Total MCP Calls:** {self.mcp_calls}\n")
            f.write("**Status:** Complete\n")

        print(f"✓ Markdown report saved: {md_path}")
        print(f"\n{'='*80}")
        print("REPORTS GENERATED SUCCESSFULLY")
        print(f"{'='*80}")

async def main():
    print("="*80)
    print("COMPREHENSIVE TODO AND TEST PLAN GENERATION")
    print("Using Real Sequential Thinking MCP")
    print("="*80)

    planner = ComprehensivePlanner()

    try:
        # Execute all phases
        await planner.phase1_user_journey_analysis()
        await planner.phase2_component_test_lists()
        await planner.phase3_retest_comparison_strategy()
        await planner.phase4_security_and_best_practices()
        await planner.phase5_integrated_plan()

        # Generate reports
        await planner.generate_reports()

        print(f"\n{'='*80}")
        print("SUCCESS!")
        print(f"{'='*80}")
        print(f"Total MCP Calls: {planner.mcp_calls}")
        print("Reports generated:")
        print("  - comprehensive_plan.json")
        print("  - COMPREHENSIVE_PLAN.md")
        print(f"{'='*80}")

    except Exception as e:
        print(f"\n{'='*80}")
        print("ERROR!")
        print(f"{'='*80}")
        print(f"Exception: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())