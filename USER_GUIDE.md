# Chat2Data User Guide
### Step-by-Step Instructions for Using Your Natural Language Database Interface

---

## Table of Contents
1. [Getting Started](#getting-started)
2. [Step 1: Configure LLM Provider](#step-1-configure-llm-provider)
3. [Step 2: Connect to Database](#step-2-connect-to-database)
4. [Step 3: Ask Questions](#step-3-ask-questions)
5. [Troubleshooting](#troubleshooting)

---

## Getting Started

### Prerequisites
- Application running at: **http://localhost:8502**
- OpenAI or Anthropic API key
- Database file (you have: `./data/test_ecommerce.db`)

---

## Step 1: Configure LLM Provider

### Navigate to Settings
1. **Open your browser** → Go to `http://localhost:8502`
2. **Click** on the sidebar menu (left side)
3. **Click** "⚙️ Settings"

### Tab: 🤖 LLM Provider

#### Field 1: Select Provider
- **Location:** First dropdown at top
- **What to enter:** Select `OpenAI` (recommended) or `Ollama (Local)` (no API key needed)
- **Other options:** Anthropic, Ollama (Local)
- **Expected outcome:**
  - **OpenAI/Anthropic:** API Key field appears
  - **Ollama:** Ollama Server URL field appears (no API key required)

#### Field 2A: API Key (OpenAI/Anthropic only)
- **Location:** Text input labeled "OpenAI API Key" or "Anthropic API Key"
- **What to enter:** Your API key (starts with `sk-proj-...` for OpenAI)
  ```
  Example: sk-proj-1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnop
  ```
- **Security:** Field is masked (password type)
- **Expected outcome:** Key is stored but displayed as `sk-p...mnop`

#### Field 2B: Ollama Server URL (Ollama only)
- **Location:** Text input labeled "Ollama Server URL"
- **What to enter:** Leave default: `http://localhost:11434`
- **Prerequisites:** Ollama must be installed and running
  - Install from: https://ollama.ai
  - Start Ollama: Run `ollama serve` in terminal
  - Pull a model: `ollama pull llama2`
- **Expected outcome:** URL configured for local Ollama connection

#### Action 1: Test API Key
- **Location:** Button below API key field
- **Button text:** "🔑 Test API Key"
- **What to click:** Click the button
- **Expected outcome:**
  - ✅ Green success message: "API key is valid"
  - ❌ Red error message: "Invalid API key" (if key is wrong)

#### Field 3: Model Selection
- **Location:** Dropdown labeled "Model"
- **What to enter:**
  - **OpenAI:** Select `gpt-4` (recommended) or `gpt-3.5-turbo` (faster/cheaper)
  - **Anthropic:** Select `claude-3-sonnet` or `claude-3-opus`
  - **Ollama:** Select `llama2`, `llama3`, `mistral`, `codellama`, `phi`, or `gemma`
    - ⚠️ Model must be pulled first: `ollama pull llama2`
- **Expected outcome:** Model selected for SQL generation

#### Field 4: ChromaDB Storage Path
- **Location:** Text input labeled "ChromaDB Storage Path"
- **What to enter:** Leave default: `./data/chroma`
- **Expected outcome:** Vector database will store here

#### Action 2: Initialize Vanna
- **Location:** Large button at bottom of section
- **Button text:** "🚀 Initialize Vanna"
- **What to click:** Click the button (only enabled after API key is validated)
- **Expected outcome:**
  - ✅ Green success: "Vanna initialized with OpenAI (gpt-4)"
  - 🎈 Balloons animation appears
  - Status section shows "✅ Initialized"

#### Action 3: Save Settings
- **Location:** Button in "Save Configuration" section
- **Button text:** "💾 Save Settings"
- **What to click:** Click to save your configuration
- **Expected outcome:**
  - ✅ Green message: "Settings saved successfully!"
  - Settings persist across sessions
  - API key stored **encrypted** in database

---

## Step 1B: Configure Ollama (Local, No API Key Required)

### Alternative to OpenAI/Anthropic - Use Local Models

If you don't want to use cloud APIs or pay for API keys, you can use **Ollama** to run models locally on your computer.

### Prerequisites
1. **Install Ollama:** Download from https://ollama.ai
2. **Start Ollama:** Open terminal and run:
   ```bash
   ollama serve
   ```
3. **Pull a model:** Download a model (one-time):
   ```bash
   ollama pull llama2
   ```
   Other options: `llama3`, `mistral`, `codellama`, `phi`, `gemma`

### Configuration Steps

1. **Navigate to Settings** → **🤖 LLM Provider** tab
2. **Select Provider:** Choose `Ollama (Local)` from dropdown
3. **Ollama Server URL:** Leave default `http://localhost:11434`
   - ℹ️ Info message appears: "Ollama runs locally and doesn't require an API key"
4. **Select Model:** Choose a model you've pulled (e.g., `llama2`)
5. **ChromaDB Path:** Leave default `./data/chroma`
6. **Click "🚀 Initialize Vanna"** (enabled immediately - no API key test needed)
   - ✅ Success: "Vanna initialized with Ollama (Local) (llama2)"
   - 🎈 Balloons animation
7. **Click "💾 Save Settings"**

### Troubleshooting Ollama

**Problem: "Failed to initialize Vanna"**
- ❌ Check Ollama is running: `ollama serve` in terminal
- ❌ Check model is pulled: `ollama list` (should show your model)
- ❌ Check URL is correct: `http://localhost:11434`

**Problem: "Ollama support not installed"**
- Run: `pip install vanna[ollama]`

**Advantages of Ollama:**
- ✅ **Free** - No API costs
- ✅ **Private** - Data stays on your computer
- ✅ **Offline** - Works without internet (after initial model download)

**Disadvantages:**
- ❌ Slower than cloud APIs
- ❌ Requires local compute resources
- ❌ Model quality may be lower than GPT-4

---

## Step 2: Connect to Database

### Tab: 🗄️ Database

#### Field 1: Database Type
- **Location:** First dropdown in Database Connection section
- **What to enter:** Select `SQLite`
- **Expected outcome:** "Connection Parameters" section appears with "Database Path" field

#### Field 2: Database Path
- **Location:** Text input labeled "Database Path"
- **What to enter (for test database):**
  ```
  ./data/test_ecommerce.db
  ```
- **What to enter (absolute path):**
  ```
  C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\data\test_ecommerce.db
  ```
- **⚠️ IMPORTANT:** Must be a **file path**, not a folder path
- **Expected outcome:** Path is accepted

#### Action 1: Test Connection
- **Location:** Button labeled "🧪 Test Connection"
- **What to click:** Click the button
- **Expected outcome (success):**
  - ✅ Green message: "Connection successful"
  - 📊 Info box showing tables: "Tables: customers, orders, products, order_items (+0 more)"
  - 📊 Size info: "Size: 69 KB"
  - Status: "Database validated ✓"
- **Expected outcome (failure):**
  - ❌ Red error: "SQLite error: unable to open database file"
  - Check: Make sure path points to `.db` file, not folder

#### Action 2: Connect to Database
- **Location:** Button labeled "🔌 Connect to Database"
- **What to click:** Click the button (only enabled after successful test)
- **Expected outcome:**
  - ✅ Green message: "Connected! Found 4 tables"
  - Connection string appears at bottom
  - "Auto-train on database schema" checkbox appears

#### Action 3: Auto-train (Optional but Recommended)
- **Location:** Checkbox labeled "Auto-train on database schema"
- **What to do:**
  1. Check the checkbox
  2. Click "🎓 Train on Information Schema" button
- **Expected outcome:**
  - ✅ Green message: "Training completed!"
  - Vanna learns your database structure
  - Improves query accuracy

---

## Step 3: Ask Questions

### Navigate to Conversation
1. **Click** sidebar menu
2. **Click** "💬 Chat" or "💬 Conversation"

### Interface Overview
- **Top bar:** Shows "Connected to SQLite: [your database path]"
- **Chat area:** Conversation history
- **Input box:** Bottom of screen - "Continue the conversation..."

### Example Questions

#### Question 1: Show Tables
**What to type:**
```
Show me all the tables in my database
```

**Expected outcome:**
- 📊 SQL query displayed:
  ```sql
  SELECT name FROM sqlite_master WHERE type='table';
  ```
- 📋 Table with results showing: `customers`, `orders`, `products`, `order_items`
- ✅ Success message: "Query executed successfully. Returned 4 rows."

#### Question 2: Customer Count
**What to type:**
```
How many customers do we have?
```

**Expected outcome:**
- 📊 SQL query:
  ```sql
  SELECT COUNT(*) as customer_count FROM customers;
  ```
- 📋 Result showing count (e.g., "50 customers")

#### Question 3: Top Products
**What to type:**
```
Show me the top 5 best selling products by revenue
```

**Expected outcome:**
- 📊 Complex SQL with JOINs and GROUP BY
- 📋 Table showing product names and revenue
- 📈 Visualization (chart) may appear if enabled

#### Question 4: Customer Orders
**What to type:**
```
Which customer has placed the most orders?
```

**Expected outcome:**
- 📊 SQL with JOIN between customers and orders
- 📋 Result showing customer name and order count

### Understanding Results

Each response includes **three tabs**:

#### Tab 1: 💡 Insight
- **Natural Language Answer** - Human-readable response to your question
- **Examples:**
  - Question: "How many customers do I have?"
  - Answer: "You have 50 customers."

  - Question: "How many customers are active?"
  - Answer: "You have 35 active customers."

#### Tab 2: 📝 SQL
- **SQL Query** - The generated SQL code
- **Copy Button** - Click "📋 Copy SQL" to copy to clipboard
- **Example:**
  ```sql
  SELECT COUNT(*) FROM customers WHERE status = 'active';
  ```

#### Tab 3: 📊 Data
- **Data Table** - Full query results in table format
- **Download Button** - Click "📥 Download CSV" to export data
- **Row Count** - Shows "X rows × Y columns"
- Can sort, filter, and scroll through results

---

## Troubleshooting

### Problem: "Vanna not initialized"
**Solution:**
1. Go to Settings → LLM Provider tab
2. Enter API key
3. Click "Test API Key"
4. Click "Initialize Vanna"

### Problem: "Please initialize Vanna in the LLM Provider tab first"
**Solution:**
1. Settings tab shows "⚠️ Not initialized"
2. Follow Step 1 completely

### Problem: "SQLite error: unable to open database file"
**Solution:**
1. Check Database Path field
2. ❌ Wrong: `C:\...\data\` (folder)
3. ✅ Correct: `C:\...\data\test_ecommerce.db` (file)
4. Use relative path: `./data/test_ecommerce.db`

### Problem: "Database not validated"
**Solution:**
1. Click "🧪 Test Connection" first
2. Wait for ✅ success message
3. Then "🔌 Connect to Database" button becomes enabled

### Problem: "'Chat2DataVanna' object has no attribute..."
**Solution:**
- This is fixed in latest version
- Restart Streamlit: Refresh browser page
- If persists, check server logs

### Problem: "Invalid API key"
**Solution:**
1. Verify your OpenAI API key at https://platform.openai.com/api-keys
2. Make sure key starts with `sk-proj-` or `sk-`
3. Check for extra spaces when copying
4. Generate new key if needed

### Problem: Query returns wrong results
**Solution:**
1. Go to Settings → Database tab
2. Enable "Auto-train on database schema"
3. Click "🎓 Train on Information Schema"
4. Try query again - accuracy should improve

### Problem: Slow responses
**Solution:**
1. Use `gpt-3.5-turbo` instead of `gpt-4` for faster responses
2. Settings → LLM Provider → Model dropdown
3. Trade-off: Faster but slightly less accurate

---

## Quick Start Checklist

- [ ] **Browser open:** http://localhost:8502
- [ ] **Settings → LLM Provider:**
  - [ ] Provider: OpenAI
  - [ ] API Key entered
  - [ ] API Key tested ✅
  - [ ] Model selected (gpt-4 or gpt-3.5-turbo)
  - [ ] Initialize Vanna clicked ✅
  - [ ] Settings saved
- [ ] **Settings → Database:**
  - [ ] Database Type: SQLite
  - [ ] Database Path: `./data/test_ecommerce.db`
  - [ ] Test Connection ✅
  - [ ] Connect to Database ✅
  - [ ] Auto-train (optional but recommended)
- [ ] **Conversation page:**
  - [ ] Ask your first question!

---

## Security Notes

### API Key Storage
- ✅ API keys are **encrypted** before storage
- ✅ Database stores encrypted blob, not plaintext
- ✅ UI displays masked version: `sk-p...mnop`
- ✅ Master encryption key stored in `.key` file (gitignored)

### Database Files
- `./data/config.db` - Your settings (encrypted API keys)
- `./data/test_ecommerce.db` - Sample database
- `./data/chroma/` - Vector embeddings for Vanna

---

## Tips for Better Results

1. **Be specific** - "Show customers from California" vs "Show customers"
2. **Use business terms** - Vanna learns your vocabulary
3. **Train on examples** - More training = better accuracy
4. **Review SQL** - Check generated queries before trusting results
5. **Start simple** - Test with basic queries first

---

## Next Steps

### Learning Mode (Tab: 🎓 Learning Mode)
- Train Vanna on example questions
- Add documentation about your database
- Improve query accuracy over time

### Data Sources (Tab: 📁 Data Sources)
- View connected databases
- Browse tables and schemas
- Add more data sources

### Advanced Settings (Tab: 📊 Advanced)
- Configure query options
- Set max results limit
- Enable/disable visualizations
- Adjust timeouts

---

## Testing Manual: Complete Workflow Verification

### Prerequisites for Testing
Before starting tests, ensure:
- [ ] Streamlit app is running at http://localhost:8502
- [ ] You have a valid OpenAI API key
- [ ] Test database exists at `./data/test_ecommerce.db`
- [ ] Browser is open (Chrome/Edge recommended)

---

### Test 1: LLM Provider Setup

**Objective:** Verify LLM provider can be configured and initialized

**Steps:**
1. Navigate to http://localhost:8502
2. Click sidebar → **⚙️ Settings**
3. Verify you're on **🤖 LLM Provider** tab
4. Select **OpenAI** from dropdown
5. Enter your OpenAI API key in the password field
6. Click **🔑 Test API Key**

**Expected Result:**
- ✅ Green success message: "API key is valid"
- Status indicator shows validated

**If Failed:**
- ❌ Check API key is correct (starts with `sk-proj-` or `sk-`)
- ❌ Check internet connection
- ❌ Verify OpenAI account has credits

7. Select model: **gpt-4** or **gpt-3.5-turbo**
8. Leave ChromaDB path as default: `./data/chroma`
9. Click **🚀 Initialize Vanna**

**Expected Result:**
- ✅ Success message: "Vanna initialized with OpenAI (gpt-4)"
- 🎈 Balloons animation appears
- **Current Status** section shows:
  - Badge: "✅ Initialized" (green)
  - Provider badge (blue)
  - Model badge (blue)

10. Click **💾 Save Settings**

**Expected Result:**
- ✅ "Settings saved successfully!"

**✅ Test 1 PASS Criteria:** LLM initialized and saved successfully

---

### Test 2: Database Connection

**Objective:** Verify database connection works

**Steps:**
1. Still in Settings page
2. Click **🗄️ Database** tab
3. Select **SQLite** from Database Type dropdown
4. Enter in Database Path field:
   ```
   ./data/test_ecommerce.db
   ```
5. Click **🧪 Test Connection**

**Expected Result:**
- ✅ Green message: "Connection successful"
- ℹ️ Info box shows: "Tables: customers, orders, products, order_items"
- ℹ️ Info box shows: "Size: [X] KB"
- Status shows: "Database validated ✓"

**If Failed:**
- ❌ Check database file exists at path
- ❌ Try absolute path: `C:\Users\...\data\test_ecommerce.db`
- ❌ Verify file is `.db` file, not folder

6. Click **🔌 Connect to Database**

**Expected Result:**
- ✅ Success: "Connected! Found 4 tables"
- **Current Connection** section appears below

7. Check **Auto-train on database schema** checkbox
8. Click **🎓 Train on Information Schema**

**Expected Result:**
- ✅ Success: "Training completed!"

**✅ Test 2 PASS Criteria:** Database connected and schema trained

---

### Test 3: Natural Language Queries - Count Queries

**Objective:** Verify natural language answers work correctly for count queries

**Steps:**
1. Click sidebar → **💬 Chat** (or **💬 Conversation**)
2. Verify top shows: "Connected to SQLite: [path]"
3. Type in input box at bottom:
   ```
   How many customers do I have?
   ```
4. Press Enter or click **Send**

**Expected Result - Processing:**
- ⏳ Processing indicator appears with pulsing animation
- Shows elapsed time: "Processing your question... 3s"

**Expected Result - Response:**
Bot message appears with three tabs:

**💡 Insight Tab (click first):**
- Natural language answer displays
- **Should say:** "You have [X] customers." (exact count from database)
- **Should NOT say:** "Query executed successfully. Returned 1 rows."

**📝 SQL Tab (click second):**
- Shows generated SQL:
  ```sql
  SELECT COUNT(*) FROM customers;
  ```
- **📋 Copy SQL** button is present

**📊 Data Tab (click third):**
- Shows table with count result
- **📥 Download CSV** button present
- Shows "1 rows × 1 columns"

**✅ Test 3 PASS Criteria:**
- Insight tab shows natural language: "You have [X] customers."
- SQL is correct
- Data matches the count

---

### Test 4: Natural Language Queries - List Queries

**Objective:** Verify list/show queries return natural language responses

**Steps:**
1. Still on Chat page
2. Type new question:
   ```
   Show me all the tables in my database
   ```
3. Press Enter

**Expected Result - 💡 Insight Tab:**
- Should say: "I found 4 results for your question. You can view them in the Data tab."
- **Should NOT say:** "Query executed successfully."

**Expected Result - 📝 SQL Tab:**
```sql
SELECT name FROM sqlite_master WHERE type='table';
```

**Expected Result - 📊 Data Tab:**
- Table showing: customers, orders, products, order_items
- Shows "4 rows × 1 columns"

**✅ Test 4 PASS Criteria:** Natural language response references viewing data in Data tab

---

### Test 5: Natural Language Queries - Multiple Conditions

**Objective:** Test complex query with natural language response

**Steps:**
1. Type:
   ```
   How many orders are pending?
   ```
2. Press Enter

**Expected Result - 💡 Insight Tab:**
- Should say: "You have [X] pending orders." or "You have [X] orders."
- Natural language with number formatted (e.g., "1,234" with comma)

**Expected Result - 📝 SQL Tab:**
- SQL includes WHERE clause for pending status
- Example:
  ```sql
  SELECT COUNT(*) FROM orders WHERE status = 'pending';
  ```

**✅ Test 5 PASS Criteria:** Natural language answer with proper subject extraction

---

### Test 6: Natural Language Queries - Aggregates

**Objective:** Test sum/average queries

**Steps:**
1. Type:
   ```
   What is the total revenue from all orders?
   ```
2. Press Enter

**Expected Result - 💡 Insight Tab:**
- Should say: "The total is [X,XXX]." (formatted number)
- **Should NOT say:** Generic "Query executed successfully"

**Alternative test:**
```
What is the average order value?
```

**Expected Result:**
- Should say: "The average is [X,XXX.XX]." (2 decimal places)

**✅ Test 6 PASS Criteria:** Aggregate results shown in natural language

---

### Test 7: Chat History and Message Display

**Objective:** Verify chat history displays correctly with glass cards

**Steps:**
1. Ask 3 different questions in sequence
2. Scroll up to view conversation history

**Expected Visual Checks:**
- ✅ User messages have **green-tinted glass card** background
- ✅ Bot messages have **cyan-tinted glass card** background
- ✅ Messages have **slide-in animation** on appear
- ✅ Each message shows icon: 👤 You or 🤖 Assistant
- ✅ Three tabs clearly visible for each bot response
- ✅ Messages are properly spaced with glass effect

**Expected Behavior:**
- Can click between tabs (Insight/SQL/Data) for each message
- SQL code is syntax highlighted
- Data tables are scrollable

**✅ Test 7 PASS Criteria:** Visual styling matches design, animations work

---

### Test 8: Empty State and Example Queries

**Objective:** Verify empty state shows correctly

**Steps:**
1. Click sidebar → **🎯 Quick Actions** → **🔄 Clear Chat**
2. Confirm chat is empty

**Expected Result:**
- Glass card with large 💬 icon (4rem size)
- Heading with gradient text: "Ready to explore your data?"
- Subtitle explaining functionality
- **✨ Example queries** section below
- 5 example query buttons visible

**Steps (continued):**
3. Click any example query button (e.g., "Show me all the tables in my database")

**Expected Result:**
- Query is automatically submitted
- Processing indicator appears
- Response returns with answer

**✅ Test 8 PASS Criteria:** Empty state displays properly, example queries work

---

### Test 9: Error Handling

**Objective:** Verify error messages display properly

**Steps:**
1. Type an intentionally vague/impossible query:
   ```
   Show me the xyzabc123 data
   ```
2. Press Enter

**Expected Result:**
- Bot message appears
- **🤖 Assistant ERROR** badge visible in red
- Error message displayed clearly
- No crash or blank screen

**✅ Test 9 PASS Criteria:** Errors handled gracefully with user feedback

---

### Test 10: Settings Page Visual Verification

**Objective:** Verify Settings page has glass card styling

**Steps:**
1. Navigate to **⚙️ Settings**
2. Check **🤖 LLM Provider** tab

**Expected Visual Checks:**
- ✅ Entire form wrapped in glass card with fade-in animation
- ✅ "Save Configuration" section in separate glass card
- ✅ "Current Status" section in glass card
- ✅ Status badges are colored (green for success, orange for warning)
- ✅ Provider and Model shown as blue info badges

3. Click **🗄️ Database** tab

**Expected Visual Checks:**
- ✅ "Database Connection" section in glass card
- ✅ "Current Connection" (if connected) in glass card

4. Click **📊 Advanced** tab

**Expected Visual Checks:**
- ✅ Settings sections in glass card
- ✅ **Danger Zone** has red border on glass card
- ✅ All sections have proper spacing

**✅ Test 10 PASS Criteria:** All tabs have consistent glass card styling

---

### Test 11: Data Sources Page Visual Verification

**Objective:** Verify Data Sources page styling

**Steps:**
1. Navigate to **📁 Data Sources**
2. Verify glass card styling on page load
3. If you have previous scans, check file cards have:
   - Glass effect background
   - Slide-in animations with stagger
   - Blue info badges for file types
   - Proper spacing

**✅ Test 11 PASS Criteria:** Consistent UI across all pages

---

### Test 12: Learning Mode Page Visual Verification

**Objective:** Verify Learning Mode page styling

**Steps:**
1. Navigate to **🎓 Learning Mode**
2. Check table cards for glass effect
3. Verify badges for column counts
4. Check relationship management tab

**✅ Test 12 PASS Criteria:** Glass cards and animations present

---

### Complete Test Results Summary

After completing all tests, verify:

| Test | Component | Status | Notes |
|------|-----------|--------|-------|
| 1 | LLM Setup | ⬜ | API key, initialization |
| 2 | Database Connection | ⬜ | SQLite connection, training |
| 3 | Count Queries | ⬜ | Natural language: "You have X customers" |
| 4 | List Queries | ⬜ | Natural language: "I found X results" |
| 5 | Conditional Queries | ⬜ | Subject extraction works |
| 6 | Aggregate Queries | ⬜ | "The total is..." format |
| 7 | Chat History | ⬜ | Glass cards, animations |
| 8 | Empty State | ⬜ | Example queries work |
| 9 | Error Handling | ⬜ | Graceful error display |
| 10 | Settings UI | ⬜ | Glass cards all tabs |
| 11 | Data Sources UI | ⬜ | Consistent styling |
| 12 | Learning Mode UI | ⬜ | Consistent styling |

**All Tests Pass:** ✅ Application ready for production use

**Any Test Fails:**
- Check browser console (F12) for errors
- Check Streamlit terminal for Python errors
- Review troubleshooting section below
- Verify all dependencies installed

---

## Support

### Logs
- Streamlit console shows detailed logs
- Check terminal where you ran `streamlit run app.py`

### Test Scripts
```bash
# Test encryption
python test_p04_encryption.py

# Test imports
python test_p04_imports.py

# Full verification
python final_p04_verification.py
```

### Documentation
- [P0-4_COMPLETION_REPORT.md](P0-4_COMPLETION_REPORT.md) - Security implementation details
- [.gitignore](.gitignore) - Protected files

---

**You're ready to go! Start asking questions about your data in natural language.** 🚀
