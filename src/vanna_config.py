"""
Vanna.ai Configuration and Integration
Handles LLM setup, ChromaDB vector store, and SQL generation
"""

from typing import Optional, Dict, Any, List
import streamlit as st

try:
    from vanna.openai import OpenAI_Chat
    from vanna.anthropic import Anthropic_Chat
    from vanna.chromadb import ChromaDB_VectorStore
    VANNA_AVAILABLE = True

    # Try to import Ollama support
    try:
        from vanna.ollama import Ollama
        OLLAMA_AVAILABLE = True
    except ImportError:
        OLLAMA_AVAILABLE = False

except ImportError:
    VANNA_AVAILABLE = False
    OLLAMA_AVAILABLE = False
    print("Warning: Vanna not installed. Run: pip install 'vanna[chromadb,openai,postgres]'")


class Chat2DataVanna(ChromaDB_VectorStore, OpenAI_Chat):
    """
    Custom Vanna implementation combining ChromaDB vector store with OpenAI
    """
    def __init__(self, config=None):
        if not VANNA_AVAILABLE:
            raise ImportError("Vanna.ai is not installed")

        ChromaDB_VectorStore.__init__(self, config=config)
        OpenAI_Chat.__init__(self, config=config)


class Chat2DataVannaAnthropic(ChromaDB_VectorStore, Anthropic_Chat):
    """
    Custom Vanna implementation with Anthropic Claude
    """
    def __init__(self, config=None):
        if not VANNA_AVAILABLE:
            raise ImportError("Vanna.ai is not installed")

        ChromaDB_VectorStore.__init__(self, config=config)
        Anthropic_Chat.__init__(self, config=config)


class Chat2DataVannaOllama(ChromaDB_VectorStore, Ollama):
    """
    Custom Vanna implementation with Ollama (local models)
    """
    def __init__(self, config=None):
        if not VANNA_AVAILABLE:
            raise ImportError("Vanna.ai is not installed")
        if not OLLAMA_AVAILABLE:
            raise ImportError("Ollama support not available. Install with: pip install vanna[ollama]")

        ChromaDB_VectorStore.__init__(self, config=config)
        Ollama.__init__(self, config=config)


def initialize_vanna(
    provider: str = "openai",
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    chroma_path: str = "./data/chroma",
    ollama_host: str = "http://localhost:11434"
) -> Optional[Any]:
    """
    Initialize Vanna with specified provider and configuration

    Args:
        provider: "openai", "anthropic", or "ollama"
        api_key: API key for the provider (not needed for Ollama)
        model: Model name (e.g., "gpt-4", "claude-3-sonnet", "llama2")
        chroma_path: Path to ChromaDB storage
        ollama_host: Ollama server URL (default: http://localhost:11434)

    Returns:
        Initialized Vanna instance or None if failed
    """
    if not VANNA_AVAILABLE:
        st.error("Vanna.ai is not installed. Please install it first.")
        return None

    # Check API key only for cloud providers
    if not api_key and provider not in ["local", "ollama"]:
        st.warning(f"API key required for {provider}")
        return None

    try:
        config = {
            'model': model or get_default_model(provider),
            'path': chroma_path
        }

        # Add API key only for cloud providers
        if provider not in ["local", "ollama"]:
            config['api_key'] = api_key

        # Add Ollama-specific config
        if provider.lower() in ["local", "ollama"]:
            config['base_url'] = ollama_host

        if provider.lower() == "openai":
            vn = Chat2DataVanna(config=config)
        elif provider.lower() == "anthropic":
            vn = Chat2DataVannaAnthropic(config=config)
        elif provider.lower() in ["local", "ollama"]:
            if not OLLAMA_AVAILABLE:
                st.error("Ollama support not installed. Run: pip install vanna[ollama]")
                return None
            vn = Chat2DataVannaOllama(config=config)
        else:
            st.error(f"Unsupported provider: {provider}")
            return None

        # Store in session state
        st.session_state.vanna_instance = vn
        st.session_state.vanna_provider = provider
        st.session_state.vanna_model = config['model']

        return vn

    except Exception as e:
        st.error(f"Failed to initialize Vanna: {str(e)}")
        return None


