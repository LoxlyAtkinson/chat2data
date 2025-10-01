"""Use Sequential Thinking MCP to analyze connection issue"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def analyze_issue():
    print("="*80)
    print("ANALYZING DATABASE CONNECTION ISSUE")
    print("="*80)

    # Thought 1: What's the error?
    result1 = await call_sequential_thinking(
        thought="Training script failed with TypeError: connect_to_database() got unexpected keyword argument 'connection_string'. Did you mean 'connection_params'? The error message clearly suggests the parameter should be 'connection_params' not 'connection_string'. Need to check the function signature in src/database.py to confirm.",
        thought_number=1,
        total_thoughts=3,
        next_thought_needed=True
    )
    print("[MCP 1] Identified parameter name error\n")

    # Thought 2: What's the fix?
    result2 = await call_sequential_thinking(
        thought="The fix is to change 'connection_string=connection_string' to 'connection_params=connection_string'. But actually, Vanna has its own connect_to_sqlite() method that takes just a file path. The connect_to_database() call might be unnecessary - Vanna can handle the connection directly. Should just use vn.connect_to_sqlite(db_path) without the wrapper function.",
        thought_number=2,
        total_thoughts=3,
        next_thought_needed=True
    )
    print("[MCP 2] Identified fix strategy\n")

    # Thought 3: How to verify?
    result3 = await call_sequential_thinking(
        thought="To verify the fix: (1) Check src/database.py to see what connect_to_database actually needs, (2) Either fix the parameter name OR remove the call entirely and just use vn.connect_to_sqlite, (3) Run script again, (4) Verify training completes without errors, (5) Most important: verify the test query returns correct result - 'How many customers?' must return 50. Don't trust just 'no error' - need to see the actual query result.",
        thought_number=3,
        total_thoughts=3,
        next_thought_needed=False
    )
    print("[MCP 3] Defined verification steps\n")

    print("="*80)
    print("MCP ANALYSIS COMPLETE")
    print("Action: Check database.py and fix connection call")
    print("="*80)

asyncio.run(analyze_issue())
