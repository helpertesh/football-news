#!/usr/bin/env python3
"""
Find and fix database script
"""

from app import app, db
import sqlite3
import os
import glob

with app.app_context():
    # Get database URI from config
    db_uri = app.config['SQLALCHEMY_DATABASE_URI']
    print(f"Database URI from config: {db_uri}")
    
    # Extract path
    if db_uri.startswith('sqlite:///'):
        db_path = db_uri.replace('sqlite:///', '')
    elif db_uri.startswith('sqlite://'):
        db_path = db_uri.replace('sqlite://', '')
    else:
        db_path = 'footballnews.db'
    
    print(f"\nExpected database path: {db_path}")
    print(f"Absolute path: {os.path.abspath(db_path)}")
    print(f"Exists: {os.path.exists(db_path)}")
    
    # Search for all .db files
    print("\nSearching for .db files...")
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    
    # Search in current directory and subdirectories
    db_files = []
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.db'):
                full_path = os.path.join(root, file)
                db_files.append(full_path)
                print(f"  Found: {full_path}")
    
    if not db_files:
        print("\nNo .db files found. The database might not exist yet.")
        print("This is OK - we'll create it with the new schema.")
        
        # Create database with all tables
        print("\nCreating database with new schema...")
        db.create_all()
        print("✅ Database created with all tables and columns!")
    else:
        # Use the first database file found
        db_path = db_files[0]
        print(f"\nUsing database: {db_path}")
        
        # Check if quiz table exists
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if quiz table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='quiz'")
        quiz_exists = cursor.fetchone()
        
        if quiz_exists:
            # Get current columns
            cursor.execute("PRAGMA table_info(quiz)")
            columns = [col[1] for col in cursor.fetchall()]
            print(f"Current quiz columns: {columns}")
            
            # Add missing columns
            added = False
            for col_name in ['option1_image', 'option2_image', 'option3_image', 'option4_image']:
                if col_name not in columns:
                    try:
                        cursor.execute(f"ALTER TABLE quiz ADD COLUMN {col_name} VARCHAR(500)")
                        print(f"✓ Added {col_name}")
                        added = True
                    except Exception as e:
                        print(f"✗ Error adding {col_name}: {e}")
            
            if added:
                conn.commit()
                print("✓ Quiz table updated!")
            else:
                print("✓ All columns already exist!")
        else:
            print("Quiz table doesn't exist yet. Creating all tables...")
            conn.close()
            db.create_all()
            print("✅ All tables created!")
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
        
        conn.close()
        
        # Ensure all new tables exist
        print("\nEnsuring all tables exist...")
        db.create_all()
        print("✅ All tables verified!")
    
    print("\n" + "="*50)
    print("✅ Database setup complete!")
    print("="*50)





