# 🔐 Password Change Feature - Upload Guide

## ✅ All Changes Complete!

The password change feature has been added to your admin panel. Here's what was changed and what you need to upload.

---

## 📁 Files That Were Changed/Created

### 1. **`app.py`** (Modified)
   - **Location**: Root folder (`C:\Users\hp\my projects\footballnews\app.py`)
   - **What changed**: Added `/admin/change-password` route
   - **Action**: ✅ Upload this file

### 2. **`templates/admin.html`** (Modified)
   - **Location**: Templates folder (`templates/admin.html`)
   - **What changed**: Added "Change Password" button in Quick Actions
   - **Action**: ✅ Upload this file

### 3. **`templates/change_password.html`** (New File)
   - **Location**: Templates folder (`templates/change_password.html`)
   - **What changed**: New password change form template
   - **Action**: ✅ Upload this NEW file

---

## 📤 Upload Instructions for PythonAnywhere

### Step 1: Upload `app.py`
1. Go to PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/`
3. Click **"Upload a file"**
4. Select your local `app.py` file
5. Click **"Upload"** (it will replace the old one)

### Step 2: Upload `admin.html`
1. Still in PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/templates/`
3. Click **"Upload a file"**
4. Select your local `templates/admin.html` file
5. Click **"Upload"** (it will replace the old one)

### Step 3: Upload `change_password.html` (NEW FILE)
1. Still in PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/templates/`
3. Click **"Upload a file"**
4. Select your local `templates/change_password.html` file
5. Click **"Upload"**

### Step 4: Reload Web App
1. Go to PythonAnywhere → **Web** tab
2. Click the green **"Reload"** button
3. Wait for it to finish (usually 10-30 seconds)

### Step 5: Test It!
1. Visit: `https://helpertesh.pythonanywhere.com/admin/login`
2. Login with your current credentials
3. You should see a blue **"Change Password"** button in the Quick Actions section
4. Click it and test changing your password!

---

## 🎯 How to Use the Password Change Feature

1. **Login** to admin panel: `/admin/login`
2. **Click** the blue "Change Password" button
3. **Enter**:
   - Current Password (your existing password)
   - New Password (min. 6 characters)
   - Confirm New Password (must match)
4. **Click** "Change Password"
5. **Logout** and **login again** with your new password

---

## 🔒 Security Features

- ✅ Requires current password verification
- ✅ New password must be at least 6 characters
- ✅ Passwords must match
- ✅ Only logged-in users can change their password
- ✅ Password is securely hashed before storage

---

## 📝 Quick Checklist

Before uploading, make sure you have:
- [ ] `app.py` file (modified)
- [ ] `templates/admin.html` file (modified)
- [ ] `templates/change_password.html` file (new)

After uploading:
- [ ] Uploaded `app.py` to `/home/helpertesh/footballnews/`
- [ ] Uploaded `admin.html` to `/home/helpertesh/footballnews/templates/`
- [ ] Uploaded `change_password.html` to `/home/helpertesh/footballnews/templates/`
- [ ] Reloaded web app in PythonAnywhere
- [ ] Tested the password change feature

---

## ⚠️ Important Reminder

**Change your default password (`admin123`) immediately after uploading!**

The default password is not secure for a live website.

---

## 🆘 Troubleshooting

**If the "Change Password" button doesn't appear:**
- Make sure you uploaded `templates/admin.html`
- Make sure you reloaded the web app

**If you get an error when changing password:**
- Make sure you uploaded `app.py`
- Make sure you uploaded `templates/change_password.html`
- Check that you entered the correct current password
- Make sure new password is at least 6 characters

**If nothing works:**
- Double-check all 3 files were uploaded correctly
- Make sure you clicked "Reload" in the Web tab
- Try logging out and logging back in

---

## ✅ You're All Set!

Once you upload these 3 files and reload, you'll be able to change your password directly from the admin panel!






