#!/usr/bin/env python3
"""
Quick error checker - run this to see what's wrong
"""

import sys
import os

print("Checking for common issues...\n")

# Check Flask-Mail
try:
    from flask_mail import Mail, Message
    print("✓ Flask-Mail is installed")
except ImportError:
    print("✗ Flask-Mail is NOT installed")
    print("  Fix: pip3.10 install --user Flask-Mail")

# Check database
try:
    from app import app, db
    with app.app_context():
        db_uri = app.config['SQLALCHEMY_DATABASE_URI']
        print(f"\n✓ App imports successfully")
        print(f"  Database URI: {db_uri}")
        
        # Check if database exists
        if 'sqlite:///' in db_uri:
            db_path = db_uri.replace('sqlite:///', '')
        else:
            db_path = 'footballnews.db'
        
        if os.path.exists(db_path):
            print(f"✓ Database file exists: {db_path}")
            
            # Check quiz table
            import sqlite3
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check if quiz table exists
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='quiz'")
            if cursor.fetchone():
                print("✓ Quiz table exists")
                
                # Check columns
                cursor.execute("PRAGMA table_info(quiz)")
                cols = [c[1] for c in cursor.fetchall()]
                print(f"  Quiz columns: {cols}")
                
                required_cols = ['option1_image', 'option2_image', 'option3_image', 'option4_image']
                missing = [c for c in required_cols if c not in cols]
                if missing:
                    print(f"✗ Missing columns: {missing}")
                    print("  Fix: Run the database update script")
                else:
                    print("✓ All required columns exist")
            else:
                print("✗ Quiz table does NOT exist")
                print("  Fix: Run db.create_all()")
            
            conn.close()
        else:
            print(f"✗ Database file NOT found: {db_path}")
            print("  Fix: The database needs to be created")
        
except Exception as e:
    print(f"\n✗ Error importing app: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*50)
print("Check complete!")
print("="*50)





