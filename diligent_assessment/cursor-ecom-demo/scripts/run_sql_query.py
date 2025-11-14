
import sqlite3
import pandas as pd
import json
import os
import argparse

def run_sql_query(db_path, query_path, output_path):
    conn = sqlite3.connect(db_path)

    with open(query_path, 'r') as f:
        sql_query = f.read()

    df = pd.read_sql_query(sql_query, conn)
    conn.close()

    # Convert DataFrame to a list of dictionaries for JSON output
    results = df.to_dict(orient='records')
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, 'w') as f:
        json.dump(results, f, indent=4)
    
    print(f"Query results saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run SQL query on SQLite DB and save results to JSON.")
    parser.add_argument("--db", type=str, default="db/ecom.db", help="Path to the SQLite database file.")
    parser.add_argument("--query", type=str, required=True, help="Path to the SQL query file.")
    parser.add_argument("--output", type=str, required=True, help="Path to the output JSON file.")
    args = parser.parse_args()

    run_sql_query(args.db, args.query, args.output)


