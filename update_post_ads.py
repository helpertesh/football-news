"""
Database update script to add post_ads junction table
Run this in PythonAnywhere Bash console after uploading app.py
"""
import sys
import os
from app import app, db
import sqlite3

def update_database():
    with app.app_context():
        db_uri = app.config['SQLALCHEMY_DATABASE_URI']
        if db_uri.startswith('sqlite:///'):
            db_path = db_uri.replace('sqlite:///', '')
        else:
            db_path = 'footballnews.db'  # Fallback

        if os.path.exists(db_path):
            print(f"Found database at: {db_path}")
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            try:
                # Check if post_ads table exists
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='post_ads'")
                table_exists = cursor.fetchone()
                
                if not table_exists:
                    print("Creating post_ads junction table...")
                    cursor.execute("""
                        CREATE TABLE post_ads (
                            post_id INTEGER NOT NULL,
                            ad_id INTEGER NOT NULL,
                            position_in_post VARCHAR(50),
                            "order" INTEGER DEFAULT 0,
                            PRIMARY KEY (post_id, ad_id),
                            FOREIGN KEY (post_id) REFERENCES post (id),
                            FOREIGN KEY (ad_id) REFERENCES ad (id)
                        )
                    """)
                    print("✓ post_ads table created!")
                else:
                    print("✓ post_ads table already exists")
                
                conn.commit()
                print("✅ Database update complete!")
                print("You can now assign ads to specific posts in the admin panel.")
                
            except Exception as e:
                print(f"Error updating database: {e}")
                conn.rollback()
            finally:
                conn.close()
        else:
            print(f"Database not found at: {db_path}. Creating new one...")
            db.create_all()
            print("✅ New database created with post_ads table!")

if __name__ == '__main__':
    update_database()



