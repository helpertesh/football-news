# PythonAnywhere Deployment Checklist

## Before You Start
- [ ] Have PythonAnywhere account (sign up at pythonanywhere.com)
- [ ] Know your PythonAnywhere username
- [ ] Have all your files ready

## Step-by-Step Deployment

### 1. Upload Files
- [ ] Go to Files tab
- [ ] Create folder: `/home/yourusername/footballnews`
- [ ] Upload all files:
  - [ ] `app.py`
  - [ ] `requirements.txt`
  - [ ] `wsgi.py` (update with your username!)
  - [ ] `templates/` folder (all HTML files)
  - [ ] Create `static/uploads/` folder

### 2. Install Packages
- [ ] Open Bash console
- [ ] Run: `pip3.10 install --user Flask Flask-SQLAlchemy Werkzeug`
- [ ] Verify installation

### 3. Configure Web App
- [ ] Go to Web tab
- [ ] Click "Add a new web app"
- [ ] Choose "Manual configuration"
- [ ] Select Python 3.10
- [ ] Edit WSGI file (replace content with your wsgi.py)
- [ ] Update username in WSGI file

### 4. Configure Static Files
- [ ] In Web tab, add static file mapping:
  - URL: `/static/`
  - Directory: `/home/yourusername/footballnews/static/`
- [ ] Add uploads mapping:
  - URL: `/uploads/`
  - Directory: `/home/yourusername/footballnews/static/uploads/`

### 5. Initialize Database
- [ ] Open Bash console
- [ ] Run Python: `python3.10`
- [ ] Execute:
  ```python
  from app import app, db
  with app.app_context():
      db.create_all()
  ```
- [ ] Exit Python

### 6. Reload & Test
- [ ] Click green "Reload" button in Web tab
- [ ] Visit: `https://yourusername.pythonanywhere.com`
- [ ] Test homepage
- [ ] Test admin login: `/admin/login`
- [ ] Change default password!

## Common Issues & Fixes

### Issue: Module not found
**Fix:** Install packages with `--user` flag

### Issue: 500 Error
**Fix:** Check error log in Web tab

### Issue: Static files not loading
**Fix:** Verify static file mappings in Web tab

### Issue: Database errors
**Fix:** Make sure database was initialized

## Your Site URLs
- Homepage: `https://yourusername.pythonanywhere.com`
- Admin: `https://yourusername.pythonanywhere.com/admin/login`
- Football: `https://yourusername.pythonanywhere.com/football`
- News: `https://yourusername.pythonanywhere.com/news`

## Security Reminders
- [ ] Change default admin password
- [ ] Set strong SECRET_KEY in environment variables
- [ ] Don't commit sensitive data to Git

