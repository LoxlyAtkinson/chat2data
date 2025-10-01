# Chat2Data - Complete Architecture Document

## Overview
A comprehensive data analysis platform that allows users to interact with their data files using natural language, powered by LLMs (local or cloud-based).

## Core Requirements

### 1. User Journey
1. **Registration/Login** → User creates account and logs in
2. **Folder Selection** → Browse and select folders containing data files
3. **File Discovery** → System automatically identifies data files (CSV, Excel, SQLite, etc.)
4. **Data Extraction** → Extract and analyze table content from each file
5. **Relationship Detection** → AI analyzes how data files link together
6. **Learning Mode** → User teaches the system about data relationships and business logic
7. **Chat Interface** → Ask questions in natural language, get accurate answers

### 2. Key Features

#### A. Authentication System
- User registration with email/password
- Secure login/logout
- Session management
- User-specific data storage
- Password hashing

#### B. File Management
- Folder browser interface (native file picker)
- Recursive folder scanning
- File type identification:
  - CSV files
  - Excel files (.xlsx, .xls)
  - SQLite databases (.db, .sqlite)
  - JSON files
  - Parquet files
  - SQL database files
- Multi-file selection
- File metadata extraction

#### C. Data Extraction & Analysis
- Automatic schema detection
- Table content extraction
- Data type inference
- Sample data preview
- Statistics generation (row counts, column types, null values)
- Data quality assessment

#### D. Relationship Detection
- Automatic foreign key detection
- Column name similarity analysis
- Value overlap detection
- Join path discovery
- Relationship confidence scoring
- Visual relationship diagram (ER diagram)

#### E. Learning Mode
- Interactive teaching interface
- Manual relationship definition
- Business terminology mapping
- Example query/answer pairs
- Domain knowledge input
- Validation and testing
- Knowledge persistence (saved to user profile)

#### F. Chat Interface
- Natural language input
- Model selection dropdown:
  - OpenAI models (GPT-4, GPT-3.5)
  - Anthropic models (Claude)
  - Local models (Ollama, LM Studio)
- Database type selection
- Query history
- Answer accuracy verification
- Follow-up questions
- Export results

#### G. UX/UI Features
- Responsive design
- Progress bars for long operations
- Loading spinners
- Status indicators
- Real-time feedback
- Error handling with clear messages
- Toast notifications
- Keyboard shortcuts

## Technical Architecture

### Technology Stack

#### Frontend
- **Streamlit** - Web framework
- **Plotly** - Visualizations
- **Streamlit-Extras** - Enhanced components

#### Backend
- **Python 3.13**
- **Pandas** - Data manipulation
- **SQLAlchemy** - Database ORM
- **Vanna.ai** - NL2SQL with RAG
- **ChromaDB** - Vector storage
- **NetworkX** - Relationship graphs

#### Data Processing
- **Pandas** - CSV, Excel, JSON
- **SQLite3** - SQLite files
- **PyArrow** - Parquet files
- **OpenPyXL** - Excel files

#### LLM Integration
- **OpenAI API** - GPT models
- **Anthropic API** - Claude models
- **Ollama** - Local models
- **LangChain** - LLM orchestration

#### Authentication
- **Streamlit-Authenticator** - User auth
- **BCrypt** - Password hashing
- **SQLite** - User database

### Data Flow

```
User Login → Folder Selection → File Discovery → Data Extraction
                                        ↓
                                 Relationship Detection
                                        ↓
                                   Learning Mode (Optional)
                                        ↓
                                 Knowledge Storage (ChromaDB)
                                        ↓
                                   Chat Interface
                                        ↓
                          Query → RAG Retrieval → LLM → SQL Generation
                                        ↓
                                  Query Execution → Results → User
```

### Database Schema

#### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);
```

#### Projects Table
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    name TEXT NOT NULL,
    folder_path TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### Files Table
```sql
CREATE TABLE files (
    id INTEGER PRIMARY KEY,
    project_id INTEGER,
    file_path TEXT NOT NULL,
    file_type TEXT NOT NULL,
    schema_info JSON,
    row_count INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);
