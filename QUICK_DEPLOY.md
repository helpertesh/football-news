# Quick PythonAnywhere Deployment Guide

## 🚀 Fast Setup (5 Minutes)

### Step 1: Sign Up
1. Go to https://www.pythonanywhere.com
2. Sign up for free account
3. Note your username (shown in top-right)

### Step 2: Upload Files
**Option A - Using Files Tab:**
1. Click **Files** tab
2. Navigate to `/home/yourusername/`
3. Create folder: `footballnews`
4. Upload these files:
   - `app.py`
   - `requirements.txt`
   - `wsgi.py` (update username inside!)
   - `templates/` folder (drag and drop)
   - Create `static/uploads/` folder

**Option B - Using Git:**
```bash
cd ~
git clone https://github.com/yourusername/footballnews.git
```

### Step 3: Install Packages
1. Click **Consoles** → **Bash**
2. Run:
```bash
cd ~/footballnews
pip3.10 install --user Flask Flask-SQLAlchemy Werkzeug
```

### Step 4: Create Web App
1. Click **Web** tab
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select **Python 3.10**
5. Click the **WSGI configuration file** link
6. **Replace ALL content** with your `wsgi.py` content
7. **IMPORTANT:** Change `yourusername` to your actual username!

### Step 5: Configure Static Files
In **Web** tab, scroll to **Static files** section:

**Add these mappings:**
1. URL: `/static/`
   Directory: `/home/yourusername/footballnews/static/`

2. URL: `/uploads/`
   Directory: `/home/yourusername/footballnews/static/uploads/`

### Step 6: Initialize Database
1. Go to **Consoles** → **Bash**
2. Run:
```bash
cd ~/footballnews
python3.10
```
3. In Python:
```python
from app import app, db
with app.app_context():
    db.create_all()
    print("Database created!")
exit()
```

### Step 7: Reload
1. Go to **Web** tab
2. Click green **Reload** button
3. Wait for "Reloading..." to finish

### Step 8: Test
Visit: `https://yourusername.pythonanywhere.com`

**Admin Login:**
- URL: `https://yourusername.pythonanywhere.com/admin/login`
- Username: `admin`
- Password: `admin123`
- **CHANGE THIS PASSWORD IMMEDIATELY!**

---

## ✅ That's It!

Your site is now live! 🎉

## 📝 Important Notes

1. **Free tier:** Site sleeps after inactivity (wakes up when visited)
2. **Database:** SQLite file is in your project folder
3. **Files:** Uploads go to `static/uploads/`
4. **Updates:** After code changes, click Reload in Web tab

## 🐛 Troubleshooting

**500 Error?**
- Check **Web** tab → **Error log**
- Usually missing packages or wrong paths

**Can't login?**
- Make sure database was initialized
- Check error log for details

**Files not uploading?**
- Make sure `static/uploads/` folder exists
- Check folder permissions

---

## 📚 Full Guide

See `PYTHONANYWHERE_DEPLOYMENT.md` for detailed instructions.

