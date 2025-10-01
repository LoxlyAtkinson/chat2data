"""Use Sequential Thinking MCP to investigate test failure"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def investigate():
    print("="*80)
    print("INVESTIGATING TEST FAILURE")
    print("="*80)

    result1 = await call_sequential_thinking(
        thought="Test failed: 'No error message for invalid key'. What could cause this? (1) Button click didn't trigger validation, (2) Error message appeared but test couldn't find it (wrong selector), (3) Validation happened but message displayed differently than expected, (4) Timing issue - error appeared after screenshot. Need to check screenshots/settings_invalid_key_FAIL.png to see actual state.",
        thought_number=1,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 1] Analyzed potential causes\n")

    result2 = await call_sequential_thinking(
        thought="How to diagnose: (1) Look at screenshot to see if button was clicked and what's visible, (2) Check if error message uses different text (not 'Invalid API key' but maybe 'Authentication failed'), (3) Check test selector: looking for 'text=/Invalid API key|Incorrect API key/' but actual message might be different, (4) Verify button click actually worked - might need to wait longer or use different selector.",
        thought_number=2,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 2] Defined diagnostic approach\n")

    result3 = await call_sequential_thinking(
        thought="Actually, let me think about Settings page structure. After entering API key and clicking Test, the validation runs (calls OpenAI API), then shows message. But Streamlit reruns the page on button click. The error message might be shown via st.error() which creates a specific element. Test looks for text content but maybe needs to look for Streamlit error widget structure. Or timing - 3 second wait might not be enough for API call.",
        thought_number=3,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 3] Identified Streamlit-specific issues\n")

    result4 = await call_sequential_thinking(
        thought="Action plan: (1) Check screenshot first to see actual state, (2) If button was clicked and validation ran, check what error message text actually says, (3) Update test selector to match actual message, (4) Increase wait time to 5-10 seconds for API call, (5) Look for Streamlit error widget class/attribute instead of just text, (6) Re-run test with fixes. Don't assume code is right - screenshot is proof of what actually happened.",
        thought_number=4,
        total_thoughts=4,
        next_thought_needed=False
    )
    print("[MCP 4] Created action plan\n")

    print("="*80)
    print("MCP INVESTIGATION COMPLETE")
    print("Action: Check screenshot and adjust test")
    print("="*80)

asyncio.run(investigate())
