"""Use Sequential Thinking MCP to plan Settings P0-4"""
import asyncio
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))
from use_mcp_servers import call_sequential_thinking

async def plan():
    print("="*80)
    print("PLANNING SETTINGS P0-4: SECURE API KEY STORAGE")
    print("="*80)

    result1 = await call_sequential_thinking(
        thought="Current status: Week 1 75% complete. Training done, ground truth verified, P0-1 (API validation), P0-2 (DB testing), P0-3 (persistence) all COMPLETE. Next per plan: P0-4 Secure API key storage with encryption. Current issue: API keys stored in plaintext in config.db (P0-3). Security vulnerability per plan: API key exposure is CRITICAL risk. Need to encrypt keys before storage, decrypt on load. Per plan requirement: encrypt at rest, use cryptography.fernet or system keyring.",
        thought_number=1,
        total_thoughts=5,
        next_thought_needed=True
    )
    print("[MCP 1] Identified P0-4 requirements\n")

    result2 = await call_sequential_thinking(
        thought="Encryption approach: Use cryptography.fernet (symmetric encryption). Need master key for encryption/decryption. Options: (1) Environment variable MASTER_KEY, (2) User password on first run, (3) Machine-specific key derived from hardware. For MVP, use approach 1 with fallback: check env var, if not present generate random key and save to .key file (gitignored). This balances security and usability. Master key encrypts/decrypts API keys before database storage.",
        thought_number=2,
        total_thoughts=5,
        next_thought_needed=True
    )
    print("[MCP 2] Designed encryption approach\n")

    result3 = await call_sequential_thinking(
        thought="Implementation: (1) Create src/encryption.py with encrypt_value(), decrypt_value(), get_master_key() functions, (2) Update settings_persistence.py to use encryption when encrypted=True flag set, (3) Update Settings page to save API keys with encrypted=True, (4) Add key masking in UI (show first 4 + last 4 chars only), (5) Test: save API key, check database shows encrypted blob not plaintext, load and verify decrypts correctly. Already have save_setting(encrypted=True) parameter from P0-3, just need actual encryption logic.",
        thought_number=3,
        total_thoughts=5,
        next_thought_needed=True
    )
    print("[MCP 3] Planned implementation steps\n")

    result4 = await call_sequential_thinking(
        thought="How to verify P0-4 works? Critical tests: (1) Unit test: encrypt then decrypt, verify value matches, (2) Save encrypted API key, use sqlite3 to view database directly - key should be gibberish not plaintext, (3) Load encrypted key through app, verify decrypts to original value, (4) Verify key never appears in logs or screenshots (masking works). Test with REAL API key from .env. Cannot trust just 'looks encrypted' - must verify with database inspection that plaintext is NOT visible.",
        thought_number=4,
        total_thoughts=5,
        next_thought_needed=True
    )
    print("[MCP 4] Defined verification approach\n")

    result5 = await call_sequential_thinking(
        thought="Trust requirements: Encryption is security-critical. Must prove: (1) Plaintext NEVER touches disk unencrypted, (2) Encrypted value is NOT reversible without master key, (3) Master key is stored securely (not in git, not in database). Proof: inspect config.db with sqlite3, grep for known API key substring - should find nothing. If plaintext visible, FAIL. If encrypted blob only, PASS. This is the only acceptable proof for security feature.",
        thought_number=5,
        total_thoughts=5,
        next_thought_needed=False
    )
    print("[MCP 5] Established trust requirements\n")

    print("="*80)
    print("MCP PLANNING COMPLETE")
    print("Action: Implement encryption with database inspection proof")
    print("="*80)

asyncio.run(plan())
