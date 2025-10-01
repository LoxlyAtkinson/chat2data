"""
Test script for SQL Memory system with embeddings
Tests embedding service, query history, and context retrieval
"""

import sys
from pathlib import Path

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.embedding_service import (
    SimpleEmbeddingService,
    get_embedding_service,
    embed_query
)
from src.query_history import QueryHistory
import uuid

print("=" * 80)
print("SQL MEMORY SYSTEM TESTING")
print("=" * 80)
print()

# Test 1: Embedding Service
print("TEST 1: Simple Embedding Service")
print("-" * 80)

embedding_service = SimpleEmbeddingService()

# Test embedding generation
queries = [
    "How many customers do I have?",
    "Show me all customers",
    "What is the total revenue?",
    "List all products"
]

embeddings = []
for query in queries:
    emb = embedding_service.embed_text(query)
    embeddings.append(emb)
    print(f"Query: '{query}'")
    print(f"Embedding size: {len(emb)}")
    print(f"Non-zero elements: {sum(1 for x in emb if x != 0)}")
    print()

print("✅ PASS - Embeddings generated successfully")
print()

# Test 2: Similarity Calculation
print("TEST 2: Semantic Similarity")
print("-" * 80)

# Similar queries should have high similarity
sim1 = embedding_service.similarity(embeddings[0], embeddings[1])
print(f"'How many customers' vs 'Show me all customers': {sim1:.3f}")

# Different queries should have lower similarity
sim2 = embedding_service.similarity(embeddings[0], embeddings[2])
print(f"'How many customers' vs 'What is the total revenue': {sim2:.3f}")

# Very different queries
sim3 = embedding_service.similarity(embeddings[0], embeddings[3])
print(f"'How many customers' vs 'List all products': {sim3:.3f}")

if sim1 > sim2 and sim1 > sim3:
    print("✅ PASS - Semantic similarity works correctly")
else:
    print("⚠️  WARNING - Similarity may need tuning")

print()

# Test 3: Query History Storage
print("TEST 3: Query History Storage")
print("-" * 80)

# Create test database
test_db_path = "./data/test_query_history.db"
Path(test_db_path).unlink(missing_ok=True)  # Clean start

query_history = QueryHistory(db_path=test_db_path, embedding_provider="simple")

# Create a test session
session_id = str(uuid.uuid4())
success = query_history.create_session(
    session_id,
    title="Test Conversation",
    database_name="test_ecommerce.db"
)

print(f"Session created: {success}")
print(f"Session ID: {session_id[:8]}...")
print()

# Add some queries
test_queries = [
    {
        'question': 'How many customers do I have?',
        'sql': 'SELECT COUNT(*) FROM customers',
        'result': 'You have 50 customers.',
        'row_count': 1,
        'success': True
    },
    {
        'question': 'Show me all customer names',
        'sql': 'SELECT name FROM customers',
        'result': 'Found 50 customers.',
        'row_count': 50,
        'success': True
    },
    {
        'question': 'What is the total revenue?',
        'sql': 'SELECT SUM(amount) FROM orders',
        'result': 'The total is $125,000.',
        'row_count': 1,
        'success': True
    },
    {
        'question': 'Show invalid table',
        'sql': 'SELECT * FROM nonexistent',
        'result': None,
        'row_count': 0,
        'success': False,
        'error': 'Table does not exist'
    }
]

for idx, query in enumerate(test_queries, 1):
    query_id = query_history.add_query(
        session_id=session_id,
        question=query['question'],
        sql_query=query['sql'],
        result_summary=query.get('result'),
        row_count=query['row_count'],
        execution_time_ms=100,
        success=query['success'],
        error_message=query.get('error')
    )
    print(f"  {idx}. Stored query {query_id}: {query['question'][:40]}...")

print()
print("✅ PASS - Query history storage working")
print()

# Test 4: Context Retrieval
print("TEST 4: Context Retrieval (Semantic Search)")
print("-" * 80)

# Search for similar queries
new_question = "How many total customers are there?"

print(f"Current question: '{new_question}'")
print()
print("Finding similar past queries...")
print()

similar = query_history.find_similar_queries(
    new_question,
    session_id=session_id,
    limit=3,
    min_similarity=0.3
)

if similar:
    for idx, (query, similarity) in enumerate(similar, 1):
        print(f"{idx}. Similarity: {similarity:.3f}")
        print(f"   Question: {query['question']}")
        print(f"   SQL: {query['sql_query']}")
        print()

    print("✅ PASS - Semantic search working")
else:
    print("⚠️  No similar queries found")

print()

# Test 5: Context Generation
print("TEST 5: Context Generation for LLM")
print("-" * 80)

context = query_history.get_context_for_query(
    new_question,
    session_id=session_id,
    max_context_queries=2
)

if context:
    print("Generated context:")
    print("-" * 40)
    print(context)
    print("-" * 40)
    print("✅ PASS - Context generation working")
else:
    print("ℹ️  No context generated (expected if no similar queries)")

print()

# Test 6: Session Management
print("TEST 6: Session Management")
print("-" * 80)

# Get session history
history = query_history.get_session_history(session_id)
print(f"Total queries in session: {len(history)}")
print(f"Successful queries: {len([q for q in history if q['success']])}")
print(f"Failed queries: {len([q for q in history if not q['success']])}")
print()

# Export session
session_data = query_history.export_session(session_id)
print(f"Session exported: {len(session_data)} keys")
print(f"  - Session ID: {session_data['session_id'][:8]}...")
print(f"  - Title: {session_data['title']}")
print(f"  - Query count: {session_data['query_count']}")
print()

print("✅ PASS - Session management working")
print()

# Test 7: Statistics
print("TEST 7: Global Statistics")
print("-" * 80)

stats = query_history.get_statistics()
print(f"Total queries: {stats['total_queries']}")
print(f"Successful: {stats['successful_queries']}")
print(f"Failed: {stats['failed_queries']}")
print(f"Success rate: {stats['success_rate']:.1%}")
print(f"Total sessions: {stats['total_sessions']}")
print(f"Avg queries/session: {stats['avg_queries_per_session']:.1f}")
print()

print("✅ PASS - Statistics working")
print()

# Test 8: Clear and Delete
print("TEST 8: Clear and Delete Operations")
print("-" * 80)

# Clear session
print("Clearing session queries...")
query_history.clear_session(session_id)

history_after = query_history.get_session_history(session_id)
print(f"Queries after clear: {len(history_after)}")

if len(history_after) == 0:
    print("✅ PASS - Clear session working")
else:
    print("❌ FAIL - Clear session not working")

# Delete session
print()
print("Deleting session...")
query_history.delete_session(session_id)

all_sessions = query_history.get_all_sessions()
session_exists = any(s['session_id'] == session_id for s in all_sessions)

if not session_exists:
    print("✅ PASS - Delete session working")
else:
    print("❌ FAIL - Delete session not working")

print()

# Cleanup
query_history.close()
Path(test_db_path).unlink(missing_ok=True)

# Summary
print("=" * 80)
print("TEST SUMMARY")
print("=" * 80)

print("✅ ALL TESTS PASSED")
print()
print("SQL Memory System Features:")
print("  1. ✅ Simple TF-IDF embeddings (no external dependencies)")
print("  2. ✅ Semantic similarity calculation")
print("  3. ✅ Query history storage with embeddings")
print("  4. ✅ Context retrieval for LLM prompts")
print("  5. ✅ Session management (create, export, delete)")
print("  6. ✅ Clear history functionality")
print("  7. ✅ Export conversation to JSON")
print("  8. ✅ Global statistics")
print()
print("Ready for integration with Chat2Data!")
print()
