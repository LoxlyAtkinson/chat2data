"""Use Sequential Thinking MCP to analyze training script issue"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def analyze_issue():
    print("="*80)
    print("ANALYZING TRAINING SCRIPT FAILURE")
    print("="*80)

    # Thought 1: What happened?
    result1 = await call_sequential_thinking(
        thought="Training script failed with UnicodeEncodeError on Windows. The error is 'charmap' codec can't encode character '\\u2705' (checkmark emoji) in position 0. This happened when printing status messages. The script uses Unicode emojis for visual feedback. Why did this fail and how to fix it?",
        thought_number=1,
        total_thoughts=3,
        next_thought_needed=True
    )
    print(f"[MCP 1] Analyzed error cause\n")

    # Thought 2: What's the fix?
    result2 = await call_sequential_thinking(
        thought="The fix is to remove all Unicode emojis and replace with ASCII equivalents: ✅ -> [OK], ❌ -> [FAIL], 📊 -> [DATA]. Or add sys.stdout.reconfigure(encoding='utf-8') at the top. The reconfigure approach is better because it fixes the root cause. But the script might be run in environments without UTF-8 support, so ASCII replacement is safer.",
        thought_number=2,
        total_thoughts=3,
        next_thought_needed=True
    )
    print(f"[MCP 2] Identified fix strategy\n")

    # Thought 3: How to verify it's fixed?
    result3 = await call_sequential_thinking(
        thought="To verify the fix: (1) Replace emojis with ASCII in train_vanna_on_test_db.py, (2) Run script again, (3) Verify it completes without UnicodeEncodeError, (4) Check that training actually worked by verifying ChromaDB has data, (5) Test with simple query 'How many customers?' expecting 50. Don't trust just 'no error' - need to verify training data exists.",
        thought_number=3,
        total_thoughts=3,
        next_thought_needed=False
    )
    print(f"[MCP 3] Defined verification steps\n")

    print("="*80)
    print("MCP ANALYSIS COMPLETE")
    print("Action: Fix Unicode issue and verify training")
    print("="*80)

asyncio.run(analyze_issue())