```

#### Relationships Table
```sql
CREATE TABLE relationships (
    id INTEGER PRIMARY KEY,
    project_id INTEGER,
    source_file_id INTEGER,
    target_file_id INTEGER,
    source_column TEXT,
    target_column TEXT,
    relationship_type TEXT,
    confidence_score FLOAT,
    user_confirmed BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (project_id) REFERENCES projects(id),
    FOREIGN KEY (source_file_id) REFERENCES files(id),
    FOREIGN KEY (target_file_id) REFERENCES files(id)
);
```

#### Knowledge Table
```sql
CREATE TABLE knowledge (
    id INTEGER PRIMARY KEY,
    project_id INTEGER,
    knowledge_type TEXT, -- 'ddl', 'documentation', 'example'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);
```

## File Structure

```
Streamlit C2D Test/
├── app.py                      # Main application
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
├── ARCHITECTURE.md            # This file
├── .env.example               # Environment template
├── pages/
│   ├── 1_🔐_Login.py          # Login page
│   ├── 2_📁_Files.py          # File browser
│   ├── 3_🔗_Relationships.py  # Relationship viewer
│   ├── 4_🎓_Learning.py       # Learning mode
│   └── 5_💬_Chat.py           # Chat interface
├── src/
│   ├── auth/
│   │   ├── __init__.py
│   │   └── authenticator.py   # Authentication logic
│   ├── data/
│   │   ├── __init__.py
│   │   ├── file_scanner.py    # File discovery
│   │   ├── extractor.py       # Data extraction
│   │   └── analyzer.py        # Relationship detection
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── vanna_wrapper.py   # Vanna integration
│   │   ├── local_llm.py       # Local model support
│   │   └── query_engine.py    # Query processing
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── components.py      # Reusable UI components
│   │   └── themes.py          # Styling
│   └── utils/
│       ├── __init__.py
│       ├── database.py        # DB operations
│       └── config.py          # Configuration
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_file_scanner.py
│   ├── test_extractor.py
│   ├── test_analyzer.py
│   └── test_query_engine.py
├── data/
│   ├── users.db               # User database
│   └── chroma/                # Vector storage
└── logs/
    └── app.log
```

## Implementation Phases

### Phase 1: Foundation (Current)
- [x] Basic project structure
- [ ] User authentication
- [ ] Database setup
- [ ] Configuration management

### Phase 2: File Management
- [ ] Folder browser
- [ ] File type detection
- [ ] Data extraction
- [ ] Schema analysis

### Phase 3: Intelligence
- [ ] Relationship detection
- [ ] RAG integration
- [ ] Learning mode
- [ ] Knowledge persistence

### Phase 4: Chat Interface
- [ ] LLM integration
- [ ] Query processing
- [ ] Result visualization
- [ ] Answer verification

### Phase 5: Polish
- [ ] UX improvements
- [ ] Progress indicators
- [ ] Error handling
- [ ] Performance optimization
- [ ] Comprehensive testing

## Testing Strategy

### Manual Testing (User Simulation)
All testing must be performed as if a real user is sitting at the computer:

1. **Browser Testing**
   - Open Chrome
   - Navigate to localhost:8501
   - Click through every button
   - Fill every form
   - Verify visual feedback

2. **User Journey Testing**
   - Complete full registration flow
   - Browse and select folders
   - Verify file detection
   - Check relationship detection
   - Test learning mode
   - Ask questions in chat
   - Verify answers are correct

3. **Verification Protocol**
   - Never trust code assertions
   - Always verify with eyes (screenshots)
   - Compare LLM answers to manual SQL queries
   - Check for proper error messages
   - Verify progress indicators work

### Automated Testing
- Unit tests for all modules
- Integration tests for workflows
- Performance tests for large datasets
- Security tests for authentication

## Success Criteria

1. ✅ User can register and login
2. ✅ User can browse folders and select data files
3. ✅ System automatically identifies data files
4. ✅ System extracts and displays table schemas
5. ✅ System detects relationships between files
6. ✅ User can teach system in learning mode
7. ✅ User can ask questions and get accurate answers
8. ✅ Answers match manual SQL query results
9. ✅ UI is responsive with clear progress indicators
10. ✅ No user frustration or confusion

## Next Steps

1. Implement authentication system
2. Build file browser and scanner
3. Create data extraction engine
4. Implement relationship detection
5. Build learning mode interface
6. Integrate LLM chat
7. Add progress indicators
8. Comprehensive testing
9. User acceptance testing
10. Production deployment