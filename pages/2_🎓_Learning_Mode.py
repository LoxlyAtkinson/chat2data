"""
Learning Mode Page - Teach the AI about your data
4-tab interface: Schema Teaching, Relationships, Query Feedback, Business Rules
Based on DatabaseChatApp.Web LearningModePage.tsx
"""

import streamlit as st
import sys
import pandas as pd
from pathlib import Path
from datetime import datetime

# Add src to path for UI components
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.ui.components import load_css, render_header

st.set_page_config(
    page_title="Learning Mode - Chat2Data",
    page_icon="🎓",
    layout="wide"
)

# Load custom CSS
load_css()

# Initialize session state
if 'knowledge_base' not in st.session_state:
    st.session_state.knowledge_base = {
        'schemas': {},
        'relationships': [],
        'query_feedback': [],
        'synonyms': [],
        'business_rules': []
    }
if 'selected_tables' not in st.session_state:
    st.session_state.selected_tables = set()

# Mock data for demonstration
MOCK_TABLES = [
    {
        'name': 'customers',
        'columns': [
            {'name': 'id', 'type': 'INTEGER', 'description': 'Unique customer identifier'},
            {'name': 'name', 'type': 'TEXT', 'description': 'Customer full name'},
            {'name': 'email', 'type': 'TEXT', 'description': 'Customer email address'},
            {'name': 'created_at', 'type': 'DATETIME', 'description': 'Account creation timestamp'}
        ],
        'business_description': 'Core customer information and contact details',
        'business_rules': ['Email must be unique', 'Name cannot be empty']
    },
    {
        'name': 'orders',
        'columns': [
            {'name': 'id', 'type': 'INTEGER', 'description': 'Unique order identifier'},
            {'name': 'customer_id', 'type': 'INTEGER', 'description': 'Reference to customer'},
            {'name': 'total_amount', 'type': 'DECIMAL', 'description': 'Order total in USD'},
            {'name': 'order_date', 'type': 'DATE', 'description': 'Date order was placed'}
        ],
        'business_description': 'Customer order transactions and history',
        'business_rules': ['Total amount must be positive', 'Customer must exist']
    },
    {
        'name': 'products',
        'columns': [
            {'name': 'id', 'type': 'INTEGER', 'description': 'Unique product identifier'},
            {'name': 'name', 'type': 'TEXT', 'description': 'Product name'},
            {'name': 'price', 'type': 'DECIMAL', 'description': 'Product price'},
            {'name': 'stock', 'type': 'INTEGER', 'description': 'Current stock level'}
        ],
        'business_description': 'Product catalog and inventory',
        'business_rules': ['Price must be positive', 'Stock cannot be negative']
    }
]

MOCK_QUERIES = [
    {
        'id': '1',
        'query': 'Show me all customers from last month',
        'sql': "SELECT * FROM customers WHERE created_at >= date('now', '-1 month')",
        'timestamp': '2024-01-15T10:30:00Z',
        'rating': 4,
        'feedback': 'Query works but could be more specific about columns'
    },
    {
        'id': '2',
        'query': 'What are the top selling products?',
        'sql': 'SELECT product_name, SUM(quantity) as total_sold FROM order_items GROUP BY product_name ORDER BY total_sold DESC LIMIT 10',
        'timestamp': '2024-01-14T15:45:00Z',
        'rating': 5,
        'feedback': 'Perfect query, exactly what I needed'
    }
]

# Header with new UI system
render_header(
    title="Learning Mode",
    subtitle="Teach the AI about your data relationships and business context",
    icon="🎓"
)

# Top controls
col1, col2 = st.columns([2, 1])
with col1:
    search_term = st.text_input(
        "🔍 Search",
        placeholder="Search tables, queries, rules...",
        label_visibility="collapsed"
    )
with col2:
    selected_database = st.selectbox(
        "Database",
        ["Main Database", "Analytics DB", "Staging DB"],
        label_visibility="collapsed"
    )

# Tab Navigation
tab1, tab2, tab3, tab4 = st.tabs([
    f"📚 Schema Teaching ({len(MOCK_TABLES)})",
    f"🔗 Relationships (0)",
    f"💬 Query Feedback ({len(MOCK_QUERIES)})",
    f"⚖️ Business Rules (0)"
])

