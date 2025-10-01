"""
Settings Persistence
Save and load application settings to SQLite database
"""

import sqlite3
import json
import os
from typing import Any, Optional, Dict
from pathlib import Path
from .encryption import encrypt_value, decrypt_value


class SettingsStore:
    """Persistent storage for application settings"""

    def __init__(self, db_path: str = "./data/config.db"):
        self.db_path = db_path
        self._ensure_database()

    def _ensure_database(self):
        """Create database and table if they don't exist"""
        # Ensure directory exists
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create settings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                encrypted BOOLEAN DEFAULT 0,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        conn.close()

    def save_setting(self, key: str, value: Any, encrypted: bool = False) -> bool:
        """
        Save a setting to the database

        Args:
            key: Setting key
            value: Setting value (will be JSON serialized)
            encrypted: Whether to encrypt the value before storage

        Returns:
            True if saved successfully
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            # Serialize value to JSON
            value_str = json.dumps(value)

            # Encrypt if requested
            if encrypted:
                value_str = encrypt_value(value_str)

            # Insert or replace
            cursor.execute("""
                INSERT OR REPLACE INTO settings (key, value, encrypted, updated_at)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            """, (key, value_str, encrypted))

            conn.commit()
            conn.close()
            return True

        except Exception as e:
            print(f"Error saving setting {key}: {e}")
            return False

    def load_setting(self, key: str, default: Any = None) -> Optional[Any]:
        """
        Load a setting from the database

        Args:
            key: Setting key
            default: Default value if not found

        Returns:
            Setting value or default (decrypted if encrypted)
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("SELECT value, encrypted FROM settings WHERE key = ?", (key,))
            result = cursor.fetchone()

            conn.close()

            if result:
                value_str, is_encrypted = result

                # Decrypt if encrypted
                if is_encrypted:
                    value_str = decrypt_value(value_str)

                # Deserialize JSON
                return json.loads(value_str)
            else:
                return default

        except Exception as e:
            print(f"Error loading setting {key}: {e}")
            return default

    def load_all_settings(self) -> Dict[str, Any]:
        """
        Load all settings from the database

        Returns:
            Dictionary of all settings (decrypted if encrypted)
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("SELECT key, value, encrypted FROM settings")
            rows = cursor.fetchall()

            conn.close()

            settings = {}
            for key, value_str, is_encrypted in rows:
                try:
                    # Decrypt if encrypted
                    if is_encrypted:
                        value_str = decrypt_value(value_str)

                    settings[key] = json.loads(value_str)
                except json.JSONDecodeError:
                    settings[key] = value_str

            return settings

        except Exception as e:
            print(f"Error loading all settings: {e}")
            return {}

    def delete_setting(self, key: str) -> bool:
        """
        Delete a setting from the database

        Args:
            key: Setting key

        Returns:
            True if deleted successfully
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("DELETE FROM settings WHERE key = ?", (key,))

            conn.commit()
            conn.close()
            return True

        except Exception as e:
            print(f"Error deleting setting {key}: {e}")
            return False

    def clear_all_settings(self) -> bool:
        """
        Clear all settings from the database

        Returns:
            True if cleared successfully
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("DELETE FROM settings")

            conn.commit()
            conn.close()
            return True

        except Exception as e:
            print(f"Error clearing settings: {e}")
            return False


# Global instance
_store = None


def get_settings_store() -> SettingsStore:
    """Get the global settings store instance"""
    global _store
    if _store is None:
        _store = SettingsStore()
    return _store


# Convenience functions
def save_setting(key: str, value: Any, encrypted: bool = False) -> bool:
    """Save a setting"""
    return get_settings_store().save_setting(key, value, encrypted)


def load_setting(key: str, default: Any = None) -> Optional[Any]:
    """Load a setting"""
    return get_settings_store().load_setting(key, default)


def load_all_settings() -> Dict[str, Any]:
    """Load all settings"""
    return get_settings_store().load_all_settings()


def delete_setting(key: str) -> bool:
    """Delete a setting"""
    return get_settings_store().delete_setting(key)


def clear_all_settings() -> bool:
    """Clear all settings"""
    return get_settings_store().clear_all_settings()
