
import pandas as pd
from faker import Faker
import random
import os
import argparse

def generate_customers(num_rows, fake):
    customers = []
    for i in range(num_rows):
        customers.append({
            'customer_id': i + 1,
            'name': fake.name(),
            'email': fake.unique.email(),
            'address': fake.address(),
            'registration_date': fake.date_between(start_date='-5y', end_date='today')
        })
    return pd.DataFrame(customers)

def generate_products(num_rows, fake):
    products = []
    for i in range(num_rows):
        products.append({
            'product_id': i + 1,
            'name': fake.word().capitalize() + ' ' + fake.word(),
            'category': fake.random_element(elements=('electronics', 'books', 'clothing', 'home', 'sports')),
            'price': round(random.uniform(5.0, 500.0), 2),
            'stock': random.randint(0, 1000)
        })
    return pd.DataFrame(products)

def generate_orders(num_rows, customer_ids, fake):
    orders = []
    for i in range(num_rows):
        customer_id = random.choice(customer_ids)
        order_date = fake.date_time_between(start_date='-2y', end_date='now')
        orders.append({
            'order_id': i + 1,
            'customer_id': customer_id,
            'order_date': order_date,
            'status': random.choice(['pending', 'completed', 'shipped', 'cancelled'])
        })
    return pd.DataFrame(orders)

def generate_order_items(num_rows, order_ids, product_ids, fake):
    order_items = []
    for i in range(num_rows):
        order_id = random.choice(order_ids)
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 5)
        price = round(random.uniform(10.0, 200.0), 2)
        order_items.append({
            'order_item_id': i + 1,
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity,
            'price': price
        })
    return pd.DataFrame(order_items)

def generate_reviews(num_rows, customer_ids, product_ids, fake):
    reviews = []
    for i in range(num_rows):
        customer_id = random.choice(customer_ids)
        product_id = random.choice(product_ids)
        rating = random.randint(1, 5)
        review_date = fake.date_between(start_date='-1y', end_date='today')
        reviews.append({
            'review_id': i + 1,
            'customer_id': customer_id,
            'product_id': product_id,
            'rating': rating,
            'comment': fake.sentence(),
            'review_date': review_date
        })
    return pd.DataFrame(reviews)

def main():
    parser = argparse.ArgumentParser(description="Generate synthetic e-commerce data.")
    parser.add_argument("--rows", type=int, default=100, help="Number of rows to generate for each table.")
    parser.add_argument("--out", type=str, default="data", help="Output directory for CSV files.")
    args = parser.parse_args()

    num_rows = args.rows
    output_dir = args.out

    os.makedirs(output_dir, exist_ok=True)

    fake = Faker()

    print(f"Generating {num_rows} rows of synthetic data...")

    customers_df = generate_customers(num_rows, fake)
    products_df = generate_products(num_rows, fake)
    orders_df = generate_orders(num_rows, customers_df['customer_id'].tolist(), fake)
    order_items_df = generate_order_items(num_rows, orders_df['order_id'].tolist(), products_df['product_id'].tolist(), fake)
    reviews_df = generate_reviews(num_rows, customers_df['customer_id'].tolist(), products_df['product_id'].tolist(), fake)

    customers_df.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
    products_df.to_csv(os.path.join(output_dir, 'products.csv'), index=False)
    orders_df.to_csv(os.path.join(output_dir, 'orders.csv'), index=False)
    order_items_df.to_csv(os.path.join(output_dir, 'order_items.csv'), index=False)
    reviews_df.to_csv(os.path.join(output_dir, 'reviews.csv'), index=False)

    print(f"Synthetic data generated and saved to {output_dir}")

if __name__ == "__main__":
    main()
