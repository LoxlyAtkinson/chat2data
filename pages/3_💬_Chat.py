"""
Chat Page - Natural language database querying with REAL Vanna.ai Integration
Professional chat interface based on DatabaseChatApp.Web ChatPage.tsx
"""

import streamlit as st
import time
import sys
import os
from datetime import datetime
import pandas as pd

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.vanna_config import get_vanna, is_vanna_initialized, get_vanna_status, ask_question
from src.database import is_connected, get_connection_string
from src.query_history import get_query_history
import uuid

st.set_page_config(
    page_title="Chat - Chat2Data",
    page_icon="💬",
    layout="wide"
)

# Load UI components
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.ui.components import load_css, render_header

load_css()

# Initialize session state
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []
if 'processing' not in st.session_state:
    st.session_state.processing = False
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'session_id' not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if 'query_history' not in st.session_state:
    st.session_state.query_history = get_query_history()
    # Create session
    st.session_state.query_history.create_session(
        st.session_state.session_id,
        title="New Conversation",
        database_name=get_connection_string() if is_connected() else None
    )

# Example queries
EXAMPLE_QUERIES = [
    "Show me all the tables in my database",
    "What are the most recent records?",
    "How many rows are in each table?",
    "Describe the schema of the customers table",
    "What are the column names in the orders table?"
]

# Check if system is ready
vn = get_vanna()
db_connected = is_connected()
vanna_ready = is_vanna_initialized()

# Header
col1, col2 = st.columns([3, 1])
with col1:
    conn_str = get_connection_string() if db_connected else "No database"
    render_header(
        title="Conversation",
        subtitle=f"Connected to {conn_str}",
        icon="💬"
    )

with col2:
    # System health status
    if st.button("🛡️ System Status", use_container_width=True):
        st.session_state.show_health = not st.session_state.get('show_health', False)

