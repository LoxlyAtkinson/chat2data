"""Use Sequential Thinking MCP to determine next task"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def plan_next():
    print("="*80)
    print("DETERMINING NEXT TASK PER PLAN")
    print("="*80)

    result1 = await call_sequential_thinking(
        thought="Current status: Training complete, ground truth verified (2 passes), API validation logic created. Current task in TODO: 'Complete Settings P0-1 UI - add Test API Key button'. This requires updating pages/4_⚙️_Settings.py to add UI button that calls src/api_validation.py. The validation logic is done and tested, just need 10-20 lines of UI code. This is the current in_progress task per TODO list.",
        thought_number=1,
        total_thoughts=3,
        next_thought_needed=True
    )
    print("[MCP 1] Identified current task\n")

    result2 = await call_sequential_thinking(
        thought="To complete Settings P0-1: (1) Read current Settings.py lines 59-73 where API key input is, (2) Add 'Test API Key' button below the API key input, (3) When clicked, call validate_api_key from src.api_validation, (4) Display success (green) or error (red) message, (5) Store validation status in session_state, (6) Only enable 'Initialize Vanna' button if validation passed. Estimated: 15 minutes implementation.",
        thought_number=2,
        total_thoughts=3,
        next_thought_needed=True
    )
    print("[MCP 2] Defined implementation steps\n")

    result3 = await call_sequential_thinking(
        thought="How to verify Settings P0-1 is complete? (1) Run Streamlit app, (2) Navigate to Settings page, (3) Enter INVALID key 'sk-test-fake', click Test, verify shows error 'Invalid API key', (4) Enter VALID key from .env, click Test, verify shows success 'API key is valid', (5) Take screenshots of both states, (6) Verify Initialize button enables after validation. Don't trust just code review - must test in running app with both valid and invalid keys.",
        thought_number=3,
        total_thoughts=3,
        next_thought_needed=False
    )
    print("[MCP 3] Defined verification approach\n")

    print("="*80)
    print("MCP PLANNING COMPLETE")
    print("Next: Implement Settings P0-1 UI with Test API Key button")
    print("="*80)

asyncio.run(plan_next())
