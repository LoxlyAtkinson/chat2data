# 🎯 Test Database Guide - Chat2Data

## ✅ Test Database Created Successfully!

**Database Location:** `./data/test_ecommerce.db`

A comprehensive e-commerce database has been created with realistic sample data to fully test Chat2Data's capabilities.

---

## 📊 Database Contents

### Tables & Relationships:
```
categories (6 records)
    ↓
products (23 records) ──→ category_id
    ↓
order_items (465 records) ──→ product_id
    ↑
orders (156 records) ──→ customer_id
    ↑
customers (50 records)
```

### Table Details:

**1. categories**
- id (PRIMARY KEY)
- name
- description
- created_at

**2. products**
- id (PRIMARY KEY)
- name
- description
- category_id (FOREIGN KEY → categories)
- price
- stock_quantity
- sku (UNIQUE)
- created_at

**3. customers**
- id (PRIMARY KEY)
- first_name, last_name
- email (UNIQUE)
- phone, address, city, state, zip_code, country
- created_at, last_login

**4. orders**
- id (PRIMARY KEY)
- customer_id (FOREIGN KEY → customers)
- order_date
- status (pending/processing/shipped/delivered/cancelled)
- total_amount
- shipping_address
- tracking_number

**5. order_items** (Junction Table)
- id (PRIMARY KEY)
- order_id (FOREIGN KEY → orders)
- product_id (FOREIGN KEY → products)
- quantity
- unit_price
- subtotal

---

## 🚀 How to Connect & Test

### Step 1: Connect to Database

1. **Open Chat2Data:** http://localhost:8501
2. **Navigate to Settings** (⚙️ Settings in sidebar)
3. **Go to Database Tab**
4. **Configure:**
   ```
   Database Type: SQLite
   Database Path: ./data/test_ecommerce.db
   ```
5. **Click:** "🔌 Connect to Database"
6. **Click:** "🧪 Test Connection" to verify
7. **(Optional)** Check "Auto-train on database schema" and click "🎓 Train on Information Schema"

### Step 2: Go to Chat Page

1. **Click:** 💬 Chat in sidebar
2. **Verify:** System shows "Connected to SQLite" message
3. **Ready to test!**

---

## 🧪 Test Queries - From Simple to Complex

### Level 1: Basic Schema Exploration
```
"Show me all the tables in my database"
"What columns does the products table have?"
"Describe the customers table"
"How many tables are in the database?"
```

### Level 2: Simple Counts & Data Retrieval
```
"How many customers do we have?"
"How many products are there?"
"How many orders have been placed?"
"Show me the first 5 customers"
"Display all product categories"
```

### Level 3: Filtering & Sorting
```
"Show me the top 10 most expensive products"
"Which products have low stock (under 50 units)?"
"Show me all products in the Electronics category"
"List customers from California"
"Show me pending orders"
```

### Level 4: Aggregations
```
"What is the average order value?"
"What is the total revenue from all orders?"
"How many products are in each category?"
"What is the average product price by category?"
"Count orders by status"
```

### Level 5: Joins & Relationships
```
"Show me customer names with their total number of orders"
"Which customers have ordered the most?"
"What products have never been ordered?"
"Show me the best-selling products"
"List customers and their most recent order"
```

### Level 6: Complex Analytics
```
"Show me total sales by category"
"What is the revenue for each product?"
"Who are the top 5 customers by spending?"
"Show me monthly order trends"
"Which products are most frequently ordered together?"
"Calculate the average order value per customer"
```

### Level 7: Advanced Queries
```
"Show me customers who have spent more than $500"
"Which products have a higher than average price in their category?"
"List orders with more than 3 items"
"Show customers who haven't ordered in the last 90 days"
"What percentage of orders have been delivered?"
```

---

## ✅ Expected Results Verification

### Test 1: Simple Count
**Query:** "How many customers do we have?"
**Expected SQL:** `SELECT COUNT(*) FROM customers`
**Expected Result:** 50

### Test 2: Top Products
**Query:** "Show me the top 5 most expensive products"
**Expected SQL:** `SELECT name, price FROM products ORDER BY price DESC LIMIT 5`
**Expected Result:** Should include "Winter Jacket" ($129.99), "Webcam" ($129.99), etc.

