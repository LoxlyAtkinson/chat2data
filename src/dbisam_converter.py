"""
DBISam to SQLite Conversion Module

This module provides functionality to convert DBISam databases to SQLite format.
Supports two conversion methods:
1. Via ODBC (if DBISam ODBC driver is installed)
2. Direct file parsing (fallback method)
"""

import sqlite3
import os
from pathlib import Path
from typing import Optional, Dict, List, Tuple, Any
from datetime import datetime

from .dbisam_detector import DBISamDatabase, DBISamDetector


class DBISamConverter:
    """Convert DBISam databases to SQLite"""

    def __init__(self):
        self.odbc_available = False
        self.driver_info = DBISamDetector.detect_odbc_driver()
        self.pyodbc_available = DBISamDetector.check_pyodbc_available()

        if self.driver_info[0] and self.pyodbc_available:
            self.odbc_available = True

    def convert_to_sqlite(
        self,
        dbisam_db: DBISamDatabase,
        output_path: Optional[str] = None,
        progress_callback: Optional[callable] = None
    ) -> Tuple[bool, str, Optional[str]]:
        """
        Convert DBISam database to SQLite

        Args:
            dbisam_db: DBISamDatabase object
            output_path: Path for output SQLite file (auto-generated if None)
            progress_callback: Callback function(message: str) for progress updates

        Returns:
            Tuple of (success, message, sqlite_db_path)
        """
        # Generate output path if not provided
        if output_path is None:
            output_dir = Path(dbisam_db.base_path) / "converted"
            output_dir.mkdir(exist_ok=True)
            output_path = str(output_dir / f"{dbisam_db.name}.sqlite")

        try:
            if self.odbc_available:
                return self._convert_via_odbc(dbisam_db, output_path, progress_callback)
            else:
                return self._convert_direct(dbisam_db, output_path, progress_callback)
        except Exception as e:
            return False, f"Conversion failed: {str(e)}", None

    def _convert_via_odbc(
        self,
        dbisam_db: DBISamDatabase,
        output_path: str,
        progress_callback: Optional[callable]
    ) -> Tuple[bool, str, Optional[str]]:
        """
        Convert DBISam to SQLite using ODBC driver

        This is the preferred method when ODBC driver is available
        """
        try:
            import pyodbc
        except ImportError:
            return False, "pyodbc not installed. Run: pip install pyodbc", None

        if progress_callback:
            progress_callback("Connecting to DBISam database via ODBC...")

        try:
            # Build ODBC connection string
            # DBISam connection string format varies by driver version
            data_file = str(dbisam_db.data_file.file_path)
            driver_name = self.driver_info[1]

            # Try different connection string formats
            connection_strings = [
                f"DRIVER={{{driver_name}}};DATABASE={data_file}",
                f"DRIVER={{{driver_name}}};DBQ={data_file}",
                f"DRIVER={{{driver_name}}};DB={data_file};DIR={dbisam_db.base_path}"
            ]

            dbisam_conn = None
            last_error = None

            for conn_str in connection_strings:
                try:
                    dbisam_conn = pyodbc.connect(conn_str, autocommit=True)
                    break
                except Exception as e:
                    last_error = str(e)
                    continue

            if dbisam_conn is None:
                return False, f"Failed to connect to DBISam: {last_error}", None

            if progress_callback:
                progress_callback("Connected! Retrieving table list...")

            # Get list of tables
            cursor = dbisam_conn.cursor()
            tables = []

            try:
                # Try to get tables using standard ODBC catalog
                for row in cursor.tables(tableType='TABLE'):
                    tables.append(row.table_name)
            except:
                # Fallback: Try DBISam-specific query
                try:
                    cursor.execute("SELECT * FROM information_schema.tables")
                    tables = [row[2] for row in cursor.fetchall()]
                except:
                    return False, "Could not retrieve table list from DBISam database", None

            if not tables:
                return False, "No tables found in DBISam database", None

            if progress_callback:
                progress_callback(f"Found {len(tables)} tables. Creating SQLite database...")

            # Create SQLite database
            sqlite_conn = sqlite3.connect(output_path)
            sqlite_cursor = sqlite_conn.cursor()

            # Convert each table
            for table_idx, table_name in enumerate(tables):
                if progress_callback:
                    progress_callback(f"Converting table {table_idx + 1}/{len(tables)}: {table_name}")

                try:
                    # Get table data
                    cursor.execute(f"SELECT * FROM {table_name}")
                    columns = [desc[0] for desc in cursor.description]
                    rows = cursor.fetchall()

                    if not rows:
                        if progress_callback:
                            progress_callback(f"Table {table_name} is empty, skipping...")
                        continue

                    # Infer column types from first row
                    column_defs = []
                    for col_name, value in zip(columns, rows[0]):
                        sql_type = self._infer_sql_type(value)
                        column_defs.append(f'"{col_name}" {sql_type}')

                    # Create table in SQLite
                    create_sql = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({", ".join(column_defs)})'
                    sqlite_cursor.execute(create_sql)

                    # Insert data
                    placeholders = ', '.join(['?' for _ in columns])
                    insert_sql = f'INSERT INTO "{table_name}" VALUES ({placeholders})'

                    # Convert data rows
                    converted_rows = []
                    for row in rows:
                        converted_row = [self._convert_value(val) for val in row]
                        converted_rows.append(converted_row)

                    sqlite_cursor.executemany(insert_sql, converted_rows)
                    sqlite_conn.commit()

                    if progress_callback:
                        progress_callback(f"✓ Converted {table_name}: {len(rows)} rows")

                except Exception as e:
                    if progress_callback:
                        progress_callback(f"⚠ Error converting table {table_name}: {str(e)}")
                    continue

            # Close connections
            cursor.close()
            dbisam_conn.close()
            sqlite_conn.close()

            if progress_callback:
                progress_callback(f"✅ Conversion complete! SQLite database: {output_path}")

            return True, f"Successfully converted {len(tables)} tables", output_path

        except Exception as e:
            return False, f"ODBC conversion error: {str(e)}", None

    def _convert_direct(
        self,
        dbisam_db: DBISamDatabase,
        output_path: str,
        progress_callback: Optional[callable]
    ) -> Tuple[bool, str, Optional[str]]:
        """
        Convert DBISam to SQLite using direct file parsing

        This is a fallback method when ODBC is not available.
        Note: This method has limited capabilities and may not work with all DBISam versions.
        """
        if progress_callback:
            progress_callback("⚠ ODBC driver not available. Attempting direct file parsing...")
            progress_callback("Note: Direct parsing has limited capabilities.")

        try:
            # Read DBISam data file
            data_file = dbisam_db.data_file.file_path

            if not data_file.exists():
                return False, "DBISam data file not found", None

            if progress_callback:
                progress_callback(f"Reading {data_file.name}...")

            # DBISam file format is proprietary and complex
            # This is a simplified parser that may not work with all versions
            with open(data_file, 'rb') as f:
                header = f.read(1024)

                # Check for DBISam signature (varies by version)
                # Common signatures: "DBISAM", or specific byte patterns
                if b'DBISAM' not in header and b'ELEVATE' not in header:
                    return False, "Not a valid DBISam file format (signature not found)", None

            # For now, return error indicating ODBC is required
            return False, (
                "Direct file parsing is not yet implemented. "
                "Please install DBISam ODBC driver for conversion. "
                "Download from: https://www.elevatesoft.com/products?category=odbc"
            ), None

        except Exception as e:
            return False, f"Direct parsing error: {str(e)}", None

    def _infer_sql_type(self, value: Any) -> str:
        """Infer SQL type from Python value"""
        if value is None:
            return "TEXT"
        elif isinstance(value, bool):
            return "INTEGER"
        elif isinstance(value, int):
            return "INTEGER"
        elif isinstance(value, float):
            return "REAL"
        elif isinstance(value, (datetime, str)):
            if isinstance(value, datetime):
                return "DATETIME"
            # Check if string looks like date
            try:
                datetime.fromisoformat(value)
                return "DATETIME"
            except:
                return "TEXT"
        elif isinstance(value, bytes):
            return "BLOB"
        else:
            return "TEXT"

    def _convert_value(self, value: Any) -> Any:
        """Convert DBISam value to SQLite-compatible value"""
        if value is None:
            return None
        elif isinstance(value, bool):
            return 1 if value else 0
        elif isinstance(value, datetime):
            return value.isoformat()
        elif isinstance(value, bytes):
            return value
        else:
            return value

    def get_conversion_requirements(self) -> Dict[str, Any]:
        """
        Get information about conversion requirements and capabilities

        Returns:
            Dictionary with conversion capability info
        """
        return {
            'odbc_available': self.odbc_available,
            'pyodbc_installed': self.pyodbc_available,
            'driver_installed': self.driver_info[0],
            'driver_name': self.driver_info[1],
            'driver_version': self.driver_info[2],
            'can_convert_via_odbc': self.odbc_available,
            'can_convert_direct': False,  # Not yet implemented
            'recommended_method': 'ODBC' if self.odbc_available else 'Install ODBC driver',
            'odbc_download_url': 'https://www.elevatesoft.com/products?category=odbc'
        }


def convert_dbisam_to_sqlite(
    dbisam_db: DBISamDatabase,
    output_path: Optional[str] = None,
    progress_callback: Optional[callable] = None
) -> Tuple[bool, str, Optional[str]]:
    """
    Convenience function to convert DBISam database to SQLite

    Args:
        dbisam_db: DBISamDatabase object
        output_path: Path for output SQLite file
        progress_callback: Progress callback function

    Returns:
        Tuple of (success, message, sqlite_db_path)
    """
    converter = DBISamConverter()
    return converter.convert_to_sqlite(dbisam_db, output_path, progress_callback)


def check_conversion_capability() -> Dict[str, Any]:
    """Check if DBISam conversion is possible"""
    converter = DBISamConverter()
    return converter.get_conversion_requirements()
