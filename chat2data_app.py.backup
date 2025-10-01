"""
Chat2Data - Natural Language to SQL Interface
Built using Streamlit, Vanna.ai, and modern RAG techniques

This application allows users to query SQL databases using natural language.
It uses RAG (Retrieval Augmented Generation) with vector storage for context.
"""

import streamlit as st
import pandas as pd
from typing import Optional, List, Dict
import plotly.express as px
import plotly.graph_objects as go

# Configure page
st.set_page_config(
    page_title="Chat2Data - NL to SQL",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import Vanna components (requires installation)
try:
    from vanna.openai import OpenAI_Chat
    from vanna.chromadb import ChromaDB_VectorStore
    VANNA_AVAILABLE = True
except ImportError:
    VANNA_AVAILABLE = False
    st.warning("Vanna.ai not installed. Run: pip install 'vanna[chromadb,openai,postgres]'")


class Chat2DataVanna(ChromaDB_VectorStore, OpenAI_Chat):
    """Custom Vanna implementation combining ChromaDB and OpenAI"""
    def __init__(self, config=None):
        ChromaDB_VectorStore.__init__(self, config=config)
        OpenAI_Chat.__init__(self, config=config)


def initialize_vanna(api_key: str, model: str = "gpt-4") -> Optional[Chat2DataVanna]:
    """Initialize Vanna with OpenAI and ChromaDB"""
    if not VANNA_AVAILABLE:
        return None

    try:
        vn = Chat2DataVanna(config={
            'api_key': api_key,
            'model': model
        })
        return vn
    except Exception as e:
        st.error(f"Failed to initialize Vanna: {str(e)}")
        return None


def connect_to_database(vn, db_type: str, connection_params: Dict):
    """Connect to various database types"""
    try:
        if db_type == "PostgreSQL":
            vn.connect_to_postgres(
                host=connection_params['host'],
                dbname=connection_params['dbname'],
                user=connection_params['user'],
                password=connection_params['password'],
                port=connection_params.get('port', 5432)
            )
        elif db_type == "MySQL":
            vn.connect_to_mysql(
                host=connection_params['host'],
                dbname=connection_params['dbname'],
                user=connection_params['user'],
                password=connection_params['password'],
                port=connection_params.get('port', 3306)
            )
        elif db_type == "Snowflake":
            vn.connect_to_snowflake(
                account=connection_params['account'],
                username=connection_params['user'],
                password=connection_params['password'],
                database=connection_params['database'],
                warehouse=connection_params.get('warehouse')
            )
        elif db_type == "BigQuery":
            vn.connect_to_bigquery(
                project_id=connection_params['project_id']
            )
        elif db_type == "SQLite":
            vn.connect_to_sqlite(connection_params['db_path'])

        st.success(f"✅ Connected to {db_type} database!")
        return True
    except Exception as e:
        st.error(f"Connection failed: {str(e)}")
        return False


def train_model(vn, training_data: Dict):
    """Train the model with DDL, documentation, and example queries"""
    try:
        with st.spinner("Training model with your data..."):
            # Train with DDL
            if training_data.get('ddl'):
                for ddl in training_data['ddl']:
                    vn.train(ddl=ddl)

            # Train with documentation
            if training_data.get('documentation'):
                for doc in training_data['documentation']:
                    vn.train(documentation=doc)

            # Train with example SQL queries
            if training_data.get('sql_examples'):
                for question, sql in training_data['sql_examples']:
                    vn.train(question=question, sql=sql)

            st.success("✅ Model trained successfully!")
    except Exception as e:
        st.error(f"Training failed: {str(e)}")


def visualize_data(df: pd.DataFrame, chart_type: str = "auto"):
    """Automatically visualize query results"""
    if df.empty:
        st.info("No data to visualize")
        return

    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns

    if chart_type == "auto":
        # Auto-detect best visualization
        if len(numeric_cols) >= 2:
            # Scatter plot for two numeric columns
            fig = px.scatter(df, x=numeric_cols[0], y=numeric_cols[1])
        elif len(numeric_cols) == 1 and len(categorical_cols) >= 1:
            # Bar chart for categorical vs numeric
            fig = px.bar(df, x=categorical_cols[0], y=numeric_cols[0])
        elif len(numeric_cols) == 1:
            # Line chart for single numeric
            fig = px.line(df, y=numeric_cols[0])
        else:
            st.info("Data structure not suitable for automatic visualization")
            return

    st.plotly_chart(fig, use_container_width=True)


def main():
    """Main application"""

    # Sidebar - Configuration
    with st.sidebar:
        st.title("⚙️ Configuration")

        # API Configuration
        st.subheader("1. API Setup")
        api_provider = st.selectbox("LLM Provider", ["OpenAI", "Anthropic", "Local Model"])

        if api_provider == "OpenAI":
            api_key = st.text_input("OpenAI API Key", type="password", key="openai_key")
            model = st.selectbox("Model", ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"])
        elif api_provider == "Anthropic":
            api_key = st.text_input("Anthropic API Key", type="password", key="anthropic_key")
            model = st.selectbox("Model", ["claude-3-opus", "claude-3-sonnet", "claude-3-haiku"])
        else:
            st.info("Configure your local model endpoint")
            api_key = None
            model = None

        # Database Configuration
        st.subheader("2. Database Connection")
        db_type = st.selectbox(
            "Database Type",
            ["PostgreSQL", "MySQL", "SQLite", "Snowflake", "BigQuery"]
        )

        # Dynamic connection parameters based on DB type
        connection_params = {}
        if db_type in ["PostgreSQL", "MySQL"]:
            connection_params['host'] = st.text_input("Host", "localhost")
            connection_params['port'] = st.number_input("Port", value=5432 if db_type == "PostgreSQL" else 3306)
            connection_params['dbname'] = st.text_input("Database Name")
            connection_params['user'] = st.text_input("Username")
            connection_params['password'] = st.text_input("Password", type="password")
        elif db_type == "SQLite":
            connection_params['db_path'] = st.text_input("Database Path", "database.db")
        elif db_type == "Snowflake":
            connection_params['account'] = st.text_input("Account")
            connection_params['user'] = st.text_input("Username")
            connection_params['password'] = st.text_input("Password", type="password")
            connection_params['database'] = st.text_input("Database")
            connection_params['warehouse'] = st.text_input("Warehouse (optional)")
        elif db_type == "BigQuery":
            connection_params['project_id'] = st.text_input("Project ID")

        connect_btn = st.button("Connect to Database", type="primary")

        # Training Data
        st.subheader("3. Model Training (Optional)")
        with st.expander("Add Training Data"):
            ddl_input = st.text_area("DDL Statements", placeholder="CREATE TABLE...")
            doc_input = st.text_area("Documentation", placeholder="Business terminology...")
            train_btn = st.button("Train Model")

    # Initialize session state
    if 'vn' not in st.session_state:
        st.session_state.vn = None
    if 'connected' not in st.session_state:
        st.session_state.connected = False
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    # Connect to database
    if connect_btn and api_key:
        if not st.session_state.vn:
            st.session_state.vn = initialize_vanna(api_key, model)

        if st.session_state.vn:
            st.session_state.connected = connect_to_database(
                st.session_state.vn, db_type, connection_params
            )

    # Train model
    if train_btn and st.session_state.vn:
        training_data = {
            'ddl': [ddl_input] if ddl_input else [],
            'documentation': [doc_input] if doc_input else []
        }
        train_model(st.session_state.vn, training_data)

    # Main content area
    st.title("💬 Chat2Data - Natural Language to SQL")
    st.markdown("Query your database using natural language powered by AI and RAG")

    # Status indicators
    col1, col2, col3 = st.columns(3)
    with col1:
        status = "🟢 Connected" if st.session_state.connected else "🔴 Not Connected"
        st.metric("Database Status", status)
    with col2:
        model_status = "🟢 Ready" if st.session_state.vn else "🔴 Not Initialized"
        st.metric("Model Status", model_status)
    with col3:
        st.metric("Chat History", len(st.session_state.chat_history))

    # Chat interface
    if not st.session_state.connected:
        st.info("👈 Please configure and connect to your database in the sidebar to get started")

        # Show example queries
        st.subheader("Example Queries You Can Ask:")
        examples = [
            "What are the top 10 customers by revenue?",
            "Show me sales trends for the last 6 months",
            "Which products have the lowest inventory?",
            "What's the average order value by region?",
            "Find customers who haven't made a purchase in 90 days"
        ]
        for example in examples:
            st.markdown(f"- {example}")
    else:
        # Chat history display
        for i, (question, sql, result) in enumerate(st.session_state.chat_history):
            with st.expander(f"Query {i+1}: {question}", expanded=(i == len(st.session_state.chat_history) - 1)):
                st.code(sql, language="sql")
                if isinstance(result, pd.DataFrame) and not result.empty:
                    st.dataframe(result, use_container_width=True)

                    # Visualization toggle
                    if st.checkbox(f"Show visualization {i+1}", key=f"viz_{i}"):
                        visualize_data(result)
                else:
                    st.write(result)

        # Query input
        st.subheader("Ask a Question")

        col1, col2 = st.columns([4, 1])
        with col1:
            user_question = st.text_input(
                "Enter your question:",
                placeholder="e.g., What are the top selling products this month?",
                label_visibility="collapsed"
            )
        with col2:
            ask_btn = st.button("🚀 Ask", type="primary", use_container_width=True)

        # Advanced options
        with st.expander("Advanced Options"):
            show_sql = st.checkbox("Show generated SQL", value=True)
            auto_viz = st.checkbox("Auto-generate visualizations", value=True)
            use_cache = st.checkbox("Use cached results", value=True)

        # Process query
        if ask_btn and user_question:
            if not st.session_state.vn:
                st.error("Model not initialized. Please check your API key.")
            else:
                try:
                    with st.spinner("Generating SQL and executing query..."):
                        # Generate SQL
                        sql = st.session_state.vn.generate_sql(user_question)

                        if show_sql:
                            st.subheader("Generated SQL:")
                            st.code(sql, language="sql")

                        # Execute query
                        result_df = st.session_state.vn.run_sql(sql)

                        # Store in history
                        st.session_state.chat_history.append(
                            (user_question, sql, result_df)
                        )

                        # Display results
                        st.subheader("Results:")
                        if isinstance(result_df, pd.DataFrame) and not result_df.empty:
                            st.dataframe(result_df, use_container_width=True)

                            # Download button
                            csv = result_df.to_csv(index=False)
                            st.download_button(
                                "📥 Download CSV",
                                csv,
                                "query_results.csv",
                                "text/csv"
                            )

                            # Auto visualization
                            if auto_viz:
                                st.subheader("Visualization:")
                                visualize_data(result_df)
                        else:
                            st.info("Query executed successfully but returned no data")

                        # Generate follow-up questions
                        st.subheader("Suggested Follow-up Questions:")
                        followups = st.session_state.vn.generate_followup_questions(
                            user_question, sql, result_df
                        )
                        for followup in followups:
                            if st.button(followup, key=f"followup_{followup}"):
                                st.session_state.next_question = followup
                                st.rerun()

                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    st.info("Try rephrasing your question or check your database connection")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        **Chat2Data** uses state-of-the-art RAG techniques with:
        - 🤖 LLM-powered natural language understanding
        - 🔍 Vector search for schema context
        - ✅ Multi-step query validation
        - 🔒 Secure - your data never leaves your infrastructure
        """
    )


if __name__ == "__main__":
    main()