# Tab 1: Schema Teaching
with tab1:
    st.markdown("### Teach the AI about your database schema")

    # Bulk selection bar
    if st.session_state.selected_tables:
        st.info(f"✓ {len(st.session_state.selected_tables)} table(s) selected")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🚀 Update Selected", type="primary"):
                st.success("Knowledge updated for selected tables!")
                st.session_state.selected_tables = set()
        with col2:
            if st.button("❌ Clear Selection"):
                st.session_state.selected_tables = set()
                st.rerun()

    st.markdown("---")

    # Display tables in grid
    cols = st.columns(2)

    for idx, table in enumerate(MOCK_TABLES):
        if search_term and search_term.lower() not in table['name'].lower():
            continue

        with cols[idx % 2]:
            st.markdown(f"""
            <div class='card-glass slide-in-up stagger-{idx % 3}' style='padding: 1.5rem; margin-bottom: 1.5rem;'>
                <h3 style='color: white; margin-bottom: 0.5rem;'>🗂️ {table['name']}</h3>
                <span class='badge badge-info'>
                    {len(table['columns'])} columns
                </span>
            </div>
            """, unsafe_allow_html=True)

            # Checkbox
            is_selected = table['name'] in st.session_state.selected_tables
            if st.checkbox(f"Select {table['name']}", value=is_selected, key=f"select_{table['name']}"):
                st.session_state.selected_tables.add(table['name'])
            elif is_selected:
                st.session_state.selected_tables.discard(table['name'])

            # Business Description
            st.text_area(
                "Business Description",
                value=table.get('business_description', ''),
                height=80,
                key=f"desc_{table['name']}",
                help="Describe what this table represents in business terms"
            )

            # Columns
            with st.expander(f"Columns ({len(table['columns'])})"):
                for col in table['columns']:
                    st.markdown(f"""
                    **`{col['name']}`** <span style='color: #94a3b8;'>{col['type']}</span>
                    {col['description']}
                    """, unsafe_allow_html=True)

            # Business Rules
            with st.expander("Business Rules"):
                for rule in table.get('business_rules', []):
                    st.markdown(f"• {rule}")

                st.text_input(
                    "Add new rule",
                    key=f"new_rule_{table['name']}",
                    placeholder="Enter a business rule..."
                )

            # Update button
            if st.button(f"💾 Update Knowledge for {table['name']}", key=f"update_{table['name']}"):
                st.success(f"✅ Knowledge updated for {table['name']}")

