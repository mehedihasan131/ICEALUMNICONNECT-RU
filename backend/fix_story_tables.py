#!/usr/bin/env python
import sys
import pymysql
import os

sys.path.insert(0, os.path.dirname(__file__))
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_PORT, MYSQL_DB

def fix_story_tables():
    """Fix story_reactions and story_comments tables"""
    try:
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
        
        # Drop and recreate story_reactions table
        print("Dropping story_reactions table if it exists...")
        cur.execute("DROP TABLE IF EXISTS story_reactions")
        conn.commit()
        
        print("Creating story_reactions table...")
        cur.execute("""
        CREATE TABLE story_reactions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            story_id INT NOT NULL,
            alumni_id INT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (story_id) REFERENCES success_stories(id) ON DELETE CASCADE,
            FOREIGN KEY (alumni_id) REFERENCES alumni(id) ON DELETE CASCADE,
            UNIQUE KEY unique_reaction (story_id, alumni_id),
            INDEX idx_reactions_story (story_id)
        )
        """)
        conn.commit()
        
        # Drop and recreate story_comments table
        print("Dropping story_comments table if it exists...")
        cur.execute("DROP TABLE IF EXISTS story_comments")
        conn.commit()
        
        print("Creating story_comments table...")
        cur.execute("""
        CREATE TABLE story_comments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            story_id INT NOT NULL,
            alumni_id INT DEFAULT NULL,
            parent_comment_id INT DEFAULT NULL,
            comment_text TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            FOREIGN KEY (story_id) REFERENCES success_stories(id) ON DELETE CASCADE,
            FOREIGN KEY (alumni_id) REFERENCES alumni(id) ON DELETE SET NULL,
            FOREIGN KEY (parent_comment_id) REFERENCES story_comments(id) ON DELETE CASCADE,
            INDEX idx_comments_story (story_id),
            INDEX idx_comments_alumni (alumni_id)
        )
        """)
        conn.commit()
        
        cur.close()
        conn.close()
        
        print("\n✓ Tables fixed successfully!")
        
    except Exception as e:
        print(f"[ERROR] Failed to fix tables: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    fix_story_tables()
