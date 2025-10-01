"""
Database Connection Manager
Handles connections to various database types
"""

from typing import Optional, Dict, Any
import streamlit as st


def connect_to_database(
    vn: Any,
    db_type: str,
    connection_params: Dict[str, Any]
) -> bool:
    """
    Connect Vanna to a database

    Args:
        vn: Vanna instance
        db_type: Database type (PostgreSQL, MySQL, SQLite, etc.)
        connection_params: Connection parameters

    Returns:
        True if successful
    """
    try:
        if db_type.lower() == "postgresql":
            vn.connect_to_postgres(
                host=connection_params.get('host', 'localhost'),
                dbname=connection_params.get('dbname'),
                user=connection_params.get('user'),
                password=connection_params.get('password'),
                port=connection_params.get('port', 5432)
            )

        elif db_type.lower() == "mysql":
            vn.connect_to_mysql(
                host=connection_params.get('host', 'localhost'),
                dbname=connection_params.get('dbname'),
                user=connection_params.get('user'),
                password=connection_params.get('password'),
                port=connection_params.get('port', 3306)
            )

        elif db_type.lower() == "sqlite":
            vn.connect_to_sqlite(
                url=connection_params.get('db_path')
            )

        elif db_type.lower() == "snowflake":
            vn.connect_to_snowflake(
                account=connection_params.get('account'),
                username=connection_params.get('user'),
                password=connection_params.get('password'),
                database=connection_params.get('database'),
                warehouse=connection_params.get('warehouse')
            )

        elif db_type.lower() == "bigquery":
            vn.connect_to_bigquery(
                project_id=connection_params.get('project_id')
            )

        else:
            st.error(f"Unsupported database type: {db_type}")
            return False

        # Store connection info
        st.session_state.database_connected = True
        st.session_state.database_type = db_type
        st.session_state.database_params = connection_params

        st.success(f"✅ Connected to {db_type} database!")
        return True

    except Exception as e:
        st.error(f"Connection failed: {str(e)}")
        st.session_state.database_connected = False
        return False


def test_connection(vn: Any) -> bool:
    """
    Test database connection

    Args:
        vn: Vanna instance

    Returns:
        True if connection is working
    """
    try:
        # Try a simple query
        result = vn.run_sql("SELECT 1")
        return result is not None
    except Exception as e:
        st.error(f"Connection test failed: {str(e)}")
        return False


def get_database_info(vn: Any) -> Optional[Dict[str, Any]]:
    """
    Get database information and schema

    Args:
        vn: Vanna instance

    Returns:
        Dictionary with database info
    """
    try:
        info = {
            'tables': [],
            'type': st.session_state.get('database_type', 'Unknown')
        }

        # Try to get table list (database-specific)
        if hasattr(vn, 'run_sql'):
            # Try common approaches
            try:
                # SQLite, PostgreSQL, MySQL
                tables_df = vn.run_sql("SELECT name FROM sqlite_master WHERE type='table'")
                if tables_df is not None:
                    info['tables'] = tables_df['name'].tolist()
            except:
                try:
                    # PostgreSQL
                    tables_df = vn.run_sql("SELECT tablename FROM pg_tables WHERE schemaname='public'")
                    if tables_df is not None:
                        info['tables'] = tables_df['tablename'].tolist()
                except:
                    try:
                        # MySQL
                        tables_df = vn.run_sql("SHOW TABLES")
                        if tables_df is not None:
                            info['tables'] = tables_df.iloc[:, 0].tolist()
                    except:
                        pass

        return info

    except Exception as e:
        st.warning(f"Could not retrieve database info: {str(e)}")
        return None


def auto_train_on_information_schema(vn: Any, schema_name: str = "public") -> bool:
    """
    Automatically train Vanna on database information schema

    Args:
        vn: Vanna instance
        schema_name: Schema name to train on

    Returns:
        True if successful
    """
    try:
        if hasattr(vn, 'train_on_information_schema'):
            vn.train_on_information_schema(schema_name=schema_name)
            st.success(f"✅ Trained on {schema_name} schema!")
            return True
        else:
            st.warning("Auto-training on information schema not supported")
            return False
    except Exception as e:
        st.error(f"Auto-training failed: {str(e)}")
        return False


def is_connected() -> bool:
    """Check if database is connected"""
    return st.session_state.get('database_connected', False)


def get_connection_string() -> Optional[str]:
    """Get current connection string (masked)"""
    if not is_connected():
        return None

    db_type = st.session_state.get('database_type', 'Unknown')
    params = st.session_state.get('database_params', {})

    if db_type.lower() == "sqlite":
        return f"SQLite: {params.get('db_path', 'Unknown')}"
    elif db_type.lower() in ["postgresql", "mysql"]:
        host = params.get('host', 'localhost')
        dbname = params.get('dbname', 'Unknown')
        user = params.get('user', 'Unknown')
        return f"{db_type}: {user}@{host}/{dbname}"
    elif db_type.lower() == "snowflake":
        account = params.get('account', 'Unknown')
        database = params.get('database', 'Unknown')
        return f"Snowflake: {account}/{database}"
    elif db_type.lower() == "bigquery":
        project = params.get('project_id', 'Unknown')
        return f"BigQuery: {project}"

    return f"{db_type}: Connected"