# Tab 2: Relationship Management
with tab2:
    st.markdown("### Visualize and manage data relationships")

    # Enhanced info box
    st.markdown('''
    <div class="card-glass fade-in" style="padding: 2rem; text-align: center; margin-bottom: 2rem;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">📊</div>
        <h3 style="color: white; margin-bottom: 0.5rem;">Graph Visualization Coming Soon</h3>
        <p style="color: #94a3b8;">
            Interactive graph showing tables as nodes and relationships as edges
        </p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown("#### Manual Relationship Creation")

    # Wrap form in glass card
    st.markdown('<div class="card-glass fade-in" style="padding: 2rem; margin-bottom: 2rem;">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        source_table = st.selectbox("Source Table", [t['name'] for t in MOCK_TABLES])
        source_column = st.selectbox("Source Column", ["id", "customer_id", "product_id"])
    with col2:
        target_table = st.selectbox("Target Table", [t['name'] for t in MOCK_TABLES])
        target_column = st.selectbox("Target Column", ["id", "customer_id", "product_id"])

    relationship_type = st.selectbox(
        "Relationship Type",
        ["One-to-Many", "Many-to-One", "One-to-One", "Many-to-Many"]
    )

    if st.button("➕ Create Relationship", type="primary"):
        st.success(f"✅ Created {relationship_type} relationship: {source_table}.{source_column} → {target_table}.{target_column}")

    st.markdown('</div>', unsafe_allow_html=True)  # Close glass card

    # Existing relationships
    st.markdown("---")
    st.markdown("#### Existing Relationships")

    if st.session_state.knowledge_base.get('relationships'):
        for rel in st.session_state.knowledge_base['relationships']:
            st.write(rel)
    else:
        st.info("No relationships defined yet")

# Tab 3: Query Feedback
with tab3:
    st.markdown("### Provide feedback on AI-generated queries")

    if search_term:
        filtered_queries = [q for q in MOCK_QUERIES if search_term.lower() in q['query'].lower() or search_term.lower() in q['sql'].lower()]
    else:
        filtered_queries = MOCK_QUERIES

    for query in filtered_queries:
        with st.expander(f"💬 {query['query']}", expanded=False):
            # SQL
            st.code(query['sql'], language='sql')

            # Metadata
            col1, col2 = st.columns(2)
            with col1:
                st.caption(f"📅 {datetime.fromisoformat(query['timestamp'].replace('Z', '+00:00')).strftime('%Y-%m-%d %H:%M')}")
            with col2:
                stars = "⭐" * query['rating'] + "☆" * (5 - query['rating'])
                st.caption(f"Rating: {stars}")

            # Feedback
            if query.get('feedback'):
                st.info(query['feedback'])

            # Actions
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("👍 Helpful", key=f"helpful_{query['id']}"):
                    st.success("Feedback recorded!")
            with col2:
                if st.button("👎 Incorrect", key=f"incorrect_{query['id']}"):
                    st.warning("Marked as incorrect")
            with col3:
                if st.button("✏️ Suggest Edit", key=f"edit_{query['id']}"):
                    st.info("Edit mode coming soon")

    if not filtered_queries:
        st.info("No queries found matching your search")

# Tab 4: Business Rules
with tab4:
    st.markdown("### Define synonyms and business logic rules")

    # Synonyms Section
    st.markdown("#### Synonyms & Aliases")
    st.caption("Teach the AI about different ways to refer to the same concepts")

    col1, col2 = st.columns(2)
    with col1:
        canonical_term = st.text_input("Canonical Term", placeholder="e.g., customer")
    with col2:
        synonyms = st.text_input("Synonyms (comma-separated)", placeholder="e.g., client, user, buyer")

    if st.button("💾 Teach Synonym", type="primary"):
        if canonical_term and synonyms:
            st.success(f"✅ Taught synonyms for '{canonical_term}'")
            st.session_state.knowledge_base['synonyms'].append({
                'canonical': canonical_term,
                'synonyms': [s.strip() for s in synonyms.split(',')]
            })
        else:
            st.error("Please fill in both fields")

    # Display existing synonyms
    if st.session_state.knowledge_base.get('synonyms'):
        st.markdown("**Existing Synonyms:**")
        for syn in st.session_state.knowledge_base['synonyms']:
            st.markdown(f"• **{syn['canonical']}**: {', '.join(syn['synonyms'])}")

    st.markdown("---")

    # Business Rules Section
    st.markdown("#### Business Logic Rules")
    st.caption("Define validation, calculation, and constraint rules")

    rule_name = st.text_input("Rule Name", placeholder="e.g., Order Validation")
    rule_type = st.selectbox("Rule Type", ["Validation", "Calculation", "Constraint"])
    rule_description = st.text_area(
        "Description",
        placeholder="Describe the business rule...",
        height=100
    )
    applies_to = st.text_input("Applies To", placeholder="e.g., orders table")

    if st.button("💾 Save Rule", type="primary"):
        if rule_name and rule_description:
            st.success(f"✅ Business rule '{rule_name}' saved")
            st.session_state.knowledge_base['business_rules'].append({
                'name': rule_name,
                'type': rule_type,
                'description': rule_description,
                'applies_to': applies_to
            })
        else:
            st.error("Please fill in rule name and description")

    # Display existing rules
    if st.session_state.knowledge_base.get('business_rules'):
        st.markdown("---")
        st.markdown("**Existing Rules:**")
        for rule in st.session_state.knowledge_base['business_rules']:
            with st.expander(f"⚖️ {rule['name']} ({rule['type']})"):
                st.write(rule['description'])
                st.caption(f"Applies to: {rule['applies_to']}")

# Footer - Export/Import
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
with col2:
    if st.button("📤 Export Knowledge"):
        st.info("Export functionality coming soon")
with col3:
    if st.button("📥 Import Knowledge"):
        st.info("Import functionality coming soon")
with col4:
    if st.button("💾 Save All Changes", type="primary"):
        st.success("All changes saved!")

# Sidebar
with st.sidebar:
    st.markdown("### 📊 Knowledge Base Stats")
    st.metric("Tables Documented", len([t for t in MOCK_TABLES if t.get('business_description')]))
    st.metric("Relationships", len(st.session_state.knowledge_base.get('relationships', [])))
    st.metric("Query Feedback", len(MOCK_QUERIES))
    st.metric("Synonyms", len(st.session_state.knowledge_base.get('synonyms', [])))
    st.metric("Business Rules", len(st.session_state.knowledge_base.get('business_rules', [])))