#!/usr/bin/env python3
"""
Database Update Script
Run this to update your database with new columns and tables
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db
import sqlite3

def update_database():
    """Update database schema safely"""
    with app.app_context():
        # Get database path
        db_uri = app.config['SQLALCHEMY_DATABASE_URI']
        print(f"Database URI: {db_uri}")
        
        if db_uri.startswith('sqlite:///'):
            db_path = db_uri.replace('sqlite:///', '')
        elif db_uri.startswith('sqlite://'):
            db_path = db_uri.replace('sqlite://', '')
        else:
            print("This script only works with SQLite databases")
            return
        
        # Try to find database in current directory or common locations
        possible_paths = [
            db_path,
            os.path.join(os.getcwd(), db_path),
            os.path.join(os.path.dirname(__file__), db_path),
            'footballnews.db',
            os.path.join(os.getcwd(), 'footballnews.db'),
            os.path.join(os.path.dirname(__file__), 'footballnews.db'),
        ]
        
        db_path = None
        for path in possible_paths:
            if os.path.exists(path):
                db_path = path
                break
        
        if not db_path:
            print(f"Database not found. Searching for .db files...")
            import glob
            current_dir = os.getcwd()
            db_files = glob.glob('*.db') + glob.glob(os.path.join(current_dir, '*.db'))
            
            if db_files:
                print(f"Found database files:")
                for f in db_files:
                    print(f"  - {f}")
                # Use the first one found
                db_path = db_files[0]
                print(f"\nUsing: {db_path}")
            else:
                print("No .db files found in current directory.")
                print("Creating new database at: footballnews.db")
                db_path = 'footballnews.db'
                db.create_all()
                print("✓ New database created!")
                return
        
        print(f"Found database at: {db_path}")
        
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        try:
            # Check if Quiz table has new columns
            cursor.execute("PRAGMA table_info(quiz)")
            columns = [col[1] for col in cursor.fetchall()]
            print(f"Current quiz columns: {columns}")
            
            # Add new columns if they don't exist
            if 'option1_image' not in columns:
                print("Adding option1_image column to quiz table...")
                cursor.execute("ALTER TABLE quiz ADD COLUMN option1_image VARCHAR(500)")
                print("✓ Added option1_image")
            
            if 'option2_image' not in columns:
                print("Adding option2_image column to quiz table...")
                cursor.execute("ALTER TABLE quiz ADD COLUMN option2_image VARCHAR(500)")
                print("✓ Added option2_image")
            
            if 'option3_image' not in columns:
                print("Adding option3_image column to quiz table...")
                cursor.execute("ALTER TABLE quiz ADD COLUMN option3_image VARCHAR(500)")
                print("✓ Added option3_image")
            
            if 'option4_image' not in columns:
                print("Adding option4_image column to quiz table...")
                cursor.execute("ALTER TABLE quiz ADD COLUMN option4_image VARCHAR(500)")
                print("✓ Added option4_image")
            
            conn.commit()
            print("\n✓ Quiz table updated successfully!")
            
        except Exception as e:
            print(f"\n❌ Error updating quiz table: {e}")
            conn.rollback()
            import traceback
            traceback.print_exc()
        
        conn.close()
        
        # Create all new tables (PostImage, PostVideo, Subscriber, etc.)
        print("\nCreating/updating new tables...")
        try:
            db.create_all()
            print("✓ All tables created/updated!")
        except Exception as e:
            print(f"❌ Error creating tables: {e}")
            import traceback
            traceback.print_exc()
        
        print("\n" + "="*50)
        print("✅ Database update complete!")
        print("You can now reload your web app.")
        print("="*50)

if __name__ == '__main__':
    update_database()