def get_default_model(provider: str) -> str:
    """Get default model for provider"""
    defaults = {
        "openai": "gpt-4",
        "anthropic": "claude-3-sonnet-20240229",
        "local": "llama2",
        "ollama": "llama2"
    }
    return defaults.get(provider.lower(), "gpt-4")


def get_vanna() -> Optional[Any]:
    """
    Get current Vanna instance from session state

    Returns:
        Vanna instance or None
    """
    return st.session_state.get('vanna_instance')


def train_on_ddl(vn: Any, ddl: str) -> bool:
    """
    Train Vanna on DDL (Data Definition Language) statements

    Args:
        vn: Vanna instance
        ddl: SQL DDL statement

    Returns:
        True if successful
    """
    try:
        vn.train(ddl=ddl)
        return True
    except Exception as e:
        st.error(f"Failed to train on DDL: {str(e)}")
        return False


def train_on_documentation(vn: Any, documentation: str) -> bool:
    """
    Train Vanna on documentation/business context

    Args:
        vn: Vanna instance
        documentation: Business documentation text

    Returns:
        True if successful
    """
    try:
        vn.train(documentation=documentation)
        return True
    except Exception as e:
        st.error(f"Failed to train on documentation: {str(e)}")
        return False


def train_on_sql_examples(vn: Any, question: str, sql: str) -> bool:
    """
    Train Vanna on question-SQL pairs

    Args:
        vn: Vanna instance
        question: Natural language question
        sql: Corresponding SQL query

    Returns:
        True if successful
    """
    try:
        vn.train(question=question, sql=sql)
        return True
    except Exception as e:
        st.error(f"Failed to train on SQL example: {str(e)}")
        return False


def generate_sql(vn: Any, question: str) -> Optional[str]:
    """
    Generate SQL from natural language question

    Args:
        vn: Vanna instance
        question: Natural language question

    Returns:
        Generated SQL query or None
    """
    try:
        sql = vn.generate_sql(question=question)
        return sql
    except Exception as e:
        st.error(f"Failed to generate SQL: {str(e)}")
        return None


def run_sql(vn: Any, sql: str) -> Optional[Any]:
    """
    Execute SQL query and return results

    Args:
        vn: Vanna instance
        sql: SQL query to execute

    Returns:
        Query results as DataFrame or None
    """
    try:
        df = vn.run_sql(sql=sql)
        return df
    except Exception as e:
        st.error(f"Failed to execute SQL: {str(e)}")
        return None


def ask_question(vn: Any, question: str, auto_train: bool = True) -> Dict[str, Any]:
    """
    Complete workflow: question -> SQL -> results -> natural language answer

    Args:
        vn: Vanna instance
        question: Natural language question
        auto_train: Whether to auto-train on successful queries

    Returns:
        Dictionary with 'sql', 'df', 'text', 'error'
    """
    result = {
        'sql': None,
        'df': None,
        'text': None,
        'error': None
    }

    try:
        # Generate SQL
        sql = generate_sql(vn, question)
        if not sql:
            result['error'] = "Failed to generate SQL"
            return result

        result['sql'] = sql

        # Execute SQL
        df = run_sql(vn, sql)
        if df is not None:
            result['df'] = df

            # Generate natural language answer using Vanna's followup question feature
            try:
                # Use Vanna's generate_followup_questions or ask to create natural language response
                if hasattr(vn, 'generate_summary'):
                    result['text'] = vn.generate_summary(question=question, df=df)
                elif hasattr(vn, 'ask'):
                    # Use the ask method with the question and dataframe to get natural language
                    summary_prompt = f"Based on this question: '{question}', and the query results showing {len(df)} rows, provide a natural language answer."
                    result['text'] = vn.submit_prompt(summary_prompt, df_head=df.head().to_string())
                else:
                    # Fallback: Generate smart natural language response based on the data
                    result['text'] = _generate_natural_language_response(question, df)
            except Exception as e:
                # If all else fails, generate our own natural language response
                result['text'] = _generate_natural_language_response(question, df)

            # Auto-train on successful queries
            if auto_train:
                train_on_sql_examples(vn, question, sql)
        else:
            result['error'] = "Failed to execute SQL"

    except Exception as e:
        result['error'] = str(e)

    return result


