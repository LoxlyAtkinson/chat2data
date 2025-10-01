"""
Create a comprehensive test database for Chat2Data
Multi-table e-commerce database with relationships
"""

import sqlite3
import random
from datetime import datetime, timedelta

def create_test_database(db_path='./data/test_ecommerce.db'):
    """Create a realistic e-commerce test database"""

    # Create connection
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    print(f"Creating test database at: {db_path}")

    # Drop existing tables if they exist
    cursor.execute("DROP TABLE IF EXISTS order_items")
    cursor.execute("DROP TABLE IF EXISTS orders")
    cursor.execute("DROP TABLE IF EXISTS products")
    cursor.execute("DROP TABLE IF EXISTS customers")
    cursor.execute("DROP TABLE IF EXISTS categories")

    # Create tables
    print("Creating tables...")

    # Categories table
    cursor.execute("""
    CREATE TABLE categories (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Products table
    cursor.execute("""
    CREATE TABLE products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        category_id INTEGER,
        price REAL NOT NULL,
        stock_quantity INTEGER DEFAULT 0,
        sku TEXT UNIQUE,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    """)

    # Customers table
    cursor.execute("""
    CREATE TABLE customers (
        id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT,
        address TEXT,
        city TEXT,
        state TEXT,
        zip_code TEXT,
        country TEXT DEFAULT 'USA',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        last_login TEXT
    )
    """)

    # Orders table
    cursor.execute("""
    CREATE TABLE orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        order_date TEXT NOT NULL,
        status TEXT CHECK(status IN ('pending', 'processing', 'shipped', 'delivered', 'cancelled')),
        total_amount REAL NOT NULL,
        shipping_address TEXT,
        tracking_number TEXT,
        notes TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """)

    # Order Items table (junction table)
    cursor.execute("""
    CREATE TABLE order_items (
        id INTEGER PRIMARY KEY,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL,
        subtotal REAL NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id),
        FOREIGN KEY (product_id) REFERENCES products(id)
    )
    """)

    print("Tables created successfully!")

    # Insert sample data
    print("Inserting sample data...")

    # Categories
    categories = [
        (1, 'Electronics', 'Electronic devices and accessories'),
        (2, 'Clothing', 'Apparel and fashion items'),
        (3, 'Home & Garden', 'Home decor and gardening supplies'),
        (4, 'Books', 'Books and educational materials'),
        (5, 'Sports', 'Sports equipment and fitness gear'),
        (6, 'Toys', 'Toys and games for all ages')
    ]
    cursor.executemany("""
        INSERT INTO categories (id, name, description)
        VALUES (?, ?, ?)
    """, categories)
    print(f"  > Inserted {len(categories)} categories")

    # Products
    products = [
        # Electronics
        (1, 'Wireless Bluetooth Headphones', 'High-quality noise-cancelling headphones', 1, 79.99, 45, 'ELEC-HEAD-001'),
        (2, 'Smartphone USB-C Cable 6ft', 'Durable fast-charging cable', 1, 12.99, 200, 'ELEC-CBL-001'),
        (3, '4K Webcam', 'Professional webcam for streaming', 1, 129.99, 30, 'ELEC-CAM-001'),
        (4, 'Wireless Mouse', 'Ergonomic wireless mouse', 1, 24.99, 75, 'ELEC-MOU-001'),
        (5, 'Mechanical Keyboard', 'RGB mechanical gaming keyboard', 1, 89.99, 40, 'ELEC-KEY-001'),

        # Clothing
        (6, 'Classic Cotton T-Shirt', 'Comfortable everyday t-shirt', 2, 19.99, 150, 'CLO-TSH-001'),
        (7, 'Denim Jeans', 'Classic fit denim jeans', 2, 49.99, 80, 'CLO-JEA-001'),
        (8, 'Running Shoes', 'Lightweight running shoes', 2, 79.99, 60, 'CLO-SHO-001'),
        (9, 'Winter Jacket', 'Warm winter jacket with hood', 2, 129.99, 35, 'CLO-JAC-001'),
        (10, 'Baseball Cap', 'Adjustable baseball cap', 2, 15.99, 100, 'CLO-CAP-001'),

        # Home & Garden
        (11, 'LED Desk Lamp', 'Adjustable LED desk lamp', 3, 34.99, 55, 'HOM-LAM-001'),
        (12, 'Plant Pot Set (3pc)', 'Ceramic plant pots', 3, 24.99, 70, 'HOM-POT-001'),
        (13, 'Coffee Maker', 'Programmable coffee maker', 3, 59.99, 40, 'HOM-COF-001'),
        (14, 'Throw Pillow', 'Decorative throw pillow', 3, 16.99, 120, 'HOM-PIL-001'),

        # Books
        (15, 'Python Programming Guide', 'Comprehensive Python book', 4, 39.99, 90, 'BOO-PYT-001'),
        (16, 'Mystery Novel', 'Bestselling mystery thriller', 4, 14.99, 110, 'BOO-NOV-001'),
        (17, 'Cookbook: Healthy Meals', 'Healthy recipe cookbook', 4, 24.99, 65, 'BOO-COO-001'),

        # Sports
        (18, 'Yoga Mat', 'Non-slip yoga mat', 5, 29.99, 85, 'SPO-YOG-001'),
        (19, 'Resistance Bands Set', '5-piece resistance band set', 5, 19.99, 95, 'SPO-RES-001'),
        (20, 'Water Bottle 32oz', 'Insulated water bottle', 5, 22.99, 130, 'SPO-WAT-001'),

        # Toys
        (21, 'LEGO Building Set', '500-piece building set', 6, 49.99, 50, 'TOY-LEG-001'),
        (22, 'Board Game', 'Family board game', 6, 29.99, 70, 'TOY-BRD-001'),
        (23, 'Puzzle 1000pc', '1000-piece jigsaw puzzle', 6, 17.99, 80, 'TOY-PUZ-001')
    ]
    cursor.executemany("""
        INSERT INTO products (id, name, description, category_id, price, stock_quantity, sku)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, products)
    print(f"  > Inserted {len(products)} products")

    # Customers
    first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'James', 'Emma', 'Robert', 'Olivia',
                   'William', 'Sophia', 'Richard', 'Isabella', 'Thomas', 'Mia', 'Charles', 'Charlotte', 'Daniel', 'Amelia']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
                  'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin']
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'Austin']
    states = ['NY', 'CA', 'IL', 'TX', 'AZ', 'PA', 'TX', 'CA', 'TX', 'TX']

    customers_data = []
    for i in range(1, 51):  # 50 customers
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first.lower()}.{last.lower()}{i}@email.com"
        phone = f"({random.randint(200, 999)}) {random.randint(200, 999)}-{random.randint(1000, 9999)}"
        city_idx = random.randint(0, len(cities)-1)
        created = (datetime.now() - timedelta(days=random.randint(30, 730))).strftime('%Y-%m-%d %H:%M:%S')
        last_login = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d %H:%M:%S')

        customers_data.append((
            i, first, last, email, phone,
            f"{random.randint(100, 9999)} Main St",
            cities[city_idx], states[city_idx], f"{random.randint(10000, 99999)}",
            'USA', created, last_login
        ))

    cursor.executemany("""
        INSERT INTO customers (id, first_name, last_name, email, phone, address, city, state, zip_code, country, created_at, last_login)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, customers_data)
    print(f"  > Inserted {len(customers_data)} customers")

    # Orders
    statuses = ['pending', 'processing', 'shipped', 'delivered', 'delivered', 'delivered', 'delivered']  # More delivered
    orders_data = []
    order_items_data = []
    order_id = 1
    order_item_id = 1

    for customer_id in range(1, 51):  # Each customer has 1-5 orders
        num_orders = random.randint(1, 5)
        for _ in range(num_orders):
            order_date = (datetime.now() - timedelta(days=random.randint(1, 180))).strftime('%Y-%m-%d %H:%M:%S')
            status = random.choice(statuses)

            # Generate order items
            num_items = random.randint(1, 5)
            order_total = 0
            order_products = random.sample(products, num_items)

            for product in order_products:
                product_id = product[0]
                unit_price = product[4]
                quantity = random.randint(1, 3)
                subtotal = unit_price * quantity
                order_total += subtotal

                order_items_data.append((
                    order_item_id, order_id, product_id, quantity, unit_price, subtotal
                ))
                order_item_id += 1

            tracking = f"TRK{random.randint(100000, 999999)}" if status in ['shipped', 'delivered'] else None

            orders_data.append((
                order_id, customer_id, order_date, status, round(order_total, 2),
                f"{random.randint(100, 9999)} Shipping Ave", tracking, None
            ))
            order_id += 1

    cursor.executemany("""
        INSERT INTO orders (id, customer_id, order_date, status, total_amount, shipping_address, tracking_number, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, orders_data)
    print(f"  > Inserted {len(orders_data)} orders")

    cursor.executemany("""
        INSERT INTO order_items (id, order_id, product_id, quantity, unit_price, subtotal)
        VALUES (?, ?, ?, ?, ?, ?)
    """, order_items_data)
    print(f"  > Inserted {len(order_items_data)} order items")

    # Commit and close
    conn.commit()

    # Print summary
    print("\n" + "="*60)
    print("DATABASE CREATION COMPLETE!")
    print("="*60)
    print(f"Database location: {db_path}")
    print("\nTable Summary:")
    cursor.execute("SELECT COUNT(*) FROM categories")
    print(f"  - Categories: {cursor.fetchone()[0]}")
    cursor.execute("SELECT COUNT(*) FROM products")
    print(f"  - Products: {cursor.fetchone()[0]}")
    cursor.execute("SELECT COUNT(*) FROM customers")
    print(f"  - Customers: {cursor.fetchone()[0]}")
    cursor.execute("SELECT COUNT(*) FROM orders")
    print(f"  - Orders: {cursor.fetchone()[0]}")
    cursor.execute("SELECT COUNT(*) FROM order_items")
    print(f"  - Order Items: {cursor.fetchone()[0]}")

    print("\nSample queries to try:")
    print('  • "How many customers do we have?"')
    print('  • "Show me the top 10 products by price"')
    print('  • "What are the most recent orders?"')
    print('  • "Which products have low stock (under 50)?"')
    print('  • "Show me total sales by category"')
    print('  • "Who are the customers who ordered the most?"')
    print('  • "What is the average order value?"')
    print('  • "Show me all pending orders"')

    conn.close()
    print("\n✅ Test database ready to use!")
    return db_path


if __name__ == "__main__":
    import os

    # Create data directory if it doesn't exist
    os.makedirs('./data', exist_ok=True)

    # Create the database
    db_path = create_test_database()

    print(f"\nTo use this database:")
    print(f"1. Go to Settings page in Chat2Data")
    print(f"2. Select Database Type: SQLite")
    print(f"3. Enter Database Path: {db_path}")
    print(f"4. Click 'Connect to Database'")
    print(f"5. Go to Chat page and start asking questions!")
