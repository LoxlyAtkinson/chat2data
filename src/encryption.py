"""
Encryption utilities for secure storage of sensitive data (API keys, passwords)
Uses Fernet symmetric encryption from cryptography library
"""

import os
from pathlib import Path
from cryptography.fernet import Fernet


def get_master_key() -> bytes:
    """
    Get or generate the master encryption key.

    Priority:
    1. Environment variable MASTER_KEY
    2. Load from .key file (gitignored)
    3. Generate new key and save to .key file

    Returns:
        bytes: The master encryption key
    """
    # Check environment variable first
    env_key = os.environ.get("MASTER_KEY")
    if env_key:
        return env_key.encode()

    # Check for .key file
    key_file = Path(__file__).parent.parent / ".key"

    if key_file.exists():
        with open(key_file, "rb") as f:
            return f.read()

    # Generate new key
    key = Fernet.generate_key()

    # Save to file
    with open(key_file, "wb") as f:
        f.write(key)

    print(f"[INFO] Generated new master key: {key_file}")
    return key


def encrypt_value(plaintext: str) -> str:
    """
    Encrypt a plaintext string.

    Args:
        plaintext: The value to encrypt

    Returns:
        str: Base64-encoded encrypted value
    """
    if not plaintext:
        return ""

    key = get_master_key()
    f = Fernet(key)

    encrypted = f.encrypt(plaintext.encode())
    return encrypted.decode()


def decrypt_value(encrypted: str) -> str:
    """
    Decrypt an encrypted string.

    Args:
        encrypted: Base64-encoded encrypted value

    Returns:
        str: Decrypted plaintext value
    """
    if not encrypted:
        return ""

    key = get_master_key()
    f = Fernet(key)

    try:
        decrypted = f.decrypt(encrypted.encode())
        return decrypted.decode()
    except Exception as e:
        print(f"[ERROR] Decryption failed: {e}")
        return ""


def mask_key(key: str, show_chars: int = 4) -> str:
    """
    Mask a sensitive key for display in UI.
    Shows first and last N characters, masks the middle.

    Args:
        key: The key to mask
        show_chars: Number of characters to show at start/end

    Returns:
        str: Masked key (e.g., "sk-1...xyz")
    """
    if not key or len(key) <= show_chars * 2:
        return "****"

    return f"{key[:show_chars]}...{key[-show_chars:]}"
