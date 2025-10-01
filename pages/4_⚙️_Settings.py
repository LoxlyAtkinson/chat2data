"""
Settings Page - Configure LLM providers, API keys, and database connections
"""

import streamlit as st
import sys
import os

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.vanna_config import initialize_vanna, is_vanna_initialized, get_vanna_status, VANNA_AVAILABLE
from src.database import connect_to_database, test_connection, get_database_info, is_connected
from src.api_validation import validate_api_key
from src.database_validation import test_database_connection
from src.settings_persistence import save_setting, load_setting, load_all_settings
from src.encryption import mask_key

st.set_page_config(
    page_title="Settings - Chat2Data",
    page_icon="⚙️",
    layout="wide"
)

# Load UI components
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.ui.components import load_css, render_header

load_css()

# Header
render_header(
    title="Settings",
    subtitle="Configure your LLM provider and database connections",
    icon="⚙️"
)

# Check Vanna availability
if not VANNA_AVAILABLE:
    st.error("⚠️ Vanna.ai is not installed!")
    st.code("pip install 'vanna[chromadb,openai,postgres]'")
    st.stop()

# Load saved settings on page load
if 'settings_loaded' not in st.session_state:
    saved_settings = load_all_settings()
    if saved_settings:
        st.session_state.update(saved_settings)
        st.session_state['settings_loaded'] = True

# Tabs for settings
tab1, tab2, tab3 = st.tabs(["🤖 LLM Provider", "🗄️ Database", "📊 Advanced"])

