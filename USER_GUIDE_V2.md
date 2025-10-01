# Chat2Data User Guide v2.0
## Complete Step-by-Step Guide with Precise Instructions

**Last Updated:** 2025-10-01
**Application Version:** 2.0
**Difficulty Level:** Beginner-Friendly

---

## 📋 Table of Contents

### Quick Access
- [🚀 Quick Start Checklist](#-quick-start-checklist) - **Start Here!**
- [⚡ 5-Minute Setup](#-5-minute-setup) - Fastest path to working system

### Detailed Guides
1. [Prerequisites & System Check](#1-prerequisites--system-check)
2. [Step-by-Step Setup](#2-step-by-step-setup)
3. [Testing & Verification](#3-testing--verification)
4. [Using the System](#4-using-the-system)
5. [Troubleshooting](#5-troubleshooting)
6. [Advanced Features](#6-advanced-features)

### Reference
- [Screen Layout Guide](#screen-layout-guide)
- [Button & Icon Reference](#button--icon-reference)
- [Expected Outcomes Reference](#expected-outcomes-reference)
- [Error Messages Guide](#error-messages-guide)

---

## 🚀 Quick Start Checklist

**Print this and check off as you go:**

### Phase 1: Before You Start
- [ ] Application running at http://localhost:8502
- [ ] Browser open (Chrome, Edge, or Firefox)
- [ ] Have ONE of these ready:
  - [ ] OpenAI API key (starts with `sk-proj-` or `sk-`)
  - [ ] Anthropic API key (starts with `sk-ant-`)
  - [ ] Ollama installed and running (`ollama serve`)
- [ ] Test database location known (example: `./data/test_ecommerce.db`)

### Phase 2: Setup (10 minutes)
- [ ] ⚙️ Settings page opened
- [ ] LLM Provider configured and tested
- [ ] Vanna initialized (saw balloons 🎈)
- [ ] Settings saved (saw green checkmark ✅)
- [ ] Database connected (saw "Connected! Found X tables")
- [ ] Schema training completed (optional but recommended)

### Phase 3: First Query (2 minutes)
- [ ] 💬 Chat page opened
- [ ] Typed test question: "How many tables are in my database?"
- [ ] Clicked Send or pressed Enter
- [ ] Saw three tabs: 💡 Insight, 📝 SQL, 📊 Data
- [ ] 💡 Insight tab shows natural language answer
- [ ] 📝 SQL tab shows generated SQL query
- [ ] 📊 Data tab shows results table

### Phase 4: Verification
- [ ] Answer makes sense (e.g., "You have 4 tables")
- [ ] SQL looks correct (e.g., `SELECT name FROM sqlite_master...`)
- [ ] Data tab shows actual table names
- [ ] No error messages

**If all checked ✅ → System working perfectly!**
**If any unchecked ❌ → Go to [Troubleshooting](#5-troubleshooting)**

---

## ⚡ 5-Minute Setup

**Follow these exact steps for fastest setup:**

### Minute 1-2: LLM Configuration

1. **Open browser** → Type `http://localhost:8502` in address bar → Press Enter
2. **Look at LEFT side** of screen → See sidebar with "⚙️ Settings"
3. **Click "⚙️ Settings"** (LEFT sidebar, near bottom)
4. **You are now on Settings page** → See tabs at TOP: "🤖 LLM Provider", "🗄️ Database", "📊 Advanced"
5. **Confirm you're on "🤖 LLM Provider" tab** (first tab, should be highlighted)

**For OpenAI (Recommended):**
6. **Dropdown at top** → Select "OpenAI"
7. **Text field labeled "OpenAI API Key"** → Paste your API key
8. **Button labeled "🔑 Test API Key"** → Click it
9. **Wait 2-5 seconds** → Should see green message: "✅ API key is valid"
10. **Dropdown labeled "Model"** → Select "gpt-4" or "gpt-3.5-turbo"
11. **Button labeled "🚀 Initialize Vanna"** (large blue button) → Click it
12. **Wait 5-10 seconds** → Should see balloons 🎈 and "✅ Vanna initialized with OpenAI (gpt-4)"
13. **Button labeled "💾 Save Settings"** → Click it

**For Ollama (Free, Local):**
6. **First:** Open terminal → Type `ollama serve` → Press Enter → Leave running
7. **Dropdown at top** → Select "Ollama (Local)"
8. **Field labeled "Ollama Server URL"** → Should show `http://localhost:11434` (leave as is)
9. **Dropdown labeled "Model"** → Select "llama2" or "llama3"
10. **Button labeled "🚀 Initialize Vanna"** → Click it (enabled immediately)
11. **Wait 5-10 seconds** → Should see "✅ Vanna initialized with Ollama (Local) (llama2)"
12. **Button labeled "💾 Save Settings"** → Click it

### Minute 3-4: Database Connection

14. **Click "🗄️ Database" tab** (second tab at TOP of page)
15. **Dropdown labeled "Database Type"** → Select "SQLite"
16. **Field labeled "Database Path"** → Type one of these:
    - `./data/test_ecommerce.db` (relative path)
    - Full path: `C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\data\test_ecommerce.db`
17. **Button labeled "🧪 Test Connection"** → Click it
18. **Wait 2 seconds** → Should see:
    - ✅ "Connection successful"
    - ℹ️ "Tables: customers, orders, products, order_items"
    - ℹ️ "Size: 69 KB"
19. **Button labeled "🔌 Connect to Database"** (now enabled) → Click it
20. **Wait 2 seconds** → Should see "✅ Connected! Found 4 tables"

### Minute 5: First Test Query

21. **Look at LEFT sidebar** → Click "💬 Chat" or "💬 Conversation"
22. **You are now on Chat page** → See input box at BOTTOM of screen
23. **Input box** → Type: `How many tables are in my database?`
24. **Press Enter** or **Click "Send" button** (RIGHT of input box)
25. **Wait 5-15 seconds** → See processing indicator with timer
26. **Response appears** → Three tabs: 💡 Insight, 📝 SQL, 📊 Data
27. **Click "💡 Insight" tab** → Should see: "You have 4 tables." or similar
28. **Click "📝 SQL" tab** → Should see SQL query
29. **Click "📊 Data" tab** → Should see table with 4 rows

**✅ Done! System is working!**

---

## 1. Prerequisites & System Check

### 1.1 Required Before Starting

#### ✅ System Requirements
- **Operating System:** Windows 10/11, macOS, or Linux
- **Python:** 3.8 or higher (check: `python --version`)
- **Browser:** Chrome, Edge, Firefox (latest version)
- **Internet:** Required for OpenAI/Anthropic (not required for Ollama)
- **Disk Space:** 500 MB free (for Ollama models: 4+ GB)

#### ✅ Application Running
**Check if running:**
1. Open browser
2. Navigate to `http://localhost:8502`
3. Should see "Chat2Data" logo and interface

**If not running:**
```bash
# Open terminal in project folder
cd "C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test"

# Start application
streamlit run app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8502
Network URL: http://192.168.1.X:8502
```

#### ✅ LLM Provider Ready

**Option A: OpenAI (Easiest, Paid)**
- [ ] Have OpenAI account: https://platform.openai.com
- [ ] Have API key (get from: https://platform.openai.com/api-keys)
- [ ] Key format: `sk-proj-...` (51+ characters)
- [ ] Account has credits ($5+ recommended)

**Option B: Anthropic Claude (Alternative, Paid)**
- [ ] Have Anthropic account: https://console.anthropic.com
- [ ] Have API key
- [ ] Key format: `sk-ant-...`
- [ ] Account has credits

**Option C: Ollama (Free, Local)**
- [ ] Ollama installed: https://ollama.ai
- [ ] Ollama running: Terminal shows "Ollama is running"
- [ ] Model pulled: `ollama pull llama2` (one-time, ~4GB)
- [ ] Check models: `ollama list` shows at least one model

#### ✅ Test Database Available

**Default test database:**
- Location: `./data/test_ecommerce.db`
- Full path: `C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\data\test_ecommerce.db`
- Size: ~69 KB
- Tables: `customers`, `orders`, `products`, `order_items`

**Verify file exists:**
```bash
# Windows
dir "data\test_ecommerce.db"

# Mac/Linux
ls data/test_ecommerce.db
```

**Expected:** File listed with size ~70,656 bytes

---

### 1.2 Screen Layout Guide

**Understanding the Interface:**

```
┌─────────────────────────────────────────────────────────────┐
│  HEADER (Top of screen)                                     │
│  Chat2Data Logo | Current Page Title                        │
├──────────┬──────────────────────────────────────────────────┤
│          │                                                   │
│ SIDEBAR  │  MAIN CONTENT AREA                               │
│ (Left)   │  (Center - most of screen)                       │
│          │                                                   │
│ ⚙️       │  [Content depends on page you're on]            │
│ Settings │                                                   │
│          │                                                   │
│ 💬       │                                                   │
│ Chat     │                                                   │
│          │                                                   │
│ 🎓       │                                                   │
│ Learning │                                                   │
│          │                                                   │
│ 📁       │                                                   │
│ Data     │                                                   │
│          │                                                   │
└──────────┴──────────────────────────────────────────────────┘
│  STATUS BAR (Bottom)                                        │
│  Session info | Quick tips                                  │
└─────────────────────────────────────────────────────────────┘
```

**Key Locations:**
- **SIDEBAR (LEFT):** Navigation menu, always visible
- **MAIN AREA (CENTER):** Changes based on current page
- **TOP:** Page title and breadcrumbs
- **BOTTOM:** Input boxes (on Chat page), status messages

---

## 2. Step-by-Step Setup

### 2.1 Open Application

**Step 1:** Open Your Browser
- **Location:** Desktop or taskbar
- **Which browser:** Chrome, Edge, or Firefox
- **Action:** Double-click browser icon

**Step 2:** Navigate to Application
- **Location:** Address bar (top of browser)
- **Action:** Click in address bar
- **What to type:** `http://localhost:8502`
- **Action:** Press **Enter**

**Expected Outcome:**
- ✅ Page loads (2-5 seconds)
- ✅ See "Chat2Data" logo at top
- ✅ See sidebar on left with menu items
- ✅ See main content area with "💬 Chat2Data" heading
- ✅ See "Explore your databases using natural language" subtitle

**If page doesn't load:**
- ❌ Check application is running (see [1.1](#11-required-before-starting))
- ❌ Try `http://127.0.0.1:8502` instead
- ❌ Check terminal for error messages

---

### 2.2 Navigate to Settings

**Step 1:** Locate Sidebar
- **Location:** Left side of screen (vertical menu)
- **Appearance:** Dark background with icons and text
- **Should see:**
  - 💬 Chat (or Conversation)
  - 🎓 Learning Mode
  - 📁 Data Sources
  - ⚙️ Settings

**Step 2:** Click Settings
- **Location:** Sidebar, usually 4th item from top
- **Label:** "⚙️ Settings" (gear icon + text)
- **Action:** Click once

**Expected Outcome:**
- ✅ Page changes to Settings
- ✅ Header shows "⚙️ Settings"
- ✅ Subtitle: "Configure your LLM provider and database connections"
- ✅ See three tabs at top:
  - 🤖 LLM Provider (first tab, should be active/highlighted)
  - 🗄️ Database (second tab)
  - 📊 Advanced (third tab)

---

### 2.3 Configure LLM Provider (OpenAI)

**This section assumes you chose OpenAI. For Ollama, see [2.4](#24-configure-llm-provider-ollama)**

#### Step 1: Verify Correct Tab
- **Current tab:** Should be "🤖 LLM Provider" (highlighted)
- **Location:** Top of main content area
- **If not:** Click "🤖 LLM Provider" tab

#### Step 2: Select Provider
- **Field label:** "Select Provider"
- **Type:** Dropdown (shows arrow on right)
- **Location:** Top of form, inside glass card
- **Current value:** Might show "OpenAI", "Anthropic", or "Ollama (Local)"
- **Action:** Click dropdown
- **Options shown:**
  - OpenAI
  - Anthropic
  - Ollama (Local)
- **Choose:** Click "OpenAI"

**Expected Outcome:**
- ✅ Dropdown closes
- ✅ "OpenAI" now displayed in dropdown
- ✅ New fields appear below:
  - "OpenAI API Key" text input (password type)
  - "🔑 Test API Key" button
  - "Model" dropdown
  - "ChromaDB Storage Path" text input
  - "🚀 Initialize Vanna" button (may be disabled)

#### Step 3: Enter API Key
- **Field label:** "OpenAI API Key"
- **Type:** Text input (password-masked)
- **Location:** Below "Select Provider" dropdown
- **Appearance:** White/gray box, text is hidden (shows dots)
- **Action:** Click in the field
- **What to paste:** Your OpenAI API key
- **Format:** `sk-proj-XXXXXXXXXX...` (51+ characters)
- **Example:** `sk-proj-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz`

**HOW TO PASTE:**
1. Have API key copied to clipboard
2. Click inside the "OpenAI API Key" field
3. Press **Ctrl+V** (Windows) or **Cmd+V** (Mac)
4. Should see dots filling the field: `●●●●●●●●●●●●`

**Expected Outcome:**
- ✅ Field shows dots/asterisks (key is masked)
- ✅ Field has content (not empty)
- ✅ "🔑 Test API Key" button below is now clickable (not grayed out)

**Common Mistakes:**
- ❌ Pasted with extra spaces (trim them)
- ❌ Partial key copied (check length)
- ❌ Old/revoked key (generate new one)

#### Step 4: Test API Key
- **Button label:** "🔑 Test API Key"
- **Location:** Below API key field
- **Appearance:** Button with key icon
- **Action:** Click once

**Expected Outcome (Success):**
- ✅ Button shows loading state (2-5 seconds)
- ✅ Green success message appears: "✅ API key is valid"
- ✅ Message might also show model access info
- ✅ Status changes to "API key validated ✓"

**Expected Outcome (Failure):**
- ❌ Red error message: "❌ Invalid API key"
- **Reasons:**
  - Wrong API key
  - Expired/revoked key
  - No internet connection
  - OpenAI API is down
- **Action:** Check key and try again

**💡 TIP:** If test fails, go to https://platform.openai.com/api-keys and verify/regenerate your key

#### Step 5: Select Model
- **Field label:** "Model"
- **Type:** Dropdown
- **Location:** Below API key test section
- **Current value:** Might be blank or "gpt-4"
- **Action:** Click dropdown
- **Options:**
  - **gpt-4** (Recommended - most accurate)
  - **gpt-4-turbo** (Faster, still accurate)
  - **gpt-3.5-turbo** (Fastest, cheaper, less accurate)

**Which to choose:**
- **First time users:** Choose `gpt-4` (best results)
- **Cost-conscious:** Choose `gpt-3.5-turbo` (10x cheaper)
- **Speed needed:** Choose `gpt-4-turbo` (2x faster than gpt-4)

**Action:** Click your choice

**Expected Outcome:**
- ✅ Dropdown closes
- ✅ Selected model shows in dropdown
- ✅ "🚀 Initialize Vanna" button becomes enabled (if API key validated)

#### Step 6: ChromaDB Path (Optional)
- **Field label:** "ChromaDB Storage Path"
- **Type:** Text input
- **Location:** Below model dropdown
- **Default value:** `./data/chroma`
- **Action:** **Leave as default** (recommended)

**What this does:** Stores vector embeddings for Vanna's learning system

**Expected Outcome:**
- ✅ Field shows `./data/chroma`
- ✅ No action needed

#### Step 7: Initialize Vanna
- **Button label:** "🚀 Initialize Vanna"
- **Type:** Primary button (blue/highlighted)
- **Location:** Below ChromaDB path field
- **Appearance:** Large button, full width of section
- **State:** Should be enabled (blue) after API key validated

**Before clicking:**
- ⚠️ **Must have:** API key validated (green checkmark visible)
- ⚠️ **Must have:** Model selected
- **If button is grayed out:** Go back and test API key

**Action:** Click button once

**What happens:**
- ⏳ Button shows loading state
- ⏳ Text changes to "Initializing..."
- ⏳ Wait 5-15 seconds (may take longer first time)

**Expected Outcome (Success):**
- ✅ Green success message: "✅ Vanna initialized with OpenAI (gpt-4)"
- 🎈 **Balloons animation** appears across screen (celebration!)
- ✅ Page updates with success indicator
- ✅ Status section below shows:
  - Badge: "✅ Initialized" (green)
  - Provider: Badge with "OpenAI" (blue)
  - Model: Badge with "gpt-4" (blue)

**Expected Outcome (Failure):**
- ❌ Red error message: "❌ Failed to initialize Vanna"
- **Possible reasons:**
  - API key invalid (re-test)
  - No internet connection
  - OpenAI API issue
  - Rate limit exceeded
- **Action:** Check error message details and retry

#### Step 8: Save Settings
- **Section:** "💾 Save Configuration" (appears below initialization)
- **Button label:** "💾 Save Settings"
- **Location:** Left side of row
- **Action:** Click once

**Expected Outcome:**
- ✅ Green success message: "✅ Settings saved successfully!"
- ✅ Settings persist across sessions
- ✅ API key stored encrypted in database

**✅ LLM Provider configuration complete!**

---

### 2.4 Configure LLM Provider (Ollama)

**Choose this if you want FREE, LOCAL, OFFLINE AI**

#### Prerequisites Check
**BEFORE starting, verify Ollama is ready:**

1. **Terminal 1:** Keep this running
   ```bash
   ollama serve
   ```
   **Expected:** "Ollama is running on http://localhost:11434"

2. **Terminal 2:** Check models
   ```bash
   ollama list
   ```
   **Expected:** At least one model listed (e.g., llama2)

3. **If no models:** Pull one first
   ```bash
   ollama pull llama2
   ```
   **Wait:** 3-10 minutes (downloads ~4GB)

#### Configuration Steps

**Step 1-2:** Same as OpenAI (Navigate to Settings → LLM Provider tab)

**Step 3:** Select Provider
- **Dropdown:** "Select Provider"
- **Choose:** "Ollama (Local)"
- **Expected:** Different fields appear (no API key field)

**Step 4:** Verify Ollama Server URL
- **Field label:** "Ollama Server URL"
- **Default value:** `http://localhost:11434`
- **Action:** Leave as default (unless Ollama runs on different port)
- **Info message:** Blue box saying "💡 Ollama runs locally and doesn't require an API key..."

**Expected Outcome:**
- ✅ No API key field visible
- ✅ URL field shows localhost:11434
- ✅ Info message explains no API key needed

**Step 5:** Select Model
- **Field label:** "Model"
- **Dropdown options:**
  - **llama2** (Recommended for beginners)
  - llama3 (Newer, better quality)
  - mistral (Fast, good quality)
  - codellama (Best for SQL)
  - phi (Smaller, faster)
  - gemma (Google's model)

**⚠️ IMPORTANT:** Only models you've pulled will work!

**Check what you have:**
```bash
ollama list
```

**If model not in list:**
```bash
ollama pull llama2
```

**Action:** Select a model you've pulled

**Step 6:** Initialize Vanna
- **Button:** "🚀 Initialize Vanna"
- **Notice:** Button is **enabled immediately** (no API key test needed!)
- **Action:** Click button

**Expected Outcome:**
- ✅ Success: "✅ Vanna initialized with Ollama (Local) (llama2)"
- 🎈 Balloons animation
- ✅ Status shows initialized
- **Note:** May take 10-20 seconds (loading model into memory)

**Step 7:** Save Settings (same as OpenAI)

**✅ Ollama configuration complete!**

---

### 2.5 Connect to Database

**Now that LLM is configured, connect to a database**

#### Step 1: Switch to Database Tab
- **Location:** Top of Settings page
- **Current tab:** "🤖 LLM Provider" (you just configured this)
- **Action:** Click "🗄️ Database" tab (second tab)

**Expected Outcome:**
- ✅ Tab changes to "🗄️ Database"
- ✅ Tab is now highlighted
- ✅ Content shows "🗄️ Database Connection" section

#### Step 2: Check Prerequisites
**Before proceeding, verify:**
- ⚠️ Vanna must be initialized first!
- **If not initialized:** You'll see yellow warning box:
  - "⚠️ Please initialize Vanna in the LLM Provider tab first"
  - **Action:** Go back to LLM Provider tab and complete initialization

**If initialized:**
- ✅ Full database form visible
- ✅ No warning message

#### Step 3: Select Database Type
- **Field label:** "Database Type"
- **Type:** Dropdown
- **Location:** Top of "Connection Parameters" section
- **Options:**
  - **SQLite** (Choose this for testing)
  - PostgreSQL
  - MySQL
  - Snowflake
  - BigQuery

**For this guide:** Select **SQLite**

**Expected Outcome:**
- ✅ "Connection Parameters" section updates
- ✅ Shows single field: "Database Path"
- ✅ Help text: "Path to your SQLite database file"

#### Step 4: Enter Database Path

**CRITICAL:** Must be path to a **.db** file, NOT a folder!

**Option A: Relative Path (Recommended)**
- **Field label:** "Database Path"
- **What to type:** `./data/test_ecommerce.db`
- **Explanation:**
  - `./` = current folder
  - `data/` = subfolder
  - `test_ecommerce.db` = database file

**Option B: Absolute Path**
- **What to type:** `C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\data\test_ecommerce.db`
- **When to use:** If relative path doesn't work

**Option C: Your Own Database**
- **Requirements:**
  - Must be SQLite database
  - Must have `.db` or `.sqlite` extension
  - Must exist on disk
  - Must have read permissions
- **Example:** `C:\MyDatabases\sales.db`

**Action:** Type or paste the path

**Expected Outcome:**
- ✅ Path appears in field
- ✅ No validation errors yet (validation happens on test)

**Common Mistakes:**
- ❌ `./data/` (folder, not file) → Add filename!
- ❌ `./data/test_ecommerce` (no extension) → Add `.db`!
- ❌ `C:\Users\...` (backslashes only) → Use forward slashes: `/` or double backslashes: `\\`

#### Step 5: Test Connection

**Section:** "Test Connection"
- **Button label:** "🧪 Test Connection"
- **Location:** Below database path field
- **Action:** Click once

**What happens:**
- ⏳ Spinner appears: "Testing SQLite connection..."
- ⏳ Wait 2-5 seconds

**Expected Outcome (Success):**
- ✅ Green message: "✅ Connection successful"
- ℹ️ Info box 1: "**Tables:** customers, orders, products, order_items"
  - (Your database may show different table names)
- ℹ️ Info box 2: "**Size:** 69 KB"
  - (Your database may show different size)
- ✅ Status message: "Database validated ✓"

**What this tells you:**
- ✅ File exists
- ✅ File is readable
- ✅ File is valid SQLite database
- ✅ Contains X tables (tells you how many)
- ✅ Shows sample table names

**Expected Outcome (Failure):**
- ❌ Red error: "❌ SQLite error: unable to open database file"
- **Possible reasons:**
  1. **File doesn't exist** → Check path spelling
  2. **Path is to folder** → Must be file path (add .db filename)
  3. **Wrong extension** → Must be .db or .sqlite
  4. **Permission denied** → Check file permissions
  5. **File corrupted** → Try different database

**Troubleshooting Steps:**
1. **Verify file exists:**
   ```bash
   ls ./data/test_ecommerce.db
   ```
2. **Try absolute path** instead of relative
3. **Check file in File Explorer** (Windows) or Finder (Mac)
4. **Try example database:** Use `./data/test_ecommerce.db` exactly

#### Step 6: Connect to Database

**Section:** "Connect to Database"
- **Button label:** "🔌 Connect to Database"
- **Type:** Primary button (blue)
- **Location:** Below test connection section
- **State:** Only enabled AFTER successful test

**Before clicking:**
- ⚠️ Must have: "Database validated ✓" message visible
- **If button grayed out:** Test connection first

**Action:** Click button once

**What happens:**
- ⏳ Spinner: "Connecting to SQLite..."
- ⏳ Wait 2-5 seconds

**Expected Outcome (Success):**
- ✅ Green message: "✅ Connected! Found 4 tables"
  - (Number will match your database)
- ✅ New section appears below: "✅ Current Connection"
- ℹ️ Info box shows connection string:
  - Example: "SQLite: ./data/test_ecommerce.db"
- ✅ Checkbox appears: "Auto-train on database schema"

**Expected Outcome (Failure):**
- ❌ Red error: "❌ Connection failed"
- **Rare** (if test passed, connection should succeed)
- **Action:** Try disconnecting and reconnecting

#### Step 7: Auto-Train on Schema (Highly Recommended)

**Why do this:** Teaches Vanna about your database structure, improving SQL quality

**Section:** "Current Connection" (only visible after connecting)
- **Checkbox label:** "Auto-train on database schema"
- **Location:** Below connection string info
- **Action:** Click checkbox (check it)

**Expected Outcome:**
- ✅ Checkbox is checked
- ✅ Button appears: "🎓 Train on Information Schema"

**Action:** Click "🎓 Train on Information Schema" button

**What happens:**
- ⏳ Spinner: "Training on database schema..."
- ⏳ Wait 5-15 seconds (depends on database size)

**Expected Outcome (Success):**
- ✅ Green message: "✅ Training completed!"
- **What happened:** Vanna learned:
  - All table names
  - All column names
  - Data types
  - Relationships (if detectable)

**Benefits:**
- ✅ Better SQL generation
- ✅ Understands table/column names
- ✅ Fewer errors

**✅ Database connection complete!**

---

### 2.6 Verify Setup Complete

**Check the Status section to confirm everything is ready:**

**Location:** Bottom of "🤖 LLM Provider" tab

**Section:** "📊 Current Status"

**What to look for:**

**Column 1:**
- ✅ Green badge: "✅ Initialized"
- ℹ️ Provider badge: "OpenAI" or "Ollama (Local)" (blue)
- ℹ️ Model badge: "gpt-4" or "llama2" etc. (blue)

**Column 2:**
- ✅ Green badge: "✅ Database connected"

**If BOTH columns show green ✅:**
- 🎉 **Setup complete! Ready to use!**
- **Next:** Go to [3. Testing & Verification](#3-testing--verification)

**If any red ❌ or yellow ⚠️:**
- **Action:** Go back and complete that section
- **LLM not initialized:** Return to [2.3](#23-configure-llm-provider-openai) or [2.4](#24-configure-llm-provider-ollama)
- **Database not connected:** Return to [2.5](#25-connect-to-database)

---

## 3. Testing & Verification

**Now that setup is complete, let's verify everything works**

### 3.1 Navigate to Chat

**Step 1:** Find Chat Link
- **Location:** Left sidebar
- **Label:** "💬 Chat" or "💬 Conversation"
- **Position:** Usually first or second item in sidebar

**Action:** Click "💬 Chat"

**Expected Outcome:**
- ✅ Page changes to Chat
- ✅ Header shows "💬 Conversation"
- ✅ Subtitle: "Connected to SQLite: ./data/test_ecommerce.db"
  - (Shows your database path)
- ✅ Main area shows either:
  - **Empty state** (first time): Large 💬 icon, "Ready to explore your data?"
  - **Chat history** (returning): Previous messages visible

---

### 3.2 First Test Query: Count Tables

**This is the simplest test to verify system is working**

**Step 1:** Locate Input Box
- **Location:** Bottom of screen (main content area)
- **Label:** "Message" or "Ask a question..."
- **Appearance:** Text input box with "Continue the conversation..." placeholder
- **Position:** Left of "Send" button

**Step 2:** Type Question
- **Action:** Click in input box
- **What to type EXACTLY:**
  ```
  How many tables are in my database?
  ```
- **Why this question:** Simplest query, always works, easy to verify

**Step 3:** Send Question
- **Option A:** Press **Enter** key
- **Option B:** Click **"Send"** button (right of input box)

**What happens:**
- ✅ Message appears in chat (your question)
- ✅ Input box clears
- ⏳ Processing indicator appears:
  - Glass card with pulsing animation
  - Text: "Processing your question..."
  - Timer: "3s", "5s", "10s" etc.
- ⏳ **Wait:** 5-20 seconds (first query may be slower)

**Expected Outcome (Success):**
- ✅ Bot response appears (new message)
- ✅ Response has **three tabs:**

**💡 Insight Tab (First tab - should be auto-selected):**
- **Location:** Top of bot response
- **Should show natural language answer:**
  - ✅ "You have 4 tables."
  - ✅ "I found 4 tables in your database."
  - ✅ "There are 4 tables: customers, orders, products, order_items."

**VERIFICATION CHECKPOINT:**
- ✅ **Answer is in NATURAL LANGUAGE** (not "Query executed successfully")
- ✅ **Answer includes NUMBER** (e.g., "4")
- ✅ **Answer makes sense** (matches your database)

**📝 SQL Tab (Second tab):**
- **Action:** Click "📝 SQL" tab
- **Should show:**
  - ✅ SQL query in code block
  - ✅ Syntax highlighting
  - ✅ Button: "📋 Copy SQL"
- **Expected SQL:**
  ```sql
  SELECT name FROM sqlite_master WHERE type='table';
  ```
  or similar variant

**VERIFICATION CHECKPOINT:**
- ✅ **SQL is visible** and readable
- ✅ **SQL makes sense** (queries sqlite_master for tables)
- ✅ **No syntax errors** visible

**📊 Data Tab (Third tab):**
- **Action:** Click "📊 Data" tab
- **Should show:**
  - ✅ Table with results
  - ✅ Column header: "name" or "table_name"
  - ✅ Rows showing table names:
    - customers
    - orders
    - products
    - order_items
  - ✅ Caption: "4 rows × 1 columns"
  - ✅ Button: "📥 Download CSV"

**VERIFICATION CHECKPOINT:**
- ✅ **Data table displays**
- ✅ **Shows 4 rows** (or number matching your database)
- ✅ **Table names are correct**

**✅ If all checkpoints pass: System is working perfectly!**

---

### 3.3 Second Test Query: Count Records

**Test more complex query with calculations**

**What to type:**
```
How many customers do I have?
```

**Expected Outcome:**

**💡 Insight Tab:**
- ✅ "You have 50 customers."
- ✅ "There are 50 customers in the database."
- **CRITICAL:** Answer must be NATURAL LANGUAGE, not technical message

**📝 SQL Tab:**
- ✅ `SELECT COUNT(*) FROM customers;`
- ✅ or `SELECT COUNT(*) as count FROM customers;`

**📊 Data Tab:**
- ✅ Table showing: `count: 50` (or your actual count)
- ✅ Caption: "1 rows × 1 columns"

**VERIFICATION:**
- ✅ Number makes sense for your database
- ✅ SQL uses COUNT(*)
- ✅ Queries correct table (customers)

---

### 3.4 Third Test Query: List Data

**Test query that returns multiple rows**

**What to type:**
```
Show me all customer names
```

**Expected Outcome:**

**💡 Insight Tab:**
- ✅ "I found 50 results for your question. You can view them in the Data tab."
- **Note:** References Data tab for large results

**📝 SQL Tab:**
- ✅ `SELECT name FROM customers;`
- ✅ or `SELECT customer_name FROM customers;`
- **Variation:** Column name depends on your schema

**📊 Data Tab:**
- ✅ Table with customer names
- ✅ Shows multiple rows (50 in test database)
- ✅ Can scroll through results
- ✅ Download button available

---

### 3.5 Verification Checklist

**Print and check off each item:**

#### System Status
- [ ] No error messages visible
- [ ] No red ❌ indicators
- [ ] Status section shows all green ✅

#### Query Response Format
- [ ] Response has three tabs (💡 Insight, 📝 SQL, 📊 Data)
- [ ] Can click between tabs smoothly
- [ ] Each tab shows different content

#### Insight Tab (Natural Language)
- [ ] Shows NATURAL LANGUAGE answer
- [ ] NOT showing "Query executed successfully. Returned X rows"
- [ ] Answer includes actual data from query
- [ ] Answer makes sense for the question asked
- [ ] Example: "You have 50 customers" (not "Returned 1 row")

#### SQL Tab
- [ ] Shows SQL query in code block
- [ ] SQL has syntax highlighting
- [ ] SQL makes sense for the question
- [ ] Copy button present
- [ ] Can copy SQL successfully

#### Data Tab
- [ ] Shows results in table format
- [ ] Column headers visible
- [ ] Data is readable
- [ ] Row/column count shown
- [ ] Download button present
- [ ] Can download CSV

#### Performance
- [ ] Queries complete in 5-20 seconds
- [ ] No timeouts
- [ ] No freezing

**If ALL checked ✅:** System is fully functional!
**If ANY unchecked ❌:** See [Troubleshooting](#5-troubleshooting)

---

## 4. Using the System

### 4.1 Asking Effective Questions

**Good Questions Format:**

**Count Queries:**
```
✅ "How many customers do I have?"
✅ "Count the total orders"
✅ "How many products are in stock?"
```

**Expected Answer:**
- "You have 50 customers."
- "There are 150 total orders."
- "You have 200 products in stock."

**List Queries:**
```
✅ "Show me all customers"
✅ "List recent orders"
✅ "What are the product names?"
```

**Expected Answer:**
- "I found 50 results. You can view them in the Data tab."

**Aggregate Queries:**
```
✅ "What is the total revenue?"
✅ "What's the average order value?"
✅ "What's the most expensive product?"
```

**Expected Answer:**
- "The total is $125,000."
- "The average is $87.50."
- "The most expensive product is Laptop at $1,200."

**Filtered Queries:**
```
✅ "How many customers are from California?"
✅ "Show orders from last week"
✅ "List products under $50"
```

**Avoid:**
```
❌ "Give me data" (too vague)
❌ "Run SQL" (not natural language)
❌ "SELECT * FROM customers" (use natural language instead)
❌ "Show me everything" (too broad)
```

---

### 4.2 Understanding Responses

**Every response has THREE tabs - use all three:**

#### Tab 1: 💡 Insight (Primary)
**Purpose:** Natural language answer to your question
**When to use:** Always check this first
**What to expect:**
- Direct answer in plain English
- Includes numbers/results from query
- References Data tab for large results

**Examples:**
- ✅ "You have 50 customers."
- ✅ "The total revenue is $125,000."
- ✅ "I found 20 results. View them in the Data tab."
- ❌ ~~"Query executed successfully."~~ (If you see this, report bug)

**Red Flags:**
- ❌ Generic messages without data
- ❌ Technical SQL errors in natural language
- ❌ "No response" or empty

#### Tab 2: 📝 SQL (Technical)
**Purpose:** See the generated SQL query
**When to use:**
- Verify query is correct
- Learn SQL from examples
- Debug unexpected results
- Copy query for use elsewhere

**What to expect:**
- Formatted SQL code
- Syntax highlighting
- Copy button

**How to verify SQL is correct:**
1. Check table names match your schema
2. Check column names are spelled right
3. Check logic matches your question
4. Look for WHERE clauses if you filtered

**Example:**
```sql
SELECT COUNT(*) as count FROM customers WHERE state = 'CA';
```

**Verification:**
- ✅ Table: customers (correct)
- ✅ Column: state (exists)
- ✅ Filter: WHERE state = 'CA' (matches question)
- ✅ Function: COUNT(*) (for "how many")

#### Tab 3: 📊 Data (Results)
**Purpose:** See raw query results
**When to use:**
- Verify answer is accurate
- Explore full dataset
- Export results to CSV
- Check for data quality issues

**What to expect:**
- Table with columns and rows
- Row count at bottom
- Download CSV button
- Scrollable (if many rows)

**Features:**
- **Sorting:** Click column headers
- **Download:** Click "📥 Download CSV"
- **Pagination:** Scroll through results

---

### 4.3 Session Management

**Your conversation has MEMORY:**

#### Session Info
- **Location:** Bottom right of sidebar
- **Shows:** "Session: {id-here}..."
- **What it means:** Unique ID for this conversation

#### Session Stats
- **Location:** Sidebar, "📊 Session Stats" section
- **Shows:**
  - **Queries:** Total questions asked
  - **Success:** Queries that worked
  - **Messages:** Total messages (you + bot)
  - **Errors:** Failed queries

#### Memory Status
- **Location:** Sidebar, "🧠 Memory Status"
- **Shows:**
  - "📚 X queries stored"
  - "💡 Context retrieval active"
- **What it means:** System remembers past queries and uses them for better answers

#### Clear History
**When to use:**
- Start fresh conversation
- Remove test queries
- Before switching databases

**How to clear:**
1. **Sidebar:** "🎯 Quick Actions" section
2. **Button:** "🗑️ Clear History"
3. **Click once:** Warning appears: "⚠️ Click again to confirm"
4. **Click again:** History cleared

**What gets cleared:**
- ✅ Chat messages (screen cleared)
- ✅ Query history (memory cleared)
- ❌ Does NOT clear: Settings, database connection

#### Export Conversation
**When to use:**
- Save conversation for later
- Share with team
- Create documentation
- Backup important queries

**How to export:**
1. **Sidebar:** "🎯 Quick Actions"
2. **Button:** "📥 Export Conversation"
3. **Wait:** JSON generated
4. **Button appears:** "⬇️ Download JSON"
5. **Click:** Download starts
6. **File saved:** `conversation_{id}.json`

**JSON contains:**
- All questions asked
- All SQL queries generated
- All results (summarized)
- Timestamps
- Success/error status

---

### 4.4 Tips for Best Results

**Do's:**
✅ Use specific questions
✅ Name tables if ambiguous
✅ Start with simple queries
✅ Check all three tabs
✅ Verify SQL makes sense
✅ Train on schema first
✅ Use natural language
✅ Break complex queries into steps

**Don'ts:**
❌ Don't ask vague questions
❌ Don't expect it to guess table names
❌ Don't ask about non-existent tables
❌ Don't ignore the SQL tab
❌ Don't trust answers blindly
❌ Don't skip schema training
❌ Don't write SQL directly (use natural language)

**Common Patterns:**

**Pattern 1: Count Something**
- "How many {table}?"
- Expected: "You have X {table}."

**Pattern 2: Get Total**
- "What's the total {column}?"
- Expected: "The total is $X."

**Pattern 3: Find Maximum/Minimum**
- "What's the highest {column}?"
- Expected: "The highest is X."

**Pattern 4: List with Condition**
- "Show {table} where {condition}"
- Expected: "I found X results. View in Data tab."

**Pattern 5: Average/Mean**
- "What's the average {column}?"
- Expected: "The average is X."

---

## 5. Troubleshooting

### 5.1 Common Problems & Solutions

#### Problem: "Vanna not initialized"

**Symptoms:**
- Error message: "❌ Vanna not initialized"
- Chat page shows warning
- Cannot ask questions

**Location of Error:**
- Chat page, top area
- Red/orange warning box

**Diagnosis:**
1. **Go to:** Settings → LLM Provider tab
2. **Check:** "Current Status" section (bottom)
3. **Look for:** "⚠️ Not initialized" (orange badge)

**Solution:**
1. **Go to:** Settings → LLM Provider tab
2. **Verify:**
   - Provider selected (OpenAI/Ollama)
   - API key entered (if OpenAI)
   - API key tested (green checkmark)
3. **Click:** "🚀 Initialize Vanna"
4. **Wait:** For balloons 🎈
5. **Click:** "💾 Save Settings"
6. **Return to:** Chat page
7. **Verify:** Warning gone

**Still not working:**
- Check internet connection (if using OpenAI)
- Verify Ollama is running (if using Ollama)
- Check terminal for error messages
- Try reloading page (Ctrl+R / Cmd+R)

---

#### Problem: "Database not connected"

**Symptoms:**
- Error: "❌ No database connection"
- Chat page warning
- Told to go to Settings

**Location of Error:**
- Chat page, top area
- Warning before chat interface

**Diagnosis:**
1. **Go to:** Settings → Database tab
2. **Check:** "Current Status" section
3. **Look for:** "⚠️ No database connection"

**Solution:**
1. **Go to:** Settings → Database tab
2. **Verify:** Path entered in "Database Path" field
3. **Check:** Path is to FILE not folder
   - ✅ Correct: `./data/test_ecommerce.db`
   - ❌ Wrong: `./data/`
4. **Click:** "🧪 Test Connection"
5. **If fails:** Check file exists:
   ```bash
   ls ./data/test_ecommerce.db
   ```
6. **If test succeeds:** Click "🔌 Connect to Database"
7. **Wait:** For success message
8. **Return to:** Chat page

---

#### Problem: Query returns "Query executed successfully" instead of natural language

**Symptoms:**
- 💡 Insight tab shows: "Query executed successfully. Returned 1 rows."
- NOT showing: "You have X customers."
- Answer is technical, not natural

**This is a BUG** - Should not happen in v2.0

**Workaround:**
1. **Check:** 📊 Data tab for actual results
2. **Manually interpret:** Number shown
3. **Report bug:** Note the question that caused this

**Expected Behavior:**
- Count queries → "You have X {items}."
- List queries → "I found X results. View in Data tab."
- Aggregates → "The total is X."

---

#### Problem: Wrong SQL generated

**Symptoms:**
- SQL looks incorrect
- Query fails
- Results don't match question

**Diagnosis:**
1. **Click:** 📝 SQL tab
2. **Check SQL for:**
   - Table names spelled wrong
   - Column names don't exist
   - Wrong logic (e.g., SUM instead of COUNT)

**Solutions:**

**Issue: Wrong table name**
- **Cause:** Vanna doesn't know your schema
- **Fix:** Go to Settings → Database → Train on Information Schema

**Issue: Wrong column name**
- **Cause:** Column name ambiguous or misunderstood
- **Fix:** Rephrase question with exact column name
- Example:
  - ❌ "Show customer emails"
  - ✅ "Show the email_address column from customers"

**Issue: Wrong aggregate function**
- **Cause:** Question phrasing unclear
- **Fix:** Be more specific
- Example:
  - ❌ "What about revenue?"
  - ✅ "What is the TOTAL revenue?"

---

#### Problem: Slow responses (>30 seconds)

**Symptoms:**
- Timer shows 30s, 40s, 50s...
- Warning: "Complex query processing"
- Eventually returns result

**Diagnosis:**
- **Check:** Database size
  ```bash
  ls -lh ./data/test_ecommerce.db
  ```
- **Check:** Question complexity
- **Check:** Network latency (if using OpenAI)

**Solutions:**

**For OpenAI:**
- Switch to `gpt-3.5-turbo` (faster)
- Settings → LLM Provider → Model → gpt-3.5-turbo

**For Ollama:**
- Switch to smaller model (`phi` is fastest)
- Use more powerful computer
- Close other applications

**For all:**
- Simplify question
- Break into multiple simpler questions
- Add indexes to database (advanced)

---

#### Problem: "Failed to generate SQL"

**Symptoms:**
- Error in Insight tab
- Red error message
- No SQL shown

**Diagnosis:**
1. **Check:** Exact error message
2. **Common causes:**
   - API key issues (OpenAI)
   - Ollama not running
   - Database not connected
   - Question too complex

**Solutions:**

**Error: "API key invalid"**
1. **Go to:** Settings → LLM Provider
2. **Re-test:** API key
3. **If fails:** Regenerate key at https://platform.openai.com/api-keys

**Error: "Connection failed"**
- **For OpenAI:** Check internet
- **For Ollama:** Check `ollama serve` is running

**Error: "No table found"**
- **Cause:** Asking about non-existent table
- **Fix:** Check your database tables:
  - Ask: "Show me all tables"
  - Or Settings → Database → Check table list

---

#### Problem: Empty response / No answer

**Symptoms:**
- Bot message appears but empty
- No tabs visible
- No content shown

**This should not happen** - Report as bug

**Workaround:**
1. **Try different question**
2. **Clear history:** Sidebar → Clear History
3. **Reload page:** Ctrl+R / Cmd+R
4. **Check browser console:**
   - Press F12
   - Look for red errors
   - Take screenshot

---

### 5.2 Error Messages Reference

| Error Message | Location | Meaning | Solution |
|---------------|----------|---------|----------|
| "⚠️ Vanna not initialized" | Chat page | LLM not set up | Go to Settings → LLM Provider → Initialize |
| "❌ No database connection" | Chat page | Database not connected | Go to Settings → Database → Connect |
| "❌ Invalid API key" | Settings | Wrong/expired API key | Regenerate key, re-enter |
| "❌ Failed to initialize Vanna" | Settings | Initialization failed | Check API key, internet, retry |
| "❌ SQLite error: unable to open database file" | Settings | Database file not found | Check path, verify file exists |
| "❌ Connection failed" | Settings | Connection issue | Check path, permissions, retry |
| "⚠️ Please test your API key first" | Settings | Need to validate key | Click "🔑 Test API Key" |
| "⚠️ Please initialize Vanna in the LLM Provider tab first" | Settings | LLM setup incomplete | Complete LLM setup first |
| "⚠️ This is taking longer than usual" | Chat | Query slow (>30s) | Be patient or simplify question |
| "No results were found" | Chat | Query returned no rows | Check query logic, try different question |

---

### 5.3 Verification Steps by Symptom

#### "I can't connect to database"

**Step-by-step diagnosis:**

1. **Verify file exists:**
   ```bash
   ls -l ./data/test_ecommerce.db
   ```
   **Expected:** File listed with size ~70KB
   **If not found:** File doesn't exist at that path

2. **Try absolute path:**
   - Settings → Database → Database Path
   - Enter full path:
     ```
     C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\data\test_ecommerce.db
     ```

3. **Verify it's a file, not folder:**
   ```bash
   file ./data/test_ecommerce.db
   ```
   **Expected:** "SQLite 3.x database"
   **If "directory":** You specified folder, not file

4. **Check permissions:**
   - Right-click file → Properties → Unblock (if Windows)
   - `chmod 644 ./data/test_ecommerce.db` (if Mac/Linux)

5. **Try different database:**
   - Create new test database:
     ```python
     import sqlite3
     conn = sqlite3.connect('./test.db')
     conn.execute("CREATE TABLE test (id INTEGER)")
     conn.close()
     ```
   - Try connecting to `./test.db`

#### "I can't get natural language answers"

**Diagnosis path:**

1. **Ask test question:**
   ```
   How many tables are in my database?
   ```

2. **Check Insight tab response:**
   - ✅ Should say: "You have 4 tables" (or your number)
   - ❌ If says: "Query executed successfully" → Bug, see workaround above

3. **If still seeing technical responses:**
   - Check app version (should be 2.0+)
   - Check terminal for Python errors
   - Reload page (Ctrl+R)
   - Clear browser cache

4. **Verify natural language system:**
   - Open browser console (F12)
   - Look for errors mentioning `_generate_natural_language_response`
   - If found: Report bug with screenshot

#### "Queries fail or return wrong results"

**Diagnosis path:**

1. **Check SQL tab:**
   - Click 📝 SQL tab
   - Read the generated SQL
   - Check table names are correct
   - Check column names exist

2. **Test SQL manually:**
   ```bash
   sqlite3 ./data/test_ecommerce.db
   .tables
   .schema customers
   SELECT COUNT(*) FROM customers;
   .quit
   ```

3. **If SQL is wrong:**
   - **Problem:** Wrong table name
     - **Fix:** Train on schema (Settings → Database → Auto-train)
   - **Problem:** Wrong column name
     - **Fix:** Rephrase question with exact column name
   - **Problem:** Wrong logic
     - **Fix:** Be more specific in question

4. **If SQL is correct but fails:**
   - Check database integrity:
     ```bash
     sqlite3 ./data/test_ecommerce.db "PRAGMA integrity_check;"
     ```
   - Expected: "ok"
   - If not: Database corrupted, restore from backup

---

### 5.4 When to Ask for Help

**Ask for help if:**
- ❌ Followed all steps but still not working
- ❌ Error messages not in this guide
- ❌ System was working, then stopped
- ❌ Terminal shows Python errors
- ❌ Browser shows JavaScript errors (F12 console)

**Before asking for help, collect:**
1. **Screenshots of:**
   - Error message
   - Settings → LLM Provider status
   - Settings → Database status
   - Terminal output
2. **Information:**
   - Operating system (Windows/Mac/Linux)
   - Python version (`python --version`)
   - Provider used (OpenAI/Ollama)
   - Database path tried
   - Question that failed
3. **Steps you tried:**
   - List all troubleshooting steps
   - What worked / didn't work

---

## 6. Advanced Features

### 6.1 Learning Mode

**Purpose:** Train Vanna on your specific database

**When to use:**
- After connecting new database
- When queries aren't accurate
- To teach business logic
- To add documentation

**How to use:**
1. **Navigate:** Sidebar → 🎓 Learning Mode
2. **Tab:** "📚 Training Data"
3. **Add:**
   - DDL statements (CREATE TABLE)
   - Documentation (business rules)
   - Example queries (question + SQL)

**Benefits:**
- ✅ Better SQL generation
- ✅ Understands business terms
- ✅ Learns from examples

---

### 6.2 Data Sources

**Purpose:** Scan folders for databases

**When to use:**
- Finding databases on disk
- Discovering data files
- Managing multiple databases

**How to use:**
1. **Navigate:** Sidebar → 📁 Data Sources
2. **Enter:** Folder path to scan
3. **Select:** File types (CSV, Excel, SQLite)
4. **Click:** "🔍 Scan Now"
5. **Review:** Found files
6. **Select:** Files to work with

---

### 6.3 Session History

**Purpose:** Track all queries in conversation

**Features:**
- 📚 Stores all questions + SQL + results
- 🔍 Semantic search (finds similar past queries)
- 💡 Context retrieval (uses past queries for better answers)
- 📊 Statistics (success rate, query count)

**Using history:**
- **View stats:** Sidebar → Session Stats
- **Export:** Sidebar → 📥 Export Conversation
- **Clear:** Sidebar → 🗑️ Clear History (with confirmation)

**Memory System:**
- Automatically remembers past queries
- Uses embeddings for semantic similarity
- Retrieves relevant context for new questions
- Improves over time

---

### 6.4 DBISam Integration

**Purpose:** Work with legacy DBISam databases

**Features:**
- 🔍 Scan for DBISam files (.dat, .idx, .blb)
- 🔄 Convert DBISam → SQLite
- 🔌 Auto-detect ODBC driver
- 💬 Query with natural language

**Requirements:**
- DBISam ODBC driver (for conversion)
- pyodbc package
- DBISam database files

**How to use:**
1. **Navigate:** Data Sources → 🗄️ DBISam Databases tab
2. **Scan:** Enter folder path, click scan
3. **Check:** ODBC driver status
4. **Convert:** Click convert button on database
5. **Connect:** Use converted SQLite database

**See also:** `DBISAM_INTEGRATION_COMPLETE.md`

---

## Screen Layout Reference

### Main Pages

#### 💬 Chat / Conversation Page
```
┌────────────────────────────────────────────────┐
│ TOP: Connected to SQLite: ./data/...          │
├─────────────────┬──────────────────────────────┤
│                 │                              │
│ SIDEBAR         │ MAIN CHAT AREA               │
│ (Left)          │                              │
│                 │ [Chat messages appear here]  │
│ 🤖 LLM Status   │                              │
│ Provider: ...   │ User message                 │
│ Model: ...      │ ┌──────────────────────┐    │
│                 │ │ Question text        │    │
│ 🎯 Quick        │ └──────────────────────┘    │
│ Actions         │                              │
│                 │ Bot response                 │
│ 🗑️ Clear       │ ┌──────────────────────┐    │
│ History         │ │ 💡 📝 📊 [tabs]     │    │
│                 │ │ Answer content       │    │
│ 📥 Export       │ └──────────────────────┘    │
│ Conversation    │                              │
│                 │                              │
│ 📊 Session      │                              │
│ Stats           │                              │
│ Queries: X      │                              │
│ Success: Y      │                              │
│                 │                              │
│ 🧠 Memory       │                              │
│ X queries       │                              │
│ stored          │                              │
│                 │                              │
├─────────────────┴──────────────────────────────┤
│ BOTTOM: Input box                              │
│ [Message__________________________][Send]      │
└────────────────────────────────────────────────┘
```

#### ⚙️ Settings Page
```
┌────────────────────────────────────────────────┐
│ TOP: ⚙️ Settings                               │
│ Subtitle: Configure your LLM provider...      │
├────────────────────────────────────────────────┤
│ TABS: [🤖 LLM Provider] [🗄️ Database]        │
│       [📊 Advanced]                            │
├────────────────────────────────────────────────┤
│                                                │
│ [Tab content - changes based on tab]          │
│                                                │
│ Fields, buttons, status indicators here        │
│                                                │
└────────────────────────────────────────────────┘
```

---

## Button & Icon Reference

### Common Buttons

| Button | Label | Purpose | Location |
|--------|-------|---------|----------|
| 🚀 | Initialize Vanna | Start LLM | Settings → LLM Provider |
| 💾 | Save Settings | Store config | Settings (multiple tabs) |
| 🔑 | Test API Key | Validate key | Settings → LLM Provider |
| 🧪 | Test Connection | Validate DB | Settings → Database |
| 🔌 | Connect to Database | Connect DB | Settings → Database |
| 🎓 | Train on Schema | Teach Vanna | Settings → Database |
| Send | (button) | Submit question | Chat page bottom |
| 📋 | Copy SQL | Copy query | Chat → SQL tab |
| 📥 | Download CSV | Export data | Chat → Data tab |
| 🗑️ | Clear History | Erase chat | Sidebar |
| 📥 | Export Conversation | Save JSON | Sidebar |
| 🔍 | Scan Now | Find files | Data Sources |

### Status Indicators

| Icon | Meaning |
|------|---------|
| ✅ | Success / Complete |
| ❌ | Error / Failed |
| ⚠️ | Warning / Needs attention |
| ℹ️ | Information |
| 🟢 | Active / Connected |
| 🔴 | Inactive / Disconnected |
| ⏳ | Processing / Loading |

### Tab Icons

| Icon | Tab Name | Content |
|------|----------|---------|
| 💡 | Insight | Natural language answer |
| 📝 | SQL | Generated SQL query |
| 📊 | Data | Results table |

---

## Expected Outcomes Reference

### Setup Outcomes

| Action | Expected Success | Expected Failure |
|--------|------------------|------------------|
| Test API Key | ✅ "API key is valid" | ❌ "Invalid API key" |
| Initialize Vanna | 🎈 Balloons + "Vanna initialized" | ❌ "Failed to initialize" |
| Test Connection | ✅ "Connection successful" + table list | ❌ "Unable to open database file" |
| Connect Database | ✅ "Connected! Found X tables" | ❌ "Connection failed" |
| Train Schema | ✅ "Training completed!" | ❌ "Training failed" |

### Query Outcomes

| Question Type | Expected Insight Tab | Expected SQL | Expected Data |
|---------------|---------------------|--------------|---------------|
| Count | "You have X {items}." | `SELECT COUNT(*)` | 1 row, 1 column |
| List | "I found X results..." | `SELECT {columns}` | X rows, Y columns |
| Total | "The total is $X." | `SELECT SUM()` | 1 row, 1 column |
| Average | "The average is X." | `SELECT AVG()` | 1 row, 1 column |
| Maximum | "The highest is X." | `SELECT MAX()` | 1 row, 1-2 columns |

---

## Quick Reference Card

**Print this for quick access:**

### 🚀 Quick Start
1. Open: `http://localhost:8502`
2. Settings → LLM Provider → Configure
3. Settings → Database → Connect
4. Chat → Ask question

### 🔧 Common Tasks
- **Ask question:** Chat page → Type → Enter
- **View SQL:** Click 📝 SQL tab
- **Download results:** Click 📥 Download CSV
- **Clear chat:** Sidebar → 🗑️ Clear History
- **Export:** Sidebar → 📥 Export Conversation

### ⚡ Test Questions
```
How many tables are in my database?
How many customers do I have?
Show me all customer names
What is the total revenue?
```

### 🐛 Quick Fixes
- **Not initialized:** Settings → Initialize Vanna
- **No database:** Settings → Connect Database
- **Slow queries:** Switch to gpt-3.5-turbo or smaller Ollama model
- **Wrong SQL:** Train on schema

### 📞 Need Help?
- Check: Troubleshooting section
- Verify: All setup steps completed
- Collect: Screenshots + error messages

---

## Conclusion

**You should now be able to:**
✅ Configure LLM provider (OpenAI or Ollama)
✅ Connect to database
✅ Ask questions in natural language
✅ Understand responses (Insight, SQL, Data tabs)
✅ Verify answers are correct
✅ Export conversations
✅ Troubleshoot common problems

**Next Steps:**
- Try more complex questions
- Explore Learning Mode
- Train Vanna on your data
- Export useful queries

**Remember:**
- Always check all three tabs
- Verify SQL makes sense
- Train on schema for best results
- Use natural language (not SQL)

---

**Version:** 2.0
**Last Updated:** 2025-10-01
**Feedback:** Report issues with screenshots to help improve this guide
