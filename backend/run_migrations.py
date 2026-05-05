#!/usr/bin/env python
import sys
import pymysql
import os

# Read database config from config.py
sys.path.insert(0, os.path.dirname(__file__))
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_PORT, MYSQL_DB

def run_migrations():
    """Run SQL migrations from schema.sql"""
    try:
        # Connect to MySQL
        conn = pymysql.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DB,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        
        cur = conn.cursor()
        
        # Read schema.sql
        with open('schema.sql', 'r', encoding='utf-8') as f:
            sql_content = f.read()
        
        # Execute SQL statements (split by semicolon)
        statements = [s.strip() for s in sql_content.split(';') if s.strip()]
        
        for stmt in statements:
            try:
                print(f"Executing: {stmt[:80]}...")
                cur.execute(stmt)
            except Exception as e:
                print(f"  Error: {e}")
        
        conn.commit()
        cur.close()
        conn.close()
        
        print("\n✓ Migrations completed successfully!")
        
    except Exception as e:
        print(f"[ERROR] Failed to run migrations: {e}")
        sys.exit(1)

if __name__ == '__main__':
    run_migrations()
