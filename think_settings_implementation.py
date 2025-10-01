"""Use Sequential Thinking MCP to plan Settings P0-1 implementation"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def plan_implementation():
    print("="*80)
    print("PLANNING SETTINGS P0-1: API KEY VALIDATION")
    print("="*80)

    # Thought 1: Current state
    result1 = await call_sequential_thinking(
        thought="Current Settings page (pages/4_⚙️_Settings.py lines 60-70): accepts API key input, stores in session_state, but does NOT validate before saving. Line 100-101 checks if key exists but not if it's valid. Line 104-109 initializes Vanna with the key, but if key is invalid, Vanna initialization might succeed locally (ChromaDB) but queries will fail later. Need validation BEFORE initialization.",
        thought_number=1,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 1] Analyzed current implementation\n")

    # Thought 2: What validation is needed?
    result2 = await call_sequential_thinking(
        thought="API key validation requirements: For OpenAI - call GET /v1/models endpoint with key, if 200 OK the key is valid, if 401 Unauthorized it's invalid. For Anthropic - call POST /v1/messages with empty message to test, check 401 vs other errors. Need to add 'Test API Key' button that validates BEFORE initializing Vanna. Show success/error message with specific feedback ('Key valid' vs 'Invalid key' vs 'Network error').",
        thought_number=2,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 2] Defined validation requirements\n")

    # Thought 3: Implementation approach
    result3 = await call_sequential_thinking(
        thought="Implementation: (1) Create src/api_validation.py with validate_openai_key() and validate_anthropic_key() functions, (2) Each function makes minimal API call to test auth, returns (success: bool, message: str), (3) In Settings page, add 'Test API Key' button below API key input, (4) When clicked, call validation function and display result, (5) Disable 'Initialize Vanna' button until key is validated. Need error handling for network issues, timeouts, rate limits.",
        thought_number=3,
        total_thoughts=4,
        next_thought_needed=True
    )
    print("[MCP 3] Defined implementation approach\n")

    # Thought 4: How to verify it works?
    result4 = await call_sequential_thinking(
        thought="Verification: (1) Test with invalid key - must show 'Invalid API key' error, (2) Test with valid key - must show 'API key valid' success, (3) Test with no network - must show 'Network error', (4) Test Initialize Vanna is disabled until validation passes, (5) Run automated UI test that enters invalid key, clicks Test, verifies error message. Don't trust just 'looks good' - need actual test with real/fake keys.",
        thought_number=4,
        total_thoughts=4,
        next_thought_needed=False
    )
    print("[MCP 4] Defined verification strategy\n")

    print("="*80)
    print("MCP PLANNING COMPLETE")
    print("Action: Create api_validation.py and update Settings page")
    print("="*80)

asyncio.run(plan_implementation())
