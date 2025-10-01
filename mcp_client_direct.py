"""
Direct MCP Client for Sequential Thinking Server
Connects to the running Docker container via stdio
"""

import asyncio
import json
import subprocess
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def connect_to_sequential_thinking():
    """Connect to Sequential Thinking MCP server running in Docker"""

    print("="*80)
    print("MCP CLIENT - SEQUENTIAL THINKING SERVER")
    print("="*80)

    # Server parameters matching claude_desktop_config.json
    server_params = StdioServerParameters(
        command="docker",
        args=["run", "-i", "--rm", "mcp/sequentialthinking"],
        env=None
    )

    print("\n[1] Connecting to MCP server...")
    print(f"    Command: {server_params.command}")
    print(f"    Args: {server_params.args}")

    try:
        # Establish transport
        async with stdio_client(server_params) as (read, write):
            print("[2] Transport established")

            # Create client session
            async with ClientSession(read, write) as session:
                print("[3] Client session created")

                # Initialize the session
                print("[4] Initializing session...")
                await session.initialize()
                print("[5] Session initialized successfully!")

                # List available tools
                print("\n[6] Listing available tools...")
                response = await session.list_tools()

                print(f"\n{'='*80}")
                print(f"AVAILABLE TOOLS ({len(response.tools)})")
                print(f"{'='*80}")

                for tool in response.tools:
                    print(f"\nTool: {tool.name}")
                    print(f"  Description: {tool.description}")
                    if hasattr(tool, 'inputSchema'):
                        print(f"  Input Schema: {json.dumps(tool.inputSchema, indent=2)}")

                # Try calling a tool
                if response.tools:
                    first_tool = response.tools[0]
                    print(f"\n{'='*80}")
                    print(f"TESTING TOOL: {first_tool.name}")
                    print(f"{'='*80}")

                    # Prepare test input based on tool
                    if "think" in first_tool.name.lower():
                        tool_input = {
                            "thought": "Testing MCP connection from Python client",
                            "phase": "exploration"
                        }
                    else:
                        tool_input = {}

                    print(f"\nCalling with input: {json.dumps(tool_input, indent=2)}")

                    try:
                        result = await session.call_tool(first_tool.name, tool_input)
                        print(f"\n[SUCCESS] Tool call completed!")
                        print(f"Result: {result}")
                    except Exception as e:
                        print(f"\n[ERROR] Tool call failed: {e}")

                return session

    except Exception as e:
        print(f"\n[ERROR] Connection failed: {e}")
        import traceback
        traceback.print_exc()
        return None


async def test_playwright_mcp():
    """Connect to Playwright MCP server"""

    print("\n" + "="*80)
    print("MCP CLIENT - PLAYWRIGHT SERVER")
    print("="*80)

    # Try different approaches
    configs = [
        {
            "name": "NPX Playwright",
            "command": "npx",
            "args": ["-y", "playwright-mcp"]
        },
        {
            "name": "Docker Playwright",
            "command": "docker",
            "args": ["exec", "-i", "goofy_pasteur", "node", "/app/index.js"]
        }
    ]

    for config in configs:
        print(f"\n[ATTEMPT] {config['name']}")
        print(f"    Command: {config['command']}")
        print(f"    Args: {config['args']}")

        server_params = StdioServerParameters(
            command=config['command'],
            args=config['args'],
            env=None
        )

        try:
            async with stdio_client(server_params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    response = await session.list_tools()

                    print(f"[SUCCESS] Connected! Tools: {[t.name for t in response.tools]}")
                    return session

        except Exception as e:
            print(f"[FAILED] {e}")
            continue

    return None


async def demonstrate_mcp_usage():
    """Demonstrate how to use MCP servers from Python"""

    print("\n" + "="*80)
    print("DEMONSTRATION: USING MCP FROM PYTHON")
    print("="*80)

    # Test Sequential Thinking
    print("\n### TEST 1: Sequential Thinking MCP ###")
    st_session = await connect_to_sequential_thinking()

    # Test Playwright
    print("\n### TEST 2: Playwright MCP ###")
    pw_session = await test_playwright_mcp()

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Sequential Thinking: {'✅ Connected' if st_session else '❌ Failed'}")
    print(f"Playwright: {'✅ Connected' if pw_session else '❌ Failed'}")

    if st_session or pw_session:
        print("\n[SUCCESS] At least one MCP server is accessible!")
        print("\nYou can now use these servers by:")
        print("  1. Calling session.call_tool(tool_name, arguments)")
        print("  2. Listing resources with session.list_resources()")
        print("  3. Reading resources with session.read_resource(uri)")
    else:
        print("\n[FAILED] Could not connect to any MCP servers")
        print("\nTroubleshooting:")
        print("  1. Verify Docker containers are running: docker ps")
        print("  2. Check container logs: docker logs kind_liskov")
        print("  3. Ensure npx and node are installed for Playwright")


if __name__ == "__main__":
    print("Starting MCP Client Test...\n")
    asyncio.run(demonstrate_mcp_usage())