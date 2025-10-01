"""
Query History Storage with Embeddings

Stores query history with semantic embeddings for context retrieval
Enables intelligent conversation memory and context injection
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional, Tuple, Any
from pathlib import Path
import pickle

from .embedding_service import get_embedding_service, EmbeddingService


class QueryHistory:
    """
    Manages query history with embeddings for semantic search
    """

    def __init__(self, db_path: str = "./data/query_history.db", embedding_provider: str = "simple"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self.embedding_service = get_embedding_service(embedding_provider)

        self._init_database()

    def _init_database(self):
        """Initialize database schema"""
        cursor = self.conn.cursor()

        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                title TEXT,
                database_name TEXT,
                metadata TEXT
            )
        ''')

        # Query history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS query_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                question TEXT NOT NULL,
                sql_query TEXT,
                result_summary TEXT,
                row_count INTEGER,
                execution_time_ms INTEGER,
                success BOOLEAN,
                error_message TEXT,
                embedding BLOB,
                metadata TEXT,
                FOREIGN KEY (session_id) REFERENCES sessions(session_id)
            )
        ''')

        # Indexes for performance
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_session_timestamp
            ON query_history(session_id, timestamp DESC)
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_timestamp
            ON query_history(timestamp DESC)
        ''')

        self.conn.commit()

    def create_session(
        self,
        session_id: str,
        title: Optional[str] = None,
        database_name: Optional[str] = None,
        metadata: Optional[Dict] = None
    ) -> bool:
        """Create a new conversation session"""
        try:
            cursor = self.conn.cursor()

            cursor.execute('''
                INSERT INTO sessions (session_id, title, database_name, metadata)
                VALUES (?, ?, ?, ?)
            ''', (
                session_id,
                title or "New Conversation",
                database_name,
                json.dumps(metadata) if metadata else None
            ))

            self.conn.commit()
            return True

        except sqlite3.IntegrityError:
            # Session already exists
            return False
        except Exception as e:
            print(f"Error creating session: {e}")
            return False

    def add_query(
        self,
        session_id: str,
        question: str,
        sql_query: Optional[str] = None,
        result_summary: Optional[str] = None,
        row_count: Optional[int] = None,
        execution_time_ms: Optional[int] = None,
        success: bool = True,
        error_message: Optional[str] = None,
        metadata: Optional[Dict] = None
    ) -> int:
        """
        Add a query to history with embedding

        Returns:
            Query ID
        """
        # Generate embedding for the question
        embedding = self.embedding_service.embed_text(question)
        embedding_blob = pickle.dumps(embedding)

        cursor = self.conn.cursor()

        cursor.execute('''
            INSERT INTO query_history (
                session_id, question, sql_query, result_summary,
                row_count, execution_time_ms, success, error_message,
                embedding, metadata
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            session_id,
            question,
            sql_query,
            result_summary,
            row_count,
            execution_time_ms,
            success,
            error_message,
            embedding_blob,
            json.dumps(metadata) if metadata else None
        ))

        # Update session last_active
        cursor.execute('''
            UPDATE sessions
            SET last_active = CURRENT_TIMESTAMP
            WHERE session_id = ?
        ''', (session_id,))

        self.conn.commit()

        return cursor.lastrowid

    def get_session_history(
        self,
        session_id: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Get all queries for a session"""
        cursor = self.conn.cursor()

        query = '''
            SELECT id, timestamp, question, sql_query, result_summary,
                   row_count, execution_time_ms, success, error_message, metadata
            FROM query_history
            WHERE session_id = ?
            ORDER BY timestamp DESC
        '''

        if limit:
            query += f' LIMIT {limit}'

        cursor.execute(query, (session_id,))

        rows = cursor.fetchall()

        return [
            {
                'id': row[0],
                'timestamp': row[1],
                'question': row[2],
                'sql_query': row[3],
                'result_summary': row[4],
                'row_count': row[5],
                'execution_time_ms': row[6],
                'success': bool(row[7]),
                'error_message': row[8],
                'metadata': json.loads(row[9]) if row[9] else {}
            }
            for row in rows
        ]

    def find_similar_queries(
        self,
        question: str,
        session_id: Optional[str] = None,
        limit: int = 5,
        min_similarity: float = 0.3
    ) -> List[Tuple[Dict[str, Any], float]]:
        """
        Find similar past queries using semantic search

        Args:
            question: Current question
            session_id: Limit to specific session (None for all sessions)
            limit: Max number of results
            min_similarity: Minimum similarity threshold

        Returns:
            List of (query_dict, similarity_score) tuples
        """
        # Generate embedding for current question
        query_embedding = self.embedding_service.embed_text(question)

        # Retrieve all queries with embeddings
        cursor = self.conn.cursor()

        if session_id:
            cursor.execute('''
                SELECT id, timestamp, question, sql_query, result_summary,
                       row_count, success, embedding
                FROM query_history
                WHERE session_id = ? AND success = 1
                ORDER BY timestamp DESC
                LIMIT 100
            ''', (session_id,))
        else:
            cursor.execute('''
                SELECT id, timestamp, question, sql_query, result_summary,
                       row_count, success, embedding
                FROM query_history
                WHERE success = 1
                ORDER BY timestamp DESC
                LIMIT 100
            ''')

        rows = cursor.fetchall()

        # Calculate similarities
        similar_queries = []

        for row in rows:
            try:
                stored_embedding = pickle.loads(row[7])
                similarity = self.embedding_service.similarity(query_embedding, stored_embedding)

                if similarity >= min_similarity:
                    query_dict = {
                        'id': row[0],
                        'timestamp': row[1],
                        'question': row[2],
                        'sql_query': row[3],
                        'result_summary': row[4],
                        'row_count': row[5],
                        'success': bool(row[6])
                    }
                    similar_queries.append((query_dict, similarity))

            except Exception as e:
                print(f"Error processing query {row[0]}: {e}")
                continue

        # Sort by similarity and return top K
        similar_queries.sort(key=lambda x: x[1], reverse=True)

        return similar_queries[:limit]

    def get_context_for_query(
        self,
        question: str,
        session_id: Optional[str] = None,
        max_context_queries: int = 3
    ) -> str:
        """
        Get context from similar past queries to inject into LLM prompt

        Args:
            question: Current question
            session_id: Session to search (None for all)
            max_context_queries: Max similar queries to include

        Returns:
            Formatted context string
        """
        similar = self.find_similar_queries(
            question,
            session_id,
            limit=max_context_queries,
            min_similarity=0.4
        )

        if not similar:
            return ""

        context_parts = ["## Relevant Past Queries:\n"]

        for idx, (query, similarity) in enumerate(similar, 1):
            context_parts.append(f"\n### Past Query {idx} (similarity: {similarity:.2f}):")
            context_parts.append(f"Question: {query['question']}")
            if query['sql_query']:
                context_parts.append(f"SQL: {query['sql_query']}")
            if query['result_summary']:
                context_parts.append(f"Result: {query['result_summary']}")
            context_parts.append("")

        return "\n".join(context_parts)

    def get_recent_conversation(
        self,
        session_id: str,
        limit: int = 5
    ) -> str:
        """
        Get recent conversation history formatted for LLM context

        Args:
            session_id: Session ID
            limit: Number of recent queries

        Returns:
            Formatted conversation history
        """
        history = self.get_session_history(session_id, limit=limit)

        if not history:
            return ""

        # Reverse to show oldest first
        history.reverse()

        context_parts = ["## Recent Conversation:\n"]

        for idx, query in enumerate(history, 1):
            context_parts.append(f"\n{idx}. User: {query['question']}")
            if query['success'] and query['sql_query']:
                context_parts.append(f"   SQL: {query['sql_query']}")
                if query['result_summary']:
                    context_parts.append(f"   Result: {query['result_summary']}")
            elif not query['success']:
                context_parts.append(f"   Error: {query['error_message']}")

        return "\n".join(context_parts)

    def clear_session(self, session_id: str) -> bool:
        """Clear all queries for a session"""
        try:
            cursor = self.conn.cursor()

            cursor.execute('DELETE FROM query_history WHERE session_id = ?', (session_id,))
            self.conn.commit()

            return True
        except Exception as e:
            print(f"Error clearing session: {e}")
            return False

    def delete_session(self, session_id: str) -> bool:
        """Delete a session and all its queries"""
        try:
            cursor = self.conn.cursor()

            cursor.execute('DELETE FROM query_history WHERE session_id = ?', (session_id,))
            cursor.execute('DELETE FROM sessions WHERE session_id = ?', (session_id,))

            self.conn.commit()

            return True
        except Exception as e:
            print(f"Error deleting session: {e}")
            return False

    def export_session(self, session_id: str) -> Dict[str, Any]:
        """
        Export session as JSON

        Args:
            session_id: Session to export

        Returns:
            Dictionary with session data
        """
        cursor = self.conn.cursor()

        # Get session info
        cursor.execute('''
            SELECT session_id, created_at, last_active, title, database_name, metadata
            FROM sessions
            WHERE session_id = ?
        ''', (session_id,))

        session_row = cursor.fetchone()

        if not session_row:
            return {}

        # Get all queries
        history = self.get_session_history(session_id)

        return {
            'session_id': session_row[0],
            'created_at': session_row[1],
            'last_active': session_row[2],
            'title': session_row[3],
            'database_name': session_row[4],
            'metadata': json.loads(session_row[5]) if session_row[5] else {},
            'queries': history,
            'query_count': len(history)
        }

    def get_all_sessions(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get all sessions"""
        cursor = self.conn.cursor()

        query = '''
            SELECT s.session_id, s.created_at, s.last_active, s.title, s.database_name,
                   COUNT(qh.id) as query_count
            FROM sessions s
            LEFT JOIN query_history qh ON s.session_id = qh.session_id
            GROUP BY s.session_id
            ORDER BY s.last_active DESC
        '''

        if limit:
            query += f' LIMIT {limit}'

        cursor.execute(query)

        rows = cursor.fetchall()

        return [
            {
                'session_id': row[0],
                'created_at': row[1],
                'last_active': row[2],
                'title': row[3],
                'database_name': row[4],
                'query_count': row[5]
            }
            for row in rows
        ]

    def get_statistics(self) -> Dict[str, Any]:
        """Get overall statistics"""
        cursor = self.conn.cursor()

        # Total queries
        cursor.execute('SELECT COUNT(*) FROM query_history')
        total_queries = cursor.fetchone()[0]

        # Successful queries
        cursor.execute('SELECT COUNT(*) FROM query_history WHERE success = 1')
        successful_queries = cursor.fetchone()[0]

        # Total sessions
        cursor.execute('SELECT COUNT(*) FROM sessions')
        total_sessions = cursor.fetchone()[0]

        # Average queries per session
        avg_queries = total_queries / total_sessions if total_sessions > 0 else 0

        return {
            'total_queries': total_queries,
            'successful_queries': successful_queries,
            'failed_queries': total_queries - successful_queries,
            'success_rate': successful_queries / total_queries if total_queries > 0 else 0,
            'total_sessions': total_sessions,
            'avg_queries_per_session': avg_queries
        }

    def close(self):
        """Close database connection"""
        self.conn.close()


# Global instance
_query_history = None


def get_query_history(embedding_provider: str = "simple") -> QueryHistory:
    """Get or create global query history instance"""
    global _query_history

    if _query_history is None:
        _query_history = QueryHistory(embedding_provider=embedding_provider)

    return _query_history
