"""
Database update script to add quiz_ads junction table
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
                # Check if quiz_ads table exists
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='quiz_ads'")
                table_exists = cursor.fetchone()
                
                if not table_exists:
                    print("Creating quiz_ads junction table...")
                    cursor.execute("""
                        CREATE TABLE quiz_ads (
                            quiz_id INTEGER NOT NULL,
                            ad_id INTEGER NOT NULL,
                            position_in_quiz VARCHAR(50),
                            "order" INTEGER DEFAULT 0,
                            PRIMARY KEY (quiz_id, ad_id),
                            FOREIGN KEY (quiz_id) REFERENCES quiz (id),
                            FOREIGN KEY (ad_id) REFERENCES ad (id)
                        )
                    """)
                    print("✓ quiz_ads table created!")
                else:
                    print("✓ quiz_ads table already exists")
                
                conn.commit()
                print("✅ Database update complete!")
                print("You can now assign ads to specific quizzes in the admin panel.")
                
            except Exception as e:
                print(f"Error updating database: {e}")
                conn.rollback()
            finally:
                conn.close()
        else:
            print(f"Database not found at: {db_path}. Creating new one...")
            db.create_all()
            print("✅ New database created with quiz_ads table!")

if __name__ == '__main__':
    update_database()


