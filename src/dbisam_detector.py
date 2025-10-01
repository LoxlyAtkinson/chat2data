"""
DBISam Database Detection and Analysis Module

This module provides functionality to:
1. Scan folders for DBISam database files (.dat, .idx, .blb)
2. Detect if DBISam ODBC driver is installed
3. Parse DBISam database metadata
4. Group DBISam files into logical databases
"""

import os
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import platform


class DBISamFile:
    """Represents a DBISam database file"""

    def __init__(self, file_path: str, file_type: str):
        self.file_path = Path(file_path)
        self.file_type = file_type  # 'data', 'index', 'blob'
        self.file_name = self.file_path.stem
        self.size = self.file_path.stat().st_size if self.file_path.exists() else 0

    def __repr__(self):
        return f"DBISamFile({self.file_name}.{self.file_type}, {self.size} bytes)"


class DBISamDatabase:
    """Represents a logical DBISam database (group of related files)"""

    def __init__(self, name: str, base_path: Path):
        self.name = name
        self.base_path = base_path
        self.data_file: Optional[DBISamFile] = None
        self.index_file: Optional[DBISamFile] = None
        self.blob_file: Optional[DBISamFile] = None
        self.tables: List[str] = []

    def add_file(self, dbisam_file: DBISamFile):
        """Add a file to this database"""
        if dbisam_file.file_type == 'data':
            self.data_file = dbisam_file
        elif dbisam_file.file_type == 'index':
            self.index_file = dbisam_file
        elif dbisam_file.file_type == 'blob':
            self.blob_file = dbisam_file

    def is_complete(self) -> bool:
        """Check if database has at minimum a data file"""
        return self.data_file is not None

    def get_total_size(self) -> int:
        """Get total size of all files"""
        total = 0
        if self.data_file:
            total += self.data_file.size
        if self.index_file:
            total += self.index_file.size
        if self.blob_file:
            total += self.blob_file.size
        return total

    def __repr__(self):
        files = []
        if self.data_file:
            files.append('DAT')
        if self.index_file:
            files.append('IDX')
        if self.blob_file:
            files.append('BLB')
        return f"DBISamDatabase({self.name}, files=[{', '.join(files)}], {self.get_total_size()} bytes)"