# Tab 1: LLM Provider Settings
with tab1:
    st.markdown('<div class="card-glass fade-in" style="padding: 2rem; margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown("### 🤖 Configure LLM Provider")

    # Provider selection
    provider = st.selectbox(
        "Select Provider",
        ["OpenAI", "Anthropic", "Ollama (Local)"],
        help="Choose your LLM provider",
        index=["OpenAI", "Anthropic", "Ollama (Local)"].index(load_setting('provider', 'OpenAI'))
    )

    # API Key input
    if provider in ["OpenAI", "Anthropic"]:
        # Get saved key and show masked version if it exists
        saved_key = st.session_state.get(f'{provider.lower()}_api_key', '')
        display_value = mask_key(saved_key) if saved_key and not st.session_state.get(f'{provider.lower()}_key_changed', False) else saved_key

        api_key = st.text_input(
            f"{provider} API Key",
            type="password",
            help=f"Enter your {provider} API key",
            value=st.session_state.get(f'{provider.lower()}_api_key', ''),
            placeholder=display_value if saved_key else "Enter your API key"
        )

        # Save API key to session
        if api_key:
            if api_key != saved_key:
                st.session_state[f'{provider.lower()}_key_changed'] = True
            st.session_state[f'{provider.lower()}_api_key'] = api_key

        # Test API Key button
        col1, col2 = st.columns([1, 3])
        with col1:
            test_key_clicked = st.button("🔑 Test API Key", use_container_width=True)

        # Validate API key when button is clicked
        if test_key_clicked:
            if not api_key:
                st.error("Please enter an API key first")
            else:
                with st.spinner("Validating API key..."):
                    success, message = validate_api_key(provider.lower(), api_key)

                    if success:
                        st.success(f"✅ {message}")
                        st.session_state[f'{provider.lower()}_key_validated'] = True
                    else:
                        st.error(f"❌ {message}")
                        st.session_state[f'{provider.lower()}_key_validated'] = False

        # Show validation status
        if f'{provider.lower()}_key_validated' in st.session_state:
            if st.session_state[f'{provider.lower()}_key_validated']:
                st.success("API key validated ✓")
            else:
                st.warning("API key not validated")
    else:
        # Ollama configuration
        api_key = None
        st.info("💡 Ollama runs locally and doesn't require an API key. Make sure Ollama is installed and running.")

        # Ollama host configuration
        ollama_host = st.text_input(
            "Ollama Server URL",
            value="http://localhost:11434",
            help="URL where Ollama is running (default: http://localhost:11434)"
        )
        st.session_state['ollama_host'] = ollama_host

    # Model selection
    if provider == "OpenAI":
        model = st.selectbox(
            "Model",
            ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"],
            help="Select OpenAI model"
        )
    elif provider == "Anthropic":
        model = st.selectbox(
            "Model",
            ["claude-3-opus-20240229", "claude-3-sonnet-20240229", "claude-3-haiku-20240307"],
            help="Select Claude model"
        )
    else:
        # Ollama models
        model = st.selectbox(
            "Model",
            ["llama2", "llama3", "mistral", "codellama", "phi", "gemma"],
            help="Select Ollama model (must be already pulled via 'ollama pull <model>')"
        )

    # ChromaDB path
    chroma_path = st.text_input(
        "ChromaDB Storage Path",
        value="./data/chroma",
        help="Path to store vector embeddings"
    )

    # Initialize button - only enable if API key is validated for cloud providers
    key_validated = st.session_state.get(f'{provider.lower()}_key_validated', False)
    enable_init = True

    if provider in ["OpenAI", "Anthropic"]:
        if not key_validated:
            enable_init = False
            st.info("💡 Please test your API key first before initializing Vanna")

    if st.button("🚀 Initialize Vanna", type="primary", use_container_width=True, disabled=not enable_init):
        if provider in ["OpenAI", "Anthropic"] and not api_key:
            st.error("Please enter your API key")
        else:
            with st.spinner(f"Initializing Vanna with {provider}..."):
                # Prepare initialization parameters
                init_params = {
                    'provider': 'ollama' if provider == "Ollama (Local)" else provider.lower(),
                    'api_key': api_key,
                    'model': model,
                    'chroma_path': chroma_path
                }

                # Add Ollama host if using Ollama
                if provider == "Ollama (Local)":
                    init_params['ollama_host'] = st.session_state.get('ollama_host', 'http://localhost:11434')

                vn = initialize_vanna(**init_params)

                if vn:
                    st.success(f"✅ Vanna initialized with {provider} ({model})")
                    st.balloons()
                else:
                    st.error("❌ Failed to initialize Vanna")

    st.markdown('</div>', unsafe_allow_html=True)

    # Save Settings button
    st.markdown('<div class="card-glass fade-in" style="padding: 1.5rem; margin-bottom: 1rem;">', unsafe_allow_html=True)
    st.markdown("### 💾 Save Configuration")

    save_col, _ = st.columns([1, 3])
    with save_col:
        if st.button("💾 Save Settings", use_container_width=True):
            # Save current settings
            save_setting('provider', provider)
            save_setting('model', model)
            save_setting('chroma_path', chroma_path)

            if provider in ["OpenAI", "Anthropic"] and api_key:
                # Save API key with encryption
                save_setting(f'{provider.lower()}_api_key', api_key, encrypted=True)
                save_setting(f'{provider.lower()}_key_validated',
                           st.session_state.get(f'{provider.lower()}_key_validated', False))
                # Reset change flag
                st.session_state[f'{provider.lower()}_key_changed'] = False
            elif provider == "Ollama (Local)":
                # Save Ollama configuration
                save_setting('ollama_host', st.session_state.get('ollama_host', 'http://localhost:11434'))

            st.success("✅ Settings saved successfully!")

    st.markdown('</div>', unsafe_allow_html=True)

    # Status display
    st.markdown('<div class="card-glass fade-in" style="padding: 1.5rem;">', unsafe_allow_html=True)
    st.markdown("### 📊 Current Status")

    status = get_vanna_status()

    col1, col2 = st.columns(2)
    with col1:
        if status['initialized']:
            st.markdown(f"<span class='badge badge-success'>✅ Initialized</span>", unsafe_allow_html=True)
            st.markdown(f"<p style='color: #94a3b8; margin-top: 1rem;'>Provider: <span class='badge badge-info'>{status['provider']}</span></p>", unsafe_allow_html=True)
            st.markdown(f"<p style='color: #94a3b8;'>Model: <span class='badge badge-info'>{status['model']}</span></p>", unsafe_allow_html=True)
        else:
            st.markdown("<span class='badge badge-warning'>⚠️ Not initialized</span>", unsafe_allow_html=True)

    with col2:
        if status['connected']:
            st.markdown("<span class='badge badge-success'>✅ Database connected</span>", unsafe_allow_html=True)
        else:
            st.markdown("<span class='badge badge-warning'>⚠️ No database connection</span>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Tab 2: Database Settings
with tab2:
    st.markdown('<div class="card-glass fade-in" style="padding: 2rem; margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown("### 🗄️ Database Connection")

    # Check if Vanna is initialized
    if not is_vanna_initialized():
        st.warning("⚠️ Please initialize Vanna in the LLM Provider tab first")
        st.stop()

    from src.vanna_config import get_vanna
    vn = get_vanna()

    # Database type selection
    db_type = st.selectbox(
        "Database Type",
        ["SQLite", "PostgreSQL", "MySQL", "Snowflake", "BigQuery"],
        help="Select your database type"
    )

    # Connection parameters based on type
    st.markdown("#### Connection Parameters")

    connection_params = {}

    if db_type == "SQLite":
        db_path = st.text_input(
            "Database Path",
            placeholder="/path/to/database.db",
            help="Path to your SQLite database file"
        )
        connection_params['db_path'] = db_path

    elif db_type in ["PostgreSQL", "MySQL"]:
        col1, col2 = st.columns(2)
        with col1:
            connection_params['host'] = st.text_input("Host", value="localhost")
            connection_params['dbname'] = st.text_input("Database Name")
        with col2:
            default_port = 5432 if db_type == "PostgreSQL" else 3306
            connection_params['port'] = st.number_input("Port", value=default_port)
            connection_params['user'] = st.text_input("Username")

        connection_params['password'] = st.text_input("Password", type="password")

    elif db_type == "Snowflake":
        connection_params['account'] = st.text_input("Account")
        connection_params['user'] = st.text_input("Username")
        connection_params['password'] = st.text_input("Password", type="password")
        connection_params['database'] = st.text_input("Database")
        connection_params['warehouse'] = st.text_input("Warehouse (optional)")

    elif db_type == "BigQuery":
        connection_params['project_id'] = st.text_input("Project ID")

    # Test Connection button - validate BEFORE connecting
    st.markdown("#### Test Connection")
    test_btn_col, spacer = st.columns([1, 2])
    with test_btn_col:
        test_clicked = st.button("🧪 Test Connection", use_container_width=True)

    if test_clicked:
        with st.spinner(f"Testing {db_type} connection..."):
            success, message, info = test_database_connection(db_type.lower(), **connection_params)

            if success:
                st.success(f"✅ {message}")
                # Show database info
                if info:
                    st.info(f"**Tables:** {', '.join(info.get('tables', [])[:5])}" +
                           (f" (+{len(info.get('tables', [])) - 5} more)" if len(info.get('tables', [])) > 5 else ""))
                    if 'size_kb' in info:
                        st.info(f"**Size:** {info['size_kb']} KB")
                st.session_state[f'{db_type.lower()}_db_validated'] = True
            else:
                st.error(f"❌ {message}")
                st.session_state[f'{db_type.lower()}_db_validated'] = False

    # Show validation status
    if f'{db_type.lower()}_db_validated' in st.session_state:
        if st.session_state[f'{db_type.lower()}_db_validated']:
            st.success("Database validated ✓")
        else:
            st.warning("Database not validated")

    # Connect button - only enable if validated
    st.markdown("---")
    st.markdown("#### Connect to Database")

    db_validated = st.session_state.get(f'{db_type.lower()}_db_validated', False)
    if not db_validated:
        st.info("💡 Please test the connection first before connecting Vanna")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔌 Connect to Database", type="primary", use_container_width=True, disabled=not db_validated):
            with st.spinner(f"Connecting to {db_type}..."):
                success = connect_to_database(vn, db_type, connection_params)

                if success:
                    # Get database info
                    db_info = get_database_info(vn)
                    if db_info:
                        st.success(f"✅ Connected! Found {len(db_info.get('tables', []))} tables")
                    else:
                        st.warning("Connected but couldn't retrieve database info")
                else:
                    st.error("❌ Connection failed")

    st.markdown('</div>', unsafe_allow_html=True)

    # Current connection info
    if is_connected():
        st.markdown('<div class="card-glass fade-in" style="padding: 1.5rem;">', unsafe_allow_html=True)
        st.markdown("### ✅ Current Connection")
        from src.database import get_connection_string
        st.info(get_connection_string())

        # Auto-train option
        if st.checkbox("Auto-train on database schema"):
            if st.button("🎓 Train on Information Schema"):
                from src.database import auto_train_on_information_schema
                with st.spinner("Training on database schema..."):
                    success = auto_train_on_information_schema(vn)
                    if success:
                        st.success("✅ Training completed!")

        st.markdown('</div>', unsafe_allow_html=True)

# Tab 3: Advanced Settings
with tab3:
    st.markdown('<div class="card-glass fade-in" style="padding: 2rem; margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown("### ⚙️ Advanced Configuration")

    st.markdown("#### 🎓 Training Options")
    auto_train_on_success = st.checkbox(
        "Auto-train on successful queries",
        value=True,
        help="Automatically learn from successful queries"
    )

    if auto_train_on_success:
        st.session_state.auto_train = True

    st.markdown("#### 🔍 Query Options")
    max_results = st.number_input(
        "Max Results",
        min_value=10,
        max_value=10000,
        value=1000,
        help="Maximum number of rows to return"
    )

    query_timeout = st.number_input(
        "Query Timeout (seconds)",
        min_value=10,
        max_value=300,
        value=60,
        help="Maximum time for query execution"
    )

    st.markdown("#### 🎨 Display Options")
    show_sql_always = st.checkbox(
        "Always show generated SQL",
        value=True,
        help="Display SQL for every query"
    )

    enable_visualizations = st.checkbox(
        "Enable auto-visualizations",
        value=True,
        help="Automatically generate charts for query results"
    )

    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        st.session_state.settings = {
            'max_results': max_results,
            'query_timeout': query_timeout,
            'show_sql_always': show_sql_always,
            'enable_visualizations': enable_visualizations,
            'auto_train': auto_train_on_success
        }
        st.success("✅ Settings saved!")

    st.markdown('</div>', unsafe_allow_html=True)

    # Danger Zone
    st.markdown('<div class="card-glass fade-in" style="padding: 1.5rem; border: 1px solid rgba(239, 68, 68, 0.3);">', unsafe_allow_html=True)
    st.markdown("#### ⚠️ Danger Zone")
    if st.button("🗑️ Reset All Settings", help="Clear all session data"):
        st.session_state.clear()
        st.success("✅ All settings cleared!")
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### System Information")

    st.markdown("**Python Version:**")
    import sys
    st.code(sys.version.split()[0])

    st.markdown("**Vanna Status:**")
    if VANNA_AVAILABLE:
        st.success("✅ Installed")
    else:
        st.error("❌ Not installed")

    st.markdown("**Session State Keys:**")
    st.caption(f"{len(st.session_state)} items in session")