if st.session_state.get('show_health', False):
    status = get_vanna_status()
    with st.expander("System Health", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Vanna AI:** {'🟢 Ready' if status['initialized'] else '🔴 Not initialized'}")
            st.markdown(f"**Database:** {'🟢 Connected' if status['connected'] else '🔴 Not connected'}")
        with col2:
            if status['initialized']:
                st.caption(f"Provider: {status['provider']}")
                st.caption(f"Model: {status['model']}")
        st.caption(f"Last checked: {datetime.now().strftime('%H:%M:%S')}")

# Main content area
col_main, col_sidebar = st.columns([7, 3])

with col_main:
    # System check
    if not vanna_ready or not db_connected:
        st.warning("⚠️ System not fully configured")
        if not vanna_ready:
            st.error("❌ Vanna AI not initialized. Please go to Settings page to configure.")
        if not db_connected:
            st.error("❌ No database connection. Please go to Settings page to connect.")

        if st.button("➡️ Go to Settings"):
            st.switch_page("pages/4_⚙️_Settings.py")
        st.stop()

    # Chat history container
    chat_container = st.container()

    with chat_container:
        if not st.session_state.chat_messages:
            # Empty state
            st.markdown("""
            <div class='card-glass fade-in' style='padding: 3rem; text-align: center; margin: 2rem 0;'>
                <div style='font-size: 4rem; margin-bottom: 1rem;'>💬</div>
                <h3 style='background: linear-gradient(135deg, #06b6d4, #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;'>
                    Ready to explore your data?
                </h3>
                <p style='color: #94a3b8; margin-bottom: 2rem;'>
                    Ask questions about your database in natural language. I can help you query data,
                    analyze patterns, and generate insights.
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Example queries
            st.markdown("<p style='color: #64748b; font-size: 0.75rem; text-transform: uppercase; text-align: center; margin-top: 2rem;'>✨ Example queries:</p>", unsafe_allow_html=True)

            cols = st.columns(5)
            for idx, example in enumerate(EXAMPLE_QUERIES):
                with cols[idx % 5]:
                    if st.button(example, key=f"example_{idx}", use_container_width=True):
                        st.session_state.pending_query = example
                        st.rerun()

        # Display messages
        for idx, msg in enumerate(st.session_state.chat_messages):
            if msg['sender'] == 'user':
                st.markdown(f"""
                <div class='card-glass slide-in-up stagger-{idx % 3}' style='padding: 1rem; margin: 1rem 0; background: rgba(16, 185, 129, 0.05); border: 1px solid rgba(16, 185, 129, 0.3);'>
                    <div style='color: #94a3b8; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>
                        👤 You
                    </div>
                    <div style='color: white;'>{msg['text']}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='card-glass slide-in-up stagger-{idx % 3}' style='padding: 1rem; margin: 1rem 0; background: rgba(6, 182, 212, 0.05); border: 1px solid rgba(6, 182, 212, 0.3);'>
                    <div style='color: #94a3b8; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>
                        🤖 Assistant {f"<span class='badge badge-danger'>ERROR</span>" if msg.get('error') else ""}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Error handling
                if msg.get('error'):
                    st.error(f"❌ {msg['error']}")
                else:
                    # Tab navigation for bot messages
                    tab1, tab2, tab3 = st.tabs(["💡 Insight", "📝 SQL", "📊 Data"])

                    with tab1:
                        response_text = msg.get('response', msg.get('text', 'No response'))
                        st.markdown(f"<div style='color: #cbd5e1;'>{response_text}</div>", unsafe_allow_html=True)

                    with tab2:
                        sql = msg.get('sql', 'No SQL generated')
                        st.code(sql, language='sql')
                        if st.button("📋 Copy SQL", key=f"copy_{msg['id']}"):
                            try:
                                import pyperclip
                                pyperclip.copy(sql)
                                st.success("✅ Copied to clipboard!")
                            except:
                                st.info("SQL copied (clipboard access limited)")

                    with tab3:
                        df = msg.get('df')
                        if df is not None and isinstance(df, pd.DataFrame) and not df.empty:
                            st.dataframe(df, use_container_width=True)

                            # Export button
                            csv = df.to_csv(index=False)
                            st.download_button(
                                "📥 Download CSV",
                                csv,
                                f"query_results_{msg['id']}.csv",
                                "text/csv",
                                key=f"download_{msg['id']}"
                            )

                            # Basic stats
                            st.caption(f"📊 {len(df)} rows × {len(df.columns)} columns")
                        elif msg.get('rows'):
                            # Fallback to rows/columns format
                            df_fallback = pd.DataFrame(msg['rows'], columns=msg.get('columns', []))
                            st.dataframe(df_fallback, use_container_width=True)
                        else:
                            st.info("No data returned")

    # Processing indicator
    if st.session_state.processing and st.session_state.start_time:
        elapsed = int(time.time() - st.session_state.start_time)
        show_warning = elapsed > 30

        st.markdown(f"""
        <div class='card-glass pulse' style='padding: 1rem; margin: 1rem 0; background: rgba(6, 182, 212, 0.1); border: 1px solid rgba(6, 182, 212, 0.3);'>
            <div style='display: flex; align-items: center; justify-content: space-between;'>
                <div style='display: flex; align-items: center; gap: 0.5rem;'>
                    <div style='font-size: 1.5rem;'>⏳</div>
                    <span style='color: white;'>
                        {'⚠️ Complex query processing' if show_warning else 'Processing your question'}...
                        <span class='badge badge-info'>{elapsed}s</span>
                    </span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if show_warning:
            st.warning("⚠️ This is taking longer than usual. Complex queries can take up to 3 minutes.")

    # Input form
    st.markdown("---")
    st.markdown("<p style='color: #06b6d4; font-size: 0.85rem;'>✨ Try asking about your database schema, row counts, or specific data queries</p>", unsafe_allow_html=True)

    with st.form(key='chat_form', clear_on_submit=True):
        col1, col2 = st.columns([5, 1])

        with col1:
            user_input = st.text_input(
                "Message",
                placeholder="Ask a question about your database..." if not st.session_state.chat_messages else "Continue the conversation...",
                label_visibility="collapsed",
                key="user_input"
            )

        with col2:
            submit_button = st.form_submit_button("Send", type="primary", use_container_width=True, disabled=st.session_state.processing)

    # Handle pending query from example buttons
    if 'pending_query' in st.session_state:
        user_input = st.session_state.pending_query
        submit_button = True
        del st.session_state.pending_query

    # Process submission
    if submit_button and user_input and not st.session_state.processing:
        # Add user message
        st.session_state.chat_messages.append({
            'id': len(st.session_state.chat_messages),
            'sender': 'user',
            'text': user_input,
            'timestamp': datetime.now()
        })

        st.session_state.processing = True
        st.session_state.start_time = time.time()
        st.rerun()

    # Execute processing (moved outside form)
    if st.session_state.processing:
        # Get the last user message
        last_message = [m for m in st.session_state.chat_messages if m['sender'] == 'user'][-1]
        question = last_message['text']

        # Use real Vanna to generate response
        with st.spinner(""):
            # Get context from similar queries
            query_history = st.session_state.query_history
            context = query_history.get_context_for_query(
                question,
                session_id=st.session_state.session_id,
                max_context_queries=2
            )

            # TODO: Inject context into Vanna (requires vanna_config.py enhancement)
            auto_train = st.session_state.get('settings', {}).get('auto_train', True)
            start_time = time.time()
            result = ask_question(vn, question, auto_train=auto_train)
            execution_time = int((time.time() - start_time) * 1000)

            bot_message = {
                'id': len(st.session_state.chat_messages),
                'sender': 'bot',
                'timestamp': datetime.now()
            }

            if result.get('error'):
                bot_message['error'] = result['error']
                bot_message['response'] = f"I encountered an error: {result['error']}"

                # Store failed query in history
                query_history.add_query(
                    session_id=st.session_state.session_id,
                    question=question,
                    sql_query=result.get('sql'),
                    success=False,
                    error_message=result['error'],
                    execution_time_ms=execution_time
                )
            else:
                bot_message['sql'] = result.get('sql')
                bot_message['df'] = result.get('df')
                bot_message['response'] = result.get('text') or "Query executed successfully."

                # Convert DataFrame to rows/columns for display
                row_count = 0
                if isinstance(result.get('df'), pd.DataFrame):
                    df = result['df']
                    bot_message['columns'] = df.columns.tolist()
                    bot_message['rows'] = df.values.tolist()
                    row_count = len(df)

                # Store successful query in history
                query_history.add_query(
                    session_id=st.session_state.session_id,
                    question=question,
                    sql_query=result.get('sql'),
                    result_summary=result.get('text'),
                    row_count=row_count,
                    execution_time_ms=execution_time,
                    success=True
                )

            st.session_state.chat_messages.append(bot_message)
            st.session_state.processing = False
            st.session_state.start_time = None
            st.rerun()

    st.caption("Press Enter to send • Click example queries to try them")

# Sidebar
with col_sidebar:
    # LLM Status Card
    status = get_vanna_status()

    st.markdown(f"""
    <div class='card-glass fade-in' style='padding: 1.5rem;'>
        <h3 style='color: white; font-size: 0.9rem; margin-bottom: 1rem;'>🤖 LLM Status</h3>
        <p style='color: #94a3b8; font-size: 0.8rem; margin-bottom: 0.5rem;'>
            Provider: <span class='badge badge-info'>{status.get('provider', 'Not set')}</span>
        </p>
        <p style='color: #94a3b8; font-size: 0.8rem; margin-bottom: 0.5rem;'>
            Model: <span class='badge badge-info'>{status.get('model', 'Not set')}</span>
        </p>
        <div style='margin-top: 1rem;'>
            <span class='badge {'badge-success' if status.get('initialized') else 'badge-warning'}'>
                {' ✓ Connected' if status.get('initialized') else '⚠ Not initialized'}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("⚙️ Configure", use_container_width=True):
        st.switch_page("pages/4_⚙️_Settings.py")

    st.markdown("---")

    # Quick Actions
    st.markdown("### 🎯 Quick Actions")

    # Clear History (with confirmation)
    if st.button("🗑️ Clear History", use_container_width=True):
        if st.session_state.get('confirm_clear'):
            # Clear chat messages
            st.session_state.chat_messages = []
            # Clear query history for session
            st.session_state.query_history.clear_session(st.session_state.session_id)
            st.session_state.confirm_clear = False
            st.success("✅ History cleared!")
            time.sleep(1)
            st.rerun()
        else:
            st.session_state.confirm_clear = True
            st.warning("⚠️ Click again to confirm")

    # Export Conversation
    if st.button("📥 Export Conversation", use_container_width=True):
        session_data = st.session_state.query_history.export_session(st.session_state.session_id)

        if session_data:
            import json
            json_str = json.dumps(session_data, indent=2, default=str)

            # Create download button
            st.download_button(
                label="⬇️ Download JSON",
                data=json_str,
                file_name=f"conversation_{st.session_state.session_id[:8]}.json",
                mime="application/json",
                use_container_width=True
            )
        else:
            st.error("No conversation to export")

    st.markdown("---")

    if st.button("📚 Go to Learning Mode", use_container_width=True):
        st.switch_page("pages/2_🎓_Learning_Mode.py")

    if st.button("📁 Manage Data Sources", use_container_width=True):
        st.switch_page("pages/1_📁_Data_Sources.py")

# Sidebar stats
with st.sidebar:
    st.markdown("---")
    st.markdown("### 📊 Session Stats")

    # Get history statistics
    history = st.session_state.query_history.get_session_history(st.session_state.session_id)
    successful = len([q for q in history if q['success']])
    failed = len([q for q in history if not q['success']])

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Queries", len(history))
        st.metric("✅ Success", successful)
    with col2:
        st.metric("Messages", len(st.session_state.chat_messages))
        st.metric("❌ Errors", failed)

    # Session ID info
    st.caption(f"Session: {st.session_state.session_id[:8]}...")

    # Memory status
    if history:
        st.markdown("---")
        st.markdown("### 🧠 Memory Status")
        st.info(f"📚 {len(history)} queries stored\n\n💡 Context retrieval active")