class DBISamDetector:
    """Detect and analyze DBISam databases"""

    # DBISam file extensions
    DATA_EXTENSIONS = ['.dat']
    INDEX_EXTENSIONS = ['.idx']
    BLOB_EXTENSIONS = ['.blb']
    ALL_EXTENSIONS = DATA_EXTENSIONS + INDEX_EXTENSIONS + BLOB_EXTENSIONS

    def __init__(self):
        self.databases: Dict[str, DBISamDatabase] = {}

    def scan_folder(self, folder_path: str, recursive: bool = True) -> Dict[str, DBISamDatabase]:
        """
        Scan a folder for DBISam database files

        Args:
            folder_path: Path to folder to scan
            recursive: Whether to scan subfolders

        Returns:
            Dictionary of database name -> DBISamDatabase
        """
        folder = Path(folder_path)
        if not folder.exists() or not folder.is_dir():
            return {}

        self.databases = {}

        # Scan for DBISam files
        if recursive:
            files = list(folder.rglob('*'))
        else:
            files = list(folder.glob('*'))

        # Group files by database name
        for file_path in files:
            if file_path.is_file() and file_path.suffix.lower() in self.ALL_EXTENSIONS:
                self._add_file(file_path)

        # Return only complete databases
        return {name: db for name, db in self.databases.items() if db.is_complete()}

    def _add_file(self, file_path: Path):
        """Add a DBISam file to the databases collection"""
        ext = file_path.suffix.lower()
        base_name = file_path.stem
        base_path = file_path.parent

        # Determine file type
        if ext in self.DATA_EXTENSIONS:
            file_type = 'data'
        elif ext in self.INDEX_EXTENSIONS:
            file_type = 'index'
        elif ext in self.BLOB_EXTENSIONS:
            file_type = 'blob'
        else:
            return

        # Create DBISamFile
        dbisam_file = DBISamFile(str(file_path), file_type)

        # Get or create database
        db_key = f"{base_path}/{base_name}"
        if db_key not in self.databases:
            self.databases[db_key] = DBISamDatabase(base_name, base_path)

        # Add file to database
        self.databases[db_key].add_file(dbisam_file)

    @staticmethod
    def detect_odbc_driver() -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Detect if DBISam ODBC driver is installed

        Returns:
            Tuple of (is_installed, driver_name, driver_version)
        """
        system = platform.system()

        if system == "Windows":
            return DBISamDetector._detect_odbc_windows()
        else:
            return DBISamDetector._detect_odbc_unix()

    @staticmethod
    def _detect_odbc_windows() -> Tuple[bool, Optional[str], Optional[str]]:
        """Detect ODBC driver on Windows"""
        try:
            import winreg

            # Check 32-bit drivers
            driver_paths = [
                r"SOFTWARE\ODBC\ODBCINST.INI\ODBC Drivers",
                r"SOFTWARE\WOW6432Node\ODBC\ODBCINST.INI\ODBC Drivers"
            ]

            for path in driver_paths:
                try:
                    key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path)
                    index = 0
                    while True:
                        try:
                            driver_name, driver_value, _ = winreg.EnumValue(key, index)
                            # Check if it's a DBISam driver
                            if 'dbisam' in driver_name.lower() or 'elevate' in driver_name.lower():
                                # Try to get version
                                driver_key_path = f"{path.replace('ODBC Drivers', driver_name)}"
                                try:
                                    driver_key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, driver_key_path)
                                    version, _ = winreg.QueryValueEx(driver_key, "DriverODBCVer")
                                    winreg.CloseKey(driver_key)
                                    winreg.CloseKey(key)
                                    return True, driver_name, version
                                except:
                                    winreg.CloseKey(key)
                                    return True, driver_name, "Unknown"
                            index += 1
                        except OSError:
                            break
                    winreg.CloseKey(key)
                except WindowsError:
                    continue

        except ImportError:
            pass
        except Exception as e:
            print(f"Error detecting ODBC driver: {e}")

        return False, None, None

    @staticmethod
    def _detect_odbc_unix() -> Tuple[bool, Optional[str], Optional[str]]:
        """Detect ODBC driver on Unix/Linux/Mac"""
        # Check for odbcinst.ini file
        config_paths = [
            '/etc/odbcinst.ini',
            '/usr/local/etc/odbcinst.ini',
            os.path.expanduser('~/.odbcinst.ini')
        ]

        for config_path in config_paths:
            if os.path.exists(config_path):
                try:
                    with open(config_path, 'r') as f:
                        content = f.read()
                        if 'dbisam' in content.lower() or 'elevate' in content.lower():
                            # Try to parse driver name
                            match = re.search(r'\[(.*?dbisam.*?)\]', content, re.IGNORECASE)
                            if match:
                                driver_name = match.group(1)
                                return True, driver_name, "Unknown"
                except Exception as e:
                    print(f"Error reading ODBC config: {e}")

        return False, None, None

    @staticmethod
    def check_pyodbc_available() -> bool:
        """Check if pyodbc package is installed"""
        try:
            import pyodbc
            return True
        except ImportError:
            return False

    def get_database_info(self, db_name: str) -> Optional[Dict]:
        """
        Get detailed information about a DBISam database

        Args:
            db_name: Name of the database

        Returns:
            Dictionary with database information
        """
        db = None
        for key, database in self.databases.items():
            if database.name == db_name:
                db = database
                break

        if not db:
            return None

        return {
            'name': db.name,
            'path': str(db.base_path),
            'has_data': db.data_file is not None,
            'has_index': db.index_file is not None,
            'has_blob': db.blob_file is not None,
            'total_size_bytes': db.get_total_size(),
            'total_size_kb': db.get_total_size() / 1024,
            'total_size_mb': db.get_total_size() / (1024 * 1024),
            'files': {
                'data': str(db.data_file.file_path) if db.data_file else None,
                'index': str(db.index_file.file_path) if db.index_file else None,
                'blob': str(db.blob_file.file_path) if db.blob_file else None
            }
        }


# Convenience functions
def scan_for_dbisam(folder_path: str, recursive: bool = True) -> Dict[str, DBISamDatabase]:
    """
    Scan a folder for DBISam databases

    Args:
        folder_path: Path to scan
        recursive: Whether to scan subfolders

    Returns:
        Dictionary of database name -> DBISamDatabase
    """
    detector = DBISamDetector()
    return detector.scan_folder(folder_path, recursive)


def is_dbisam_installed() -> bool:
    """Check if DBISam ODBC driver is installed"""
    installed, _, _ = DBISamDetector.detect_odbc_driver()
    return installed


def get_dbisam_driver_info() -> Dict[str, any]:
    """Get DBISam ODBC driver information"""
    installed, driver_name, driver_version = DBISamDetector.detect_odbc_driver()
    pyodbc_available = DBISamDetector.check_pyodbc_available()

    return {
        'installed': installed,
        'driver_name': driver_name,
        'driver_version': driver_version,
        'pyodbc_available': pyodbc_available,
        'can_connect': installed and pyodbc_available
    }
