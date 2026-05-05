#!/usr/bin/env python3
"""Set or update the super-admin credentials in the `admin_accounts` table.

Run from the repository root:

    python scripts/set_super_admin_credentials.py
"""
import os
import sys
import pymysql
from werkzeug.security import generate_password_hash

# Ensure backend config can be imported
HERE = os.path.dirname(__file__)
BACKEND_DIR = os.path.abspath(os.path.join(HERE, '..', 'backend'))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import config

NEW_USERNAME = "iceaa.ru.2000@gmail.com"
NEW_PASSWORD = "@0002.ur.aaeci"


def main():
    conn = pymysql.connect(
        host=config.MYSQL_HOST,
        port=int(config.MYSQL_PORT or 3306),
        user=config.MYSQL_USER,
        password=config.MYSQL_PASSWORD,
        database=config.MYSQL_DB,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )

    cur = conn.cursor()
    try:
        # Prefer updating an existing super_admin
        cur.execute("SELECT id FROM admin_accounts WHERE role='super_admin' LIMIT 1")
        row = cur.fetchone()
        hashed = generate_password_hash(NEW_PASSWORD)
        if row:
            cur.execute(
                "UPDATE admin_accounts SET username=%s, password_hash=%s, is_active=1, last_login_at=NULL WHERE id=%s",
                (NEW_USERNAME, hashed, row['id']),
            )
            print(f"Updated existing super_admin id={row['id']}")
            return

        # If no super_admin, try to find a generic admin account to upgrade
        cur.execute("SELECT id FROM admin_accounts WHERE username=%s LIMIT 1", (config.ADMIN_USERNAME,))
        ex = cur.fetchone()
        if ex:
            cur.execute(
                "UPDATE admin_accounts SET username=%s, password_hash=%s, role='super_admin', is_active=1 WHERE id=%s",
                (NEW_USERNAME, hashed, ex['id']),
            )
            print(f"Upgraded admin id={ex['id']} to super_admin with new credentials")
            return

        # Otherwise insert a new super_admin row
        cur.execute(
            "INSERT INTO admin_accounts (username, name, password_hash, role, is_active, created_by) VALUES (%s, %s, %s, 'super_admin', 1, %s)",
            (NEW_USERNAME, 'Super Admin', hashed, NEW_USERNAME),
        )
        print("Inserted new super_admin account")
    finally:
        try:
            cur.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass


if __name__ == '__main__':
    main()
