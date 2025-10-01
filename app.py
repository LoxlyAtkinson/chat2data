"""
Chat2Data - Home Page
Multi-database chat interface with natural language querying
"""

import streamlit as st
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Import UI components
from src.ui.components import load_css, render_header, render_stat_card

# Configure page
st.set_page_config(
    page_title="Chat2Data - Natural Language to SQL",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS from assets directory
load_css()

# Initialize session state
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.selected_files = {}
    st.session_state.knowledge_base = {}
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.title("💬 Chat2Data")
    st.markdown("**Explore • Connect • Analyse**")
    st.markdown("---")

    st.markdown("### 🧭 Navigation")
    st.info("Use the pages menu above to navigate to:")
    st.markdown("""
    - **📁 Data Sources** - Scan and select files
    - **🎓 Learning Mode** - Teach the AI
    - **💬 Chat** - Ask questions
    - **⚙️ Settings** - Configure
    """)

    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Files", len(st.session_state.selected_files))
    with col2:
        st.metric("Queries", len(st.session_state.chat_history))

# Main content - Enhanced header with new UI components
st.markdown('<div class="fade-in" style="text-align: center; padding: 2rem 0;">', unsafe_allow_html=True)
render_header(
    title="Chat2Data",
    subtitle="Explore your databases using natural language. Connect to SQL databases, teach the AI about your data, and get instant insights.",
    icon="💬"
)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# Feature cards with enhanced glass effect
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='card-feature slide-in-up'>
        <div class='feature-icon'>📁</div>
        <h3 style='color: white; margin-bottom: 1rem;'>Data Sources</h3>
        <p style='color: #cbd5e1;'>Scan folders, identify data files, and manage your data sources.
        Supports CSV, Excel, SQLite, and database connections.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card-feature slide-in-up stagger-1'>
        <div class='feature-icon'>🎓</div>
        <h3 style='color: white; margin-bottom: 1rem;'>Learning Mode</h3>
        <p style='color: #cbd5e1;'>Teach the AI about your data relationships, business rules, and
        domain knowledge through an interactive interface.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='card-feature slide-in-up stagger-2'>
        <div class='feature-icon'>💬</div>
        <h3 style='color: white; margin-bottom: 1rem;'>Chat Interface</h3>
        <p style='color: #cbd5e1;'>Ask questions in natural language and get accurate SQL queries
        with visualizations and results.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Getting Started
st.markdown("## 🚀 Getting Started")

st.markdown("""
### Step 1: Connect Your Data
Navigate to the **📁 Data Sources** page to:
- Scan folders for data files
- Connect to SQL databases
- Select files to analyze

### Step 2: Teach the AI (Optional)
Use **🎓 Learning Mode** to:
- Describe your data in business terms
- Define relationships between tables
- Add business rules and synonyms

### Step 3: Start Chatting
Go to **💬 Chat** to:
- Ask questions in natural language
- View generated SQL queries
- Explore results with visualizations
""")

st.markdown("---")

# System Status
st.markdown("## 📊 System Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("✅ **Streamlit**: Running")

with col2:
    try:
        import vanna
        st.success("✅ **Vanna AI**: Installed")
    except ImportError:
        st.error("❌ **Vanna AI**: Not installed")

with col3:
    try:
        import chromadb
        st.success("✅ **ChromaDB**: Installed")
    except ImportError:
        st.warning("⚠️ **ChromaDB**: Not installed")

st.markdown("---")

# Footer
st.markdown("""
<div style='text-align: center; padding: 2rem 0; color: #64748b; font-size: 0.9rem;'>
    <p>Built with state-of-the-art RAG techniques • Powered by Vanna.ai</p>
    <p>🤖 LLM-powered • 🔍 Vector search • ✅ Answer verification</p>
</div>
""", unsafe_allow_html=True)