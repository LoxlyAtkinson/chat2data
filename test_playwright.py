"""
Test script to interact with Playwright MCP via Docker
"""
import subprocess
import json

# Try to get Playwright MCP to navigate to our site
print("Testing Playwright MCP connection...")
print("Container ID: 998eb465c5da (goofy_pasteur)")

# The Playwright MCP uses JSON-RPC protocol
# We need to send commands via the MCP protocol

request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "browser_navigate",
        "arguments": {
            "url": "http://localhost:8501"
        }
    }
}

print(f"\nRequest: {json.dumps(request, indent=2)}")
print("\nNote: Direct MCP interaction requires the MCP client protocol")
print("The MCPs are designed to be used by Claude Code's MCP integration")
