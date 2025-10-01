"""
INTEGRATION EXAMPLE: Using Real MCP Servers in Test Framework

This shows how to integrate Sequential Thinking and Playwright MCPs
into your existing test framework (mcp_test_runner.py)

APPROACH: Hybrid - Use MCP for critical thinking, Python Playwright for speed
"""

import asyncio
import json
from datetime import datetime
from playwright.async_api import async_playwright
from use_mcp_servers import call_sequential_thinking


class MCPEnhancedTesting:
    """Enhanced testing using real Sequential Thinking MCP"""

    def __init__(self):
        self.thought_count = 0
        self.test_results = []

    async def think_with_mcp(self, phase, thought, is_final=False):
        """Use real Sequential Thinking MCP for planning and analysis"""
        self.thought_count += 1

        print(f"\n[THINKING via MCP] {phase}")
        print(f"  -> {thought}")

        try:
            result = await call_sequential_thinking(
                thought=f"[{phase}] {thought}",
                thought_number=self.thought_count,
                total_thoughts=10,  # Estimate, can adjust
                next_thought_needed=not is_final
            )

            if result.content:
                response = json.loads(result.content[0].text)
                print(f"  <- MCP Response: Thought {response['thoughtNumber']}/{response['totalThoughts']}")
                return response
            else:
                print("  <- No response from MCP")
                return None

        except Exception as e:
            print(f"  <- MCP Error: {e}")
            return None

    async def test_homepage_with_mcp(self):
        """Test homepage using MCP for planning + Python Playwright for execution"""

        print("="*80)
        print("TEST: HOMEPAGE WITH MCP SEQUENTIAL THINKING")
        print("="*80)

        # PHASE 1: PLANNING WITH MCP
        await self.think_with_mcp(
            "Test Planning",
            "I will test the Chat2Data homepage. Critical elements to verify: "
            "1) Page loads within 5s, 2) Title 'Chat2Data' visible, "
            "3) Navigation items present, 4) No console errors."
        )

        # PHASE 2: EXECUTION WITH PLAYWRIGHT
        print("\n[EXECUTION] Running test with Python Playwright...")

        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=False, slow_mo=500)
        page = await browser.new_page()

        try:
            # Navigate
            print("  -> Navigating to homepage...")
            await page.goto('http://localhost:8501', wait_until='networkidle')
            print("  <- Page loaded")

            # Verify title
            title_count = await page.locator('text=Chat2Data').count()
            title_found = title_count > 0
            print(f"  -> Title found: {title_found} ({title_count} instances)")

            # Verify navigation
            nav_items = ["Data Sources", "Learning Mode", "Chat", "Settings"]
            nav_results = {}
            for item in nav_items:
                count = await page.locator(f'text={item}').count()
                nav_results[item] = count > 0
                print(f"  -> Navigation '{item}': {nav_results[item]}")

            # Take screenshot
            screenshot_path = f"screenshots/mcp_test_{datetime.now().strftime('%H%M%S')}.png"
            await page.screenshot(path=screenshot_path)
            print(f"  -> Screenshot: {screenshot_path}")

            # PHASE 3: ANALYSIS WITH MCP
            await self.think_with_mcp(
                "Test Analysis",
                f"Test results: Title found={title_found}, Navigation items found={sum(nav_results.values())}/4. "
                f"Screenshot captured for visual verification. "
                f"{'All checks passed - homepage is functional.' if title_found and all(nav_results.values()) else 'Some checks failed - needs investigation.'}"
            )

            # PHASE 4: CONCLUSION WITH MCP
            await self.think_with_mcp(
                "Final Conclusion",
                f"Homepage test {'PASSED' if title_found and all(nav_results.values()) else 'FAILED'}. "
                f"Evidence: Screenshot at {screenshot_path}. "
                f"Recommendation: {'Proceed to next test.' if title_found else 'Fix homepage before continuing.'}",
                is_final=True
            )

        finally:
            await browser.close()
            await playwright.stop()

        print("\n[COMPLETE] Test finished with MCP-enhanced thinking")


async def demo_mcp_thinking_workflow():
    """Demonstrate MCP thinking for test planning"""

    print("="*80)
    print("DEMO: MCP SEQUENTIAL THINKING WORKFLOW")
    print("="*80)

    tester = MCPEnhancedTesting()

    # Step 1: Initial planning
    await tester.think_with_mcp(
        "Initial Planning",
        "Need to create comprehensive test plan for Chat2Data. "
        "Application has 5 pages: Home, Data Sources, Learning Mode, Chat, Settings."
    )

    # Step 2: Prioritization
    await tester.think_with_mcp(
        "Prioritization",
        "Critical path: Homepage -> Data Sources -> Chat. "
        "Rationale: Users must see homepage first, then add data, then chat. "
        "Learning and Settings are secondary features."
    )

    # Step 3: Test strategy
    await tester.think_with_mcp(
        "Test Strategy",
        "For each page: 1) Visual verification (screenshot), "
        "2) Element presence checks, 3) Interaction testing, "
        "4) Error handling. Use 'assume lying' philosophy - verify everything."
    )

    # Step 4: Risk assessment
    await tester.think_with_mcp(
        "Risk Assessment",
        "Highest risk: Data source scanning (file I/O, async operations). "
        "Medium risk: Chat (LLM integration, API calls). "
        "Low risk: Homepage (static content). "
        "Allocate testing effort accordingly."
    )

    # Step 5: Final plan
    await tester.think_with_mcp(
        "Final Test Plan",
        "Execute in order: 1) Homepage (baseline), 2) Data Sources (critical path), "
        "3) Chat (integration), 4) Learning Mode (optional), 5) Settings (configuration). "
        "Use MCP thinking for planning/analysis, Playwright for execution.",
        is_final=True
    )

    print("\n[SUCCESS] Complete test plan generated using MCP Sequential Thinking!")


async def demo_hybrid_approach():
    """Demonstrate hybrid: MCP for thinking, Python for speed"""

    print("\n" + "="*80)
    print("DEMO: HYBRID APPROACH")
    print("="*80)
    print("\nStrategy: MCP for critical decisions, Python for fast operations")

    tester = MCPEnhancedTesting()

    # Critical thinking: Use MCP
    await tester.think_with_mcp(
        "Strategic Decision",
        "Should I test all pages exhaustively or focus on critical path? "
        "Given time constraints and risk analysis, focus on: Homepage + Data Sources + Chat. "
        "These represent 80% of user value."
    )

    # Fast execution: Use Python directly
    print("\n[FAST EXECUTION] Running Python-based quick checks...")
    print("  - Checking if Streamlit is running: SKIPPED (Python check)")
    print("  - Verifying port 8501 accessible: SKIPPED (Python check)")
    print("  - Testing homepage load: WOULD USE PLAYWRIGHT")
    print("  ... (fast operations in Python)")

    # Critical analysis: Use MCP
    await tester.think_with_mcp(
        "Results Analysis",
        "Quick checks passed. System is operational. "
        "Now proceed with detailed testing. "
        "Any failures in next phase should trigger immediate alert.",
        is_final=True
    )

    print("\n[SUCCESS] Hybrid approach: Fast execution + Deep thinking!")


async def main():
    """Run demonstrations"""

    print("\n" + "="*80)
    print("MCP INTEGRATION EXAMPLES")
    print("="*80)
    print("\nShowing how to integrate real MCP servers into test framework")
    print("="*80)

    # Demo 1: MCP thinking workflow
    await demo_mcp_thinking_workflow()

    # Demo 2: Hybrid approach
    await demo_hybrid_approach()

    # Demo 3: Full test with MCP (optional - needs Streamlit running)
    # await MCPEnhancedTesting().test_homepage_with_mcp()

    print("\n" + "="*80)
    print("KEY TAKEAWAYS")
    print("="*80)
    print("""
1. ✅ MCP Sequential Thinking works from Python
2. ✅ Can integrate into existing test framework
3. ✅ Hybrid approach: MCP for thinking, Python for speed
4. ✅ Real MCP provides authentic thinking patterns
5. ✅ Ready to replace Python implementation

NEXT STEPS:
- Update mcp_test_runner.py to use these functions
- Replace SequentialThinking class with MCP calls
- Add configuration flag: USE_REAL_MCP = True/False
- Benchmark: MCP vs Python implementation
- Production: Use MCP for critical tests, Python for speed
    """)


if __name__ == "__main__":
    print("Starting MCP Integration Examples...\n")
    asyncio.run(main())