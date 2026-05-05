#!/usr/bin/env python
import mysql.connector
from config import DB_CONFIG

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    # Check if name column exists
    cur.execute("SHOW COLUMNS FROM admin_accounts LIKE 'name'")
    if not cur.fetchone():
        print('Adding name column to admin_accounts...')
        cur.execute("ALTER TABLE admin_accounts ADD COLUMN name VARCHAR(120) DEFAULT NULL AFTER username")
        conn.commit()
        print('✓ name column added successfully!')
    else:
        print('✓ name column already exists')
    
    cur.close()
    conn.close()
except Exception as e:
    print(f'✗ Error: {e}')
