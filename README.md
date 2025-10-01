# Chat2Data - Natural Language to SQL Interface

A modern, AI-powered application that allows you to query SQL databases using natural language. Built with Streamlit and Vanna.ai, leveraging state-of-the-art RAG (Retrieval Augmented Generation) techniques.

## Features

### 🎯 Core Capabilities
- **Natural Language Queries**: Ask questions in plain English, get SQL results
- **Multi-Database Support**: PostgreSQL, MySQL, SQLite, Snowflake, BigQuery
- **RAG-Powered**: Uses vector search for context-aware query generation
- **Auto-Visualization**: Automatically generates charts from query results
- **Self-Correcting**: Multi-step validation ensures accurate SQL generation
- **Secure**: Your database contents never leave your infrastructure

### 🚀 Latest NL2SQL Techniques (2025)

This implementation incorporates cutting-edge methods:

1. **RAG Architecture**: Combines LLMs with vector storage (ChromaDB) for schema metadata retrieval
2. **Execution-Guided Generation**: Inspired by Arctic-ExCoT techniques
3. **Multi-Step Validation**: Query refinement and self-correction loops
4. **Context-Aware Schema Linking**: Better understanding of complex database schemas
5. **Follow-up Question Generation**: Intelligent suggestions for deeper analysis

## Installation

```bash
# Clone or download this repository
cd "Streamlit C2D Test"

# Install dependencies
pip install -r requirements.txt

# Optional: Install specific database drivers
pip install psycopg2-binary  # PostgreSQL
pip install PyMySQL  # MySQL
```

## Quick Start

1. **Run the application**:
```bash
streamlit run chat2data_app.py
```

2. **Configure in the sidebar**:
   - Add your OpenAI API key (or other LLM provider)
   - Select your database type
   - Enter connection details
   - Click "Connect to Database"

3. **Optional - Train the model** (recommended for better accuracy):
   - Add your database DDL (CREATE TABLE statements)
   - Add business terminology documentation
   - Add example question-SQL pairs

4. **Start querying**:
   - Type natural language questions
   - View generated SQL and results
   - Download results as CSV
   - Explore auto-generated visualizations

## Example Queries

```
"What are the top 10 customers by revenue?"
"Show me sales trends for the last 6 months"
"Which products have the lowest inventory?"
"What's the average order value by region?"
"Find customers who haven't made a purchase in 90 days"
```

## Architecture

### Technology Stack
- **Frontend**: Streamlit
- **NL2SQL Engine**: Vanna.ai
- **Vector Database**: ChromaDB
- **LLM**: OpenAI GPT-4 (or Claude, local models)
- **Visualization**: Plotly

### How It Works

1. **User Question** → Natural language input
2. **Schema Retrieval** → RAG fetches relevant table schemas and metadata
3. **SQL Generation** → LLM generates SQL query with context
4. **Execution** → Query runs against your database
5. **Visualization** → Results automatically visualized
6. **Follow-ups** → System suggests related questions

### RAG Training Pipeline

```python
# Train with DDL
vn.train(ddl="CREATE TABLE customers (id INT, name VARCHAR...)")

# Train with documentation
vn.train(documentation="Revenue means total_sales - total_costs")

# Train with examples
vn.train(
    question="Who are our top customers?",
    sql="SELECT name, SUM(sales) FROM customers GROUP BY name ORDER BY 2 DESC LIMIT 10"
)
```

## Configuration

### Supported Databases

| Database | Connection Type | Notes |
|----------|----------------|-------|
| PostgreSQL | Direct | Requires psycopg2-binary |
| MySQL | Direct | Requires PyMySQL |
| SQLite | Direct | Built-in support |
| Snowflake | Cloud | Requires snowflake-connector-python |
| BigQuery | Cloud | Requires google-cloud-bigquery |

### LLM Providers

- **OpenAI**: GPT-4, GPT-4-turbo, GPT-3.5-turbo
- **Anthropic**: Claude 3 Opus, Sonnet, Haiku
- **Local Models**: Configure custom endpoints

## Advanced Features

### Custom Training
Improve accuracy by training the model with:
- Database schema (DDL statements)
- Business terminology and definitions
- Example question-SQL pairs
- Query templates for common patterns

### Query Optimization
- Automatic query validation
- SQL syntax checking
- Performance hints
- Result caching

### Visualization Types
- Automatic chart detection
- Bar charts for categorical data
- Line charts for time series
- Scatter plots for correlations
- Custom Plotly visualizations

## Security Best Practices

1. **API Keys**: Never commit API keys to version control
2. **Database Credentials**: Use environment variables
3. **Data Privacy**: Your data never sent to LLM (only metadata)
4. **Access Control**: Implement database user permissions
5. **Query Limits**: Set row limits for large tables

## Troubleshooting

### Common Issues

**"Connection failed"**
- Check database credentials
- Verify network connectivity
- Ensure database driver is installed

**"Model not initialized"**
- Verify API key is correct
- Check API provider status
- Ensure sufficient API credits

**"No data to visualize"**
- Query may have returned empty results
- Try different chart types
- Check data types in result

## Performance Tips

1. **Train the model**: Add schema and examples for better accuracy
2. **Use specific questions**: More context leads to better SQL
3. **Cache results**: Enable caching for repeated queries
4. **Limit rows**: Add LIMIT clauses for large tables
5. **Index optimization**: Ensure proper database indexes

## Research Background

This implementation is based on the latest research in Text-to-SQL:

- **State-of-the-art benchmarks**: BIRD, Spider 2.0
- **Top models**: Arctic-ExCoT-70B, GPT-4, Claude 3.5
- **Key techniques**: RAG, Chain-of-Thought, execution-guided refinement
- **Accuracy**: Modern LLM approaches achieve 70-85% on complex benchmarks

## Resources

- [Vanna.ai Documentation](https://vanna.ai/docs/)
- [Vanna GitHub](https://github.com/vanna-ai/vanna)
- [Text2SQL Research Papers](https://arxiv.org/abs/2410.01066)
- [BIRD Benchmark](https://bird-bench.github.io/)

## Contributing

Suggestions and improvements welcome! Areas for enhancement:
- Additional database support
- More visualization types
- Query optimization strategies
- Enhanced training workflows

## License

This project is for educational and development purposes. Please ensure compliance with your LLM provider's terms of service.

---

**Built with modern RAG techniques for accurate, reliable natural language to SQL conversion.**