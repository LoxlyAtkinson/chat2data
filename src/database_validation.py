"""
Database Connection Validation
Tests database connectivity before connecting Vanna
"""

import sqlite3
import os
from typing import Tuple


def test_sqlite_connection(db_path: str) -> Tuple[bool, str, dict]:
    """
    Test SQLite database connection

    Args:
        db_path: Path to SQLite database file

    Returns:
        (success: bool, message: str, info: dict)
    """
    if not db_path:
        return False, "Database path is empty", {}

    # Check file exists
    if not os.path.exists(db_path):
        return False, f"Database file not found: {db_path}", {}

    try:
        # Try to connect
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Test basic query
        cursor.execute("SELECT 1")
        result = cursor.fetchone()

        if result[0] != 1:
            conn.close()
            return False, "Database connection test failed", {}

        # Get table count
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'")
        table_count = cursor.fetchone()[0]

        # Get table names
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        tables = [row[0] for row in cursor.fetchall()]

        # Get database size
        file_size = os.path.getsize(db_path)
        size_kb = round(file_size / 1024, 2)

        conn.close()

        info = {
            'table_count': table_count,
            'tables': tables,
            'size_kb': size_kb
        }

        return True, f"Database accessible: {table_count} tables found", info

    except sqlite3.Error as e:
        return False, f"SQLite error: {str(e)}", {}
    except Exception as e:
        return False, f"Unexpected error: {str(e)}", {}


def test_postgres_connection(host: str, port: int, database: str,
                             user: str, password: str) -> Tuple[bool, str, dict]:
    """
    Test PostgreSQL database connection

    Args:
        host: Database host
        port: Database port
        database: Database name
        user: Username
        password: Password

    Returns:
        (success: bool, message: str, info: dict)
    """
    if not all([host, database, user]):
        return False, "Missing required connection parameters", {}

    try:
        import psycopg2

        conn = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password,
            connect_timeout=5
        )

        cursor = conn.cursor()

        # Test query
        cursor.execute("SELECT 1")
        result = cursor.fetchone()

        if result[0] != 1:
            conn.close()
            return False, "Connection test failed", {}

        # Get version
        cursor.execute("SELECT version()")
        version = cursor.fetchone()[0]

        # Get table count
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.tables
            WHERE table_schema = 'public'
        """)
        table_count = cursor.fetchone()[0]

        conn.close()

        info = {
            'version': version.split(',')[0],
            'table_count': table_count
        }

        return True, f"PostgreSQL accessible: {table_count} tables found", info

    except ImportError:
        return False, "psycopg2 not installed. Run: pip install psycopg2-binary", {}
    except Exception as e:
        return False, f"Connection failed: {str(e)}", {}


def test_mysql_connection(host: str, port: int, database: str,
                          user: str, password: str) -> Tuple[bool, str, dict]:
    """
    Test MySQL database connection

    Args:
        host: Database host
        port: Database port
        database: Database name
        user: Username
        password: Password

    Returns:
        (success: bool, message: str, info: dict)
    """
    if not all([host, database, user]):
        return False, "Missing required connection parameters", {}

    try:
        import mysql.connector

        conn = mysql.connector.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password,
            connection_timeout=5
        )

        cursor = conn.cursor()

        # Test query
        cursor.execute("SELECT 1")
        result = cursor.fetchone()

        if result[0] != 1:
            conn.close()
            return False, "Connection test failed", {}

        # Get version
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]

        # Get table count
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.tables
            WHERE table_schema = DATABASE()
        """)
        table_count = cursor.fetchone()[0]

        conn.close()

        info = {
            'version': version,
            'table_count': table_count
        }

        return True, f"MySQL accessible: {table_count} tables found", info

    except ImportError:
        return False, "mysql-connector not installed. Run: pip install mysql-connector-python", {}
    except Exception as e:
        return False, f"Connection failed: {str(e)}", {}


def test_database_connection(db_type: str, **connection_params) -> Tuple[bool, str, dict]:
    """
    Test database connection for any database type

    Args:
        db_type: Database type ('sqlite', 'postgresql', 'mysql', etc.)
        **connection_params: Connection parameters specific to database type

    Returns:
        (success: bool, message: str, info: dict)
    """
    db_type = db_type.lower()

    if db_type == 'sqlite':
        return test_sqlite_connection(connection_params.get('db_path', ''))
    elif db_type == 'postgresql':
        return test_postgres_connection(
            host=connection_params.get('host', 'localhost'),
            port=connection_params.get('port', 5432),
            database=connection_params.get('dbname', ''),
            user=connection_params.get('user', ''),
            password=connection_params.get('password', '')
        )
    elif db_type == 'mysql':
        return test_mysql_connection(
            host=connection_params.get('host', 'localhost'),
            port=connection_params.get('port', 3306),
            database=connection_params.get('dbname', ''),
            user=connection_params.get('user', ''),
            password=connection_params.get('password', '')
        )
    else:
        return False, f"Testing not yet implemented for {db_type}", {}