### Test 3: Join Query
**Query:** "Show me customers and their total orders"
**Expected SQL:** Similar to:
```sql
SELECT c.first_name, c.last_name, COUNT(o.id) as order_count
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
GROUP BY c.id
```
**Expected Result:** 50 customers with their order counts (1-5 orders each)

### Test 4: Aggregation
**Query:** "What is the average order value?"
**Expected SQL:** `SELECT AVG(total_amount) FROM orders`
**Expected Result:** Around $100-150 (varies due to random generation)

---

## 🎯 Testing Checklist

### Basic Functionality:
- [ ] Database connects successfully
- [ ] System recognizes all 5 tables
- [ ] Simple SELECT queries work
- [ ] COUNT queries work
- [ ] Filtering (WHERE) works
- [ ] Sorting (ORDER BY) works
- [ ] Limiting (LIMIT) works

### Intermediate Functionality:
- [ ] JOIN queries work (customer + orders)
- [ ] GROUP BY aggregations work
- [ ] HAVING clauses work
- [ ] Multiple table joins work

### Advanced Functionality:
- [ ] Subqueries work
- [ ] Complex WHERE conditions work
- [ ] Date/time functions work
- [ ] String functions work
- [ ] Mathematical calculations work

### UI/UX Verification:
- [ ] Results display in Data tab
- [ ] SQL shows in SQL tab
- [ ] Explanation shows in Insight tab
- [ ] Can download results as CSV
- [ ] Can copy SQL to clipboard
- [ ] Progress indicator shows during processing
- [ ] Errors display helpfully

### Answer Accuracy:
- [ ] Manual SQL verification matches AI results
- [ ] Row counts are correct
- [ ] Calculations are accurate
- [ ] Joins return expected rows
- [ ] Aggregations compute correctly

---

## 🐛 Troubleshooting

### "Failed to connect"
- Verify path: `./data/test_ecommerce.db`
- Check file exists: `ls data/`
- Use absolute path if needed

### "Table not found"
- Database may not be initialized
- Recreate: `python create_test_database.py`

### "Column not found"
- Check table schema with: "Describe the [table_name] table"
- Case sensitivity might matter

### Results seem wrong
- Verify with manual query in SQL tab
- Check the generated SQL for logic errors
- Try rephrasing the question

---

## 📈 Performance Expectations

| Query Type | Expected Time |
|------------|---------------|
| Simple SELECT | < 1 second |
| COUNT/aggregation | < 1 second |
| Single JOIN | < 2 seconds |
| Multiple JOINs | < 3 seconds |
| Complex analytics | < 5 seconds |
| LLM SQL generation | 2-5 seconds |

---

## 🎓 Learning Mode Testing

After running queries in Chat, go to **Learning Mode** to:

1. **Schema Teaching Tab:**
   - Add business descriptions for tables
   - Document column meanings
   - Add business rules

2. **Query Feedback Tab:**
   - Rate the generated queries
   - Provide feedback on accuracy
   - Suggest improvements

3. **Business Rules Tab:**
   - Add synonyms (e.g., "client" = "customer")
   - Define business logic rules

---

## 📝 Sample Test Session

```
1. Connect to database ✓
2. Ask: "How many customers?" → Should return 50 ✓
3. Ask: "Show products" → Should list 23 products ✓
4. Ask: "Top 5 expensive products" → Should show sorted list ✓
5. Ask: "Total revenue" → Should sum all order amounts ✓
6. Ask: "Best customers" → Should show top spenders ✓
7. Download one result as CSV ✓
8. Copy SQL from one query ✓
9. Try a complex join query ✓
10. Verify result accuracy manually ✓
```

---

## 🎉 Success Criteria

**Chat2Data is working correctly if:**
- ✅ All basic queries generate valid SQL
- ✅ SQL executes without errors
- ✅ Results match expected outcomes
- ✅ Join queries work across tables
- ✅ Aggregations calculate correctly
- ✅ UI displays results properly
- ✅ Export/copy functions work
- ✅ Error messages are helpful

---

## 📊 Database Statistics

- **Total Records:** 700+ across all tables
- **Total Relationships:** 3 foreign keys
- **Data Types:** INTEGER, TEXT, REAL, DATETIME
- **Constraints:** PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK
- **Date Range:** Last 2 years of data
- **Realistic Data:** Names, addresses, emails, phone numbers

---

**Ready to test! Open http://localhost:8501 and start asking questions!** 🚀