
import sqlite3
import pandas as pd
import os
import argparse

def create_tables(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT UNIQUE,
            address TEXT,
            registration_date TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            stock INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            order_date TEXT,
            status TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reviews (
            review_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            product_id INTEGER,
            rating INTEGER,
            comment TEXT,
            review_date TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')

def add_indexes(cursor):
    cursor.execute('''CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders (customer_id)''')
    cursor.execute('''CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items (order_id)''')
    cursor.execute('''CREATE INDEX IF NOT EXISTS idx_order_items_product_id ON order_items (product_id)''')
    cursor.execute('''CREATE INDEX IF NOT EXISTS idx_reviews_customer_id ON reviews (customer_id)''')
    cursor.execute('''CREATE INDEX IF NOT EXISTS idx_reviews_product_id ON reviews (product_id)''')

def load_csv_to_db(db_path, csv_folder):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    create_tables(cursor)

    csv_files = {
        'customers': 'customers.csv',
        'products': 'products.csv',
        'orders': 'orders.csv',
        'order_items': 'order_items.csv',
        'reviews': 'reviews.csv',
    }

    for table_name, csv_file in csv_files.items():
        file_path = os.path.join(csv_folder, csv_file)
        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            df.to_sql(table_name, conn, if_exists='append', index=False)
            print(f"Loaded {len(df)} rows from {csv_file} into {table_name}")
        else:
            print(f"Warning: {csv_file} not found in {csv_folder}")

    add_indexes(cursor)
    conn.commit()
    conn.close()
    print(f"Data ingestion complete. Database created at {db_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest CSV data into a SQLite database.")
    parser.add_argument("--csv-folder", type=str, default="data", help="Folder containing CSV files.")
    parser.add_argument("--db", type=str, default="db/ecom.db", help="Path to the SQLite database file.")
    args = parser.parse_args()

    load_csv_to_db(args.db, args.csv_folder)