def _generate_natural_language_response(question: str, df) -> str:
    """
    Generate a natural language response based on the question and dataframe results

    Args:
        question: Original question asked
        df: Pandas DataFrame with results

    Returns:
        Natural language answer string
    """
    import pandas as pd

    if df is None or len(df) == 0:
        return "No results were found for your question."

    question_lower = question.lower()

    # Count queries
    if 'how many' in question_lower or 'count' in question_lower:
        if len(df) == 1 and len(df.columns) == 1:
            count = df.iloc[0, 0]
            # Extract subject from question
            subject = _extract_subject(question_lower)
            return f"You have {count:,} {subject}."
        elif 'count' in df.columns[0].lower() or len(df.columns) == 1:
            count = df.iloc[0, 0]
            subject = _extract_subject(question_lower)
            return f"You have {count:,} {subject}."

    # List/show queries
    if 'show' in question_lower or 'list' in question_lower or 'get' in question_lower or 'what are' in question_lower:
        if len(df) == 1:
            return f"Here is the result: {df.to_dict('records')[0]}"
        else:
            return f"I found {len(df):,} results for your question. You can view them in the Data tab."

    # Aggregate queries (sum, average, etc.)
    if 'total' in question_lower or 'sum' in question_lower:
        if len(df) == 1 and len(df.columns) == 1:
            value = df.iloc[0, 0]
            return f"The total is {value:,}."

    if 'average' in question_lower or 'mean' in question_lower:
        if len(df) == 1 and len(df.columns) == 1:
            value = df.iloc[0, 0]
            return f"The average is {value:,.2f}."

    # Default response
    if len(df) == 1:
        return f"I found 1 result. The answer is: {df.iloc[0].to_dict()}"
    else:
        return f"I found {len(df):,} rows matching your query. You can view the full results in the Data tab."


def _extract_subject(question: str) -> str:
    """Extract the subject being counted from a question"""
    # Common patterns
    patterns = [
        'how many ', 'count of ', 'number of ', 'total '
    ]

    for pattern in patterns:
        if pattern in question:
            # Extract text after pattern
            subject = question.split(pattern)[-1]
            # Clean up
            subject = subject.split('do')[0].split('are')[0].split('is')[0]
            subject = subject.replace('?', '').strip()
            if subject:
                return subject

    # Fallback
    return 'records'


def get_training_plan_experimental(vn: Any) -> Optional[str]:
    """
    Get Vanna's suggested training plan (experimental)

    Args:
        vn: Vanna instance

    Returns:
        Training plan as string or None
    """
    try:
        if hasattr(vn, 'get_training_plan'):
            return vn.get_training_plan()
        return None
    except Exception as e:
        st.warning(f"Training plan not available: {str(e)}")
        return None


def get_related_training_data(vn: Any, question: str) -> List[Dict[str, Any]]:
    """
    Get training data related to a question

    Args:
        vn: Vanna instance
        question: Natural language question

    Returns:
        List of related training data
    """
    try:
        if hasattr(vn, 'get_related_training_data'):
            return vn.get_related_training_data(question=question)
        return []
    except Exception as e:
        st.warning(f"Could not retrieve related training data: {str(e)}")
        return []


def remove_training_data(vn: Any, id: str) -> bool:
    """
    Remove specific training data by ID

    Args:
        vn: Vanna instance
        id: Training data ID

    Returns:
        True if successful
    """
    try:
        if hasattr(vn, 'remove_training_data'):
            vn.remove_training_data(id=id)
            return True
        return False
    except Exception as e:
        st.error(f"Failed to remove training data: {str(e)}")
        return False


# Session state helpers
def is_vanna_initialized() -> bool:
    """Check if Vanna is initialized in session state"""
    return 'vanna_instance' in st.session_state and st.session_state.vanna_instance is not None


def get_vanna_status() -> Dict[str, Any]:
    """Get current Vanna status"""
    return {
        'initialized': is_vanna_initialized(),
        'provider': st.session_state.get('vanna_provider'),
        'model': st.session_state.get('vanna_model'),
        'connected': st.session_state.get('database_connected', False)
    }