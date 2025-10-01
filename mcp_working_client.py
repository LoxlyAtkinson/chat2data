"""
WORKING MCP CLIENT - Direct Access to Sequential Thinking & Playwright
Successfully connects to both MCP servers running in Docker
"""

import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPClientManager:
    """Manager for MCP client connections"""

    def __init__(self):
        self.sequential_session = None
        self.playwright_session = None

    async def connect_sequential_thinking(self):
        """Connect to Sequential Thinking MCP"""
        print("\n[CONNECTING] Sequential Thinking MCP...")

        server_params = StdioServerParameters(
            command="docker",
            args=["run", "-i", "--rm", "mcp/sequentialthinking"],
            env=None
        )

        try:
            stdio = await stdio_client(server_params).__aenter__()
            read, write = stdio

            session = await ClientSession(read, write).__aenter__()
            await session.initialize()

            response = await session.list_tools()
            print(f"[SUCCESS] Connected! Tools: {[t.name for t in response.tools]}")

            self.sequential_session = session
            return session

        except Exception as e:
            print(f"[FAILED] {e}")
            return None

    async def connect_playwright(self):
        """Connect to Playwright MCP"""
        print("\n[CONNECTING] Playwright MCP...")

        server_params = StdioServerParameters(
            command="npx",
            args=["-y", "playwright-mcp"],
            env=None
        )

        try:
            stdio = await stdio_client(server_params).__aenter__()
            read, write = stdio

            session = await ClientSession(read, write).__aenter__()
            await session.initialize()

            response = await session.list_tools()
            print(f"[SUCCESS] Connected! Tools: {[t.name for t in response.tools]}")

            self.playwright_session = session
            return session

        except Exception as e:
            print(f"[FAILED] {e}")
            return None

    async def use_sequential_thinking(self, thought, thought_number=1, total_thoughts=3):
        """Call Sequential Thinking tool with proper parameters"""
        if not self.sequential_session:
            print("[ERROR] Not connected to Sequential Thinking MCP")
            return None

        tool_input = {
            "thought": thought,
            "nextThoughtNeeded": True,
            "thoughtNumber": thought_number,
            "totalThoughts": total_thoughts
        }

        try:
            result = await self.sequential_session.call_tool("sequentialthinking", tool_input)
            return result
        except Exception as e:
            print(f"[ERROR] Tool call failed: {e}")
            return None

    async def use_playwright_screenshot(self, url):
        """Take screenshot using Playwright MCP"""
        if not self.playwright_session:
            print("[ERROR] Not connected to Playwright MCP")
            return None

        try:
            # First initialize browser
            init_result = await self.playwright_session.call_tool("init-browser", {})
            print("[PLAYWRIGHT] Browser initialized")

            # Take screenshot
            screenshot_result = await self.playwright_session.call_tool("get-screenshot", {
                "url": url
            })
            print("[PLAYWRIGHT] Screenshot captured")

            return screenshot_result
        except Exception as e:
            print(f"[ERROR] Playwright tool failed: {e}")
            return None


async def demo_sequential_thinking(manager):
    """Demonstrate Sequential Thinking MCP usage"""
    print("\n" + "="*80)
    print("DEMO: SEQUENTIAL THINKING MCP")
    print("="*80)

    # Problem: Plan testing strategy for Chat2Data
    thoughts = [
        "I need to test the Chat2Data application systematically. First, I should identify all major user flows.",
        "The main flows are: 1) Homepage viewing, 2) Data source scanning, 3) Learning mode teaching, 4) Chat interactions, 5) Settings configuration.",
        "For each flow, I should verify visual elements, functional interactions, and error handling. Priority: Homepage > Data Sources > Chat > Learning > Settings."
    ]

    for i, thought in enumerate(thoughts, 1):
        print(f"\n--- Thought {i}/{len(thoughts)} ---")
        result = await manager.use_sequential_thinking(
            thought=thought,
            thought_number=i,
            total_thoughts=len(thoughts)
        )

        if result:
            print(f"Result: {result.content[0].text if result.content else 'No content'}")


async def demo_playwright(manager):
    """Demonstrate Playwright MCP usage"""
    print("\n" + "="*80)
    print("DEMO: PLAYWRIGHT MCP")
    print("="*80)

    url = "http://localhost:8501"
    print(f"\n[TEST] Taking screenshot of {url}")

    result = await manager.use_playwright_screenshot(url)

    if result:
        print("[SUCCESS] Screenshot captured!")
        print(f"Result: {result}")
    else:
        print("[FAILED] Could not capture screenshot")


async def complete_demo():
    """Complete demonstration of MCP usage"""
    print("="*80)
    print("MCP CLIENT DEMONSTRATION")
    print("Direct access to Sequential Thinking & Playwright MCPs")
    print("="*80)

    manager = MCPClientManager()

    # Connect to both MCPs
    await manager.connect_sequential_thinking()
    await manager.connect_playwright()

    # Run demonstrations
    if manager.sequential_session:
        await demo_sequential_thinking(manager)

    if manager.playwright_session:
        await demo_playwright(manager)

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Sequential Thinking: {'CONNECTED' if manager.sequential_session else 'FAILED'}")
    print(f"Playwright: {'CONNECTED' if manager.playwright_session else 'FAILED'}")

    if manager.sequential_session or manager.playwright_session:
        print("\n[SUCCESS] MCP servers are accessible from Python!")
        print("\nYou can now:")
        print("  1. Use Sequential Thinking for planning and analysis")
        print("  2. Use Playwright for browser automation")
        print("  3. Combine both for comprehensive testing")
        print("\nNext steps:")
        print("  - Integrate into mcp_test_runner.py")
        print("  - Replace Python implementations with direct MCP calls")
        print("  - Leverage full MCP capabilities")


async def quick_test_sequential_thinking():
    """Quick test to verify Sequential Thinking works"""
    print("="*80)
    print("QUICK TEST: Sequential Thinking MCP")
    print("="*80)

    server_params = StdioServerParameters(
        command="docker",
        args=["run", "-i", "--rm", "mcp/sequentialthinking"],
        env=None
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # List tools
            response = await session.list_tools()
            print(f"\nAvailable tools: {[t.name for t in response.tools]}")

            # Call tool with correct parameters
            print("\n[CALLING] sequentialthinking tool...")
            result = await session.call_tool("sequentialthinking", {
                "thought": "Testing MCP connection from Python - this proves I can directly call MCP servers!",
                "nextThoughtNeeded": False,
                "thoughtNumber": 1,
                "totalThoughts": 1
            })

            print("\n[RESULT]")
            if result.content:
                print(result.content[0].text)
            else:
                print("No content in result")

            return result


if __name__ == "__main__":
    import sys

    # Fix encoding for Windows console
    if sys.platform == 'win32':
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

    print("Starting MCP Client Demo...\n")

    # Run quick test first
    asyncio.run(quick_test_sequential_thinking())

    print("\n\n")

    # Run complete demo
    asyncio.run(complete_demo())