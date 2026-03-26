# Deploying to PythonAnywhere - Step by Step Guide

## Prerequisites
- PythonAnywhere account (free tier available)
- Your Flask app code ready

---

## Step 1: Upload Your Files

### Option A: Using Git (Recommended)
1. Push your code to GitHub
2. In PythonAnywhere, go to **Consoles** → **Bash**
3. Clone your repository:
   ```bash
   cd ~
   git clone https://github.com/yourusername/footballnews.git
   ```

### Option B: Using Files Tab
1. Go to **Files** tab in PythonAnywhere
2. Navigate to `/home/yourusername/`
3. Create folder: `footballnews`
4. Upload all your files:
   - `app.py`
   - `requirements.txt`
   - `templates/` folder
   - `static/` folder (if you have one)
   - `wsgi.py` (we'll create this)

---

## Step 2: Install Dependencies

1. Go to **Consoles** → **Bash**
2. Navigate to your project:
   ```bash
   cd ~/footballnews
   ```
3. Create virtual environment (recommended):
   ```bash
   python3.10 -m venv venv
   source venv/bin/activate
   ```
4. Install packages:
   ```bash
   pip install --user -r requirements.txt
   ```

**Note:** If you get permission errors, use `--user` flag or install without venv:
```bash
pip3.10 install --user Flask Flask-SQLAlchemy Werkzeug
```

---

## Step 3: Configure WSGI File

1. Go to **Web** tab in PythonAnywhere
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select Python version (3.10 recommended)
5. Click on the WSGI configuration file link
6. Replace the content with:

```python
import sys

# Add your project directory to the path
path = '/home/yourusername/footballnews'
if path not in sys.path:
    sys.path.insert(0, path)

# Import the Flask app
from app import app as application

# If you have any initialization code, put it here
if __name__ == "__main__":
    application.run()
```

**Important:** Replace `yourusername` with your actual PythonAnywhere username!

---

## Step 4: Configure Static Files

In the **Web** tab:

1. **Static files:**
   - URL: `/static/`
   - Directory: `/home/yourusername/footballnews/static/`

2. **Static files (for uploads):**
   - URL: `/uploads/`
   - Directory: `/home/yourusername/footballnews/static/uploads/`

---

## Step 5: Update app.py for PythonAnywhere

Your `app.py` needs a small modification. The database path should work, but make sure file paths are correct.

**Check these in app.py:**
- Database path: `sqlite:///footballnews.db` (this will create in project folder)
- Upload folder: `static/uploads` (relative path works)

---

## Step 6: Initialize Database

1. Go to **Consoles** → **Bash**
2. Navigate to your project:
   ```bash
   cd ~/footballnews
   ```
3. Run Python to create database:
   ```bash
   python3.10
   ```
4. In Python shell:
   ```python
   from app import app, db
   with app.app_context():
       db.create_all()
       print("Database created!")
   ```
5. Exit: `exit()`

---

## Step 7: Set Environment Variables (Optional)

In **Web** tab → **Environment variables**, add:
- `SECRET_KEY`: Your secret key (generate a random one)
- `FLASK_ENV`: `production`

---

## Step 8: Reload Web App

1. Go to **Web** tab
2. Click the green **Reload** button
3. Your site should now be live at: `yourusername.pythonanywhere.com`

---

## Step 9: Access Your Site

- **Public URL:** `https://yourusername.pythonanywhere.com`
- **Admin Panel:** `https://yourusername.pythonanywhere.com/admin/login`
- **Default Login:**
  - Username: `admin`
  - Password: `admin123`

**IMPORTANT:** Change the default password immediately!

---

## Troubleshooting

### Error: "No module named 'flask'"
**Solution:** Install packages:
```bash
pip3.10 install --user Flask Flask-SQLAlchemy Werkzeug
```

### Error: "Database locked"
**Solution:** Make sure only one process is accessing the database. Restart web app.

### Error: "Template not found"
**Solution:** Check that `templates/` folder is in the correct location.

### Static files not loading
**Solution:** 
1. Check static files configuration in Web tab
2. Make sure URLs match: `/static/` → `/home/yourusername/footballnews/static/`

### 500 Internal Server Error
**Solution:**
1. Check **Web** tab → **Error log**
2. Look for specific error messages
3. Common issues:
   - Missing packages
   - Wrong file paths
   - Database not initialized

---

## File Structure on PythonAnywhere

```
/home/yourusername/
└── footballnews/
    ├── app.py
    ├── wsgi.py
    ├── requirements.txt
    ├── footballnews.db (created automatically)
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   └── ...
    └── static/
        └── uploads/
```

---

## Important Notes

1. **Free tier limitations:**
   - Website sleeps after inactivity
   - Limited CPU time
   - Limited storage

2. **Database:**
   - SQLite works fine on PythonAnywhere
   - Database file is in your project folder
   - Backup regularly!

3. **File uploads:**
   - Files are stored in `static/uploads/`
   - Make sure folder exists and has write permissions

4. **Scheduled tasks:**
   - Use **Tasks** tab for cron jobs
   - Can backup database daily

---

## Quick Checklist

- [ ] Files uploaded to PythonAnywhere
- [ ] Dependencies installed
- [ ] WSGI file configured
- [ ] Static files configured
- [ ] Database initialized
- [ ] Web app reloaded
- [ ] Site accessible
- [ ] Default password changed

---

## Next Steps After Deployment

1. **Change default admin password**
2. **Add your content** (posts, quizzes)
3. **Set background image**
4. **Add ads/affiliate links**
5. **Test all features**

Your site is now live! 🚀

