# 🔧 Fix Internal Server Error

## Quick Fix Steps

### Step 1: Check Error Logs
1. Go to PythonAnywhere → **Web** tab
2. Click on **"Error log"** link
3. Copy the error message and see what's wrong

### Step 2: Most Common Fix - Database Update

The error is likely because the database needs new columns/tables. Here's how to fix:

**Option A: Recreate Database (if you don't mind losing data)**
1. Go to PythonAnywhere → **Files** tab
2. Navigate to `/home/helpertesh/footballnews/`
3. Delete or rename `footballnews.db` (backup first!)
4. Reload your web app
5. Database will be recreated automatically

**Option B: Keep Existing Data (Recommended)**
1. Go to PythonAnywhere → **Consoles** tab
2. Click **"Bash"**
3. Run these commands:
   ```bash
   cd ~/footballnews
   python3.10
   ```
4. Then in Python:
   ```python
   from app import app, db
   with app.app_context():
       db.create_all()
       print("Database updated!")
       exit()
   ```
5. Type `exit()` to exit Python
6. Reload your web app

### Step 3: Check Flask-Mail Installation
If error mentions Flask-Mail:
1. Go to **Consoles** → **Bash**
2. Run: `pip3.10 install --user Flask-Mail`
3. Reload web app

### Step 4: Check File Permissions
Make sure upload folder exists:
1. Go to **Consoles** → **Bash**
2. Run:
   ```bash
   cd ~/footballnews
   mkdir -p static/uploads
   chmod 755 static/uploads
   ```

### Step 5: Verify app.py Syntax
1. Upload the latest `app.py` file
2. Make sure it uploaded completely
3. Reload web app

---

## Most Likely Issue

The database schema changed (added new columns to Quiz, new tables for PostImage/PostVideo). SQLite should handle this automatically, but if you have existing data, you might need to:

1. **Backup your database first!**
2. Run the database update (Option B above)
3. If that doesn't work, recreate the database (Option A)

---

## Still Not Working?

1. Check the **Error log** in PythonAnywhere Web tab
2. Share the error message
3. Common errors:
   - `no such column: option1_image` → Database needs update
   - `ImportError: No module named 'flask_mail'` → Install Flask-Mail
   - `Permission denied` → Check file permissions
   - `Table already exists` → This is OK, ignore it

---

## Quick Test

After fixing, test:
1. Visit your homepage - should load
2. Visit `/admin/login` - should work
3. Try adding a quiz - should work
4. Try adding a post - should work





