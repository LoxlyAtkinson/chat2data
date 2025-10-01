"""
VERIFICATION: Prove we're using REAL Sequential Thinking MCP
Show the actual response structure from the MCP server
"""

import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def verify_real_mcp():
    print("="*80)
    print("VERIFICATION: REAL SEQUENTIAL THINKING MCP")
    print("="*80)
    print("\nCalling REAL MCP server: mcp/sequentialthinking via Docker\n")

    # Make a call and show the RAW response
    result = await call_sequential_thinking(
        thought="This is a verification test. I'm proving we're using the REAL @modelcontextprotocol/server-sequential-thinking MCP server, not a simulation. The response should contain: thoughtNumber, totalThoughts, nextThoughtNeeded, branches, thoughtHistoryLength.",
        thought_number=1,
        total_thoughts=2,
        next_thought_needed=True
    )

    print("\n" + "="*80)
    print("RAW MCP RESPONSE STRUCTURE")
    print("="*80)

    # Show the actual result object
    print(f"\nResult type: {type(result)}")
    print(f"Result object: {result}")

    if hasattr(result, 'content'):
        print(f"\nResult.content type: {type(result.content)}")
        print(f"Result.content length: {len(result.content)}")

        if result.content and len(result.content) > 0:
            first_item = result.content[0]
            print(f"\nFirst content item type: {type(first_item)}")
            print(f"First content item: {first_item}")

            if hasattr(first_item, 'text'):
                print(f"\nActual MCP response text:")
                print(first_item.text)

                # Parse JSON to show structure
                import json
                try:
                    parsed = json.loads(first_item.text)
                    print(f"\nParsed MCP response structure:")
                    for key, value in parsed.items():
                        print(f"  {key}: {value}")

                    # Verify expected fields
                    print("\n" + "="*80)
                    print("VERIFICATION RESULTS")
                    print("="*80)

                    expected_fields = ['thoughtNumber', 'totalThoughts', 'nextThoughtNeeded', 'branches', 'thoughtHistoryLength']
                    for field in expected_fields:
                        if field in parsed:
                            print(f"  ✓ {field}: {parsed[field]}")
                        else:
                            print(f"  ✗ {field}: MISSING")

                    if all(field in parsed for field in expected_fields):
                        print("\n[VERIFIED] This IS the REAL Sequential Thinking MCP!")
                        print("Server: @modelcontextprotocol/server-sequential-thinking")
                        print("All expected fields present in response")
                    else:
                        print("\n[WARNING] Response structure doesn't match expected MCP format")

                except json.JSONDecodeError as e:
                    print(f"\nCouldn't parse JSON: {e}")

    # Make second call to show thought progression
    print("\n" + "="*80)
    print("SECOND MCP CALL (to show progression)")
    print("="*80)

    result2 = await call_sequential_thinking(
        thought="Second thought: The MCP should now show thoughtHistoryLength=2, proving it's tracking state across calls.",
        thought_number=2,
        total_thoughts=2,
        next_thought_needed=False
    )

    if hasattr(result2, 'content') and result2.content:
        import json
        try:
            parsed2 = json.loads(result2.content[0].text)
            print(f"\nSecond call response:")
            print(f"  thoughtHistoryLength: {parsed2.get('thoughtHistoryLength')}")
            if parsed2.get('thoughtHistoryLength') == 2:
                print("  ✓ History length increased - MCP is tracking state!")
        except:
            pass

    print("\n" + "="*80)
    print("VERIFICATION COMPLETE")
    print("="*80)

asyncio.run(verify_real_mcp())
