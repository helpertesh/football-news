# 📝 Site Name Change: "Kenya Trending" → "News Hub"

## ✅ All Changes Complete!

The site name has been changed from "Kenya Trending" to "News Hub" throughout the application.

---

## 📁 Files That Were Changed

### 1. **`app.py`** (Modified)
   - **Location**: Root folder (`C:\Users\hp\my projects\footballnews\app.py`)
   - **What changed**: 
     - Updated route comment: "Kenya trending news posts" → "News Hub posts"
     - Updated category name: `category='Kenya Trending News'` → `category='News Hub'`
   - **Action**: ✅ **Upload this file**

### 2. **`templates/index.html`** (Modified)
   - **Location**: Templates folder (`templates/index.html`)
   - **What changed**: 
     - Updated homepage heading: "Kenya trending news" → "News Hub"
   - **Action**: ✅ **Upload this file**

### 3. **`templates/add_post.html`** (Modified)
   - **Location**: Templates folder (`templates/add_post.html`)
   - **What changed**: 
     - Updated dropdown option: "Kenya Trending News" → "News Hub"
   - **Action**: ✅ **Upload this file**

### 4. **`templates/edit_post.html`** (Modified)
   - **Location**: Templates folder (`templates/edit_post.html`)
   - **What changed**: 
     - Updated dropdown option: "NewsWave" → "News Hub" (for consistency)
   - **Action**: ✅ **Upload this file**

---

## 📤 Upload Instructions for PythonAnywhere

### Step 1: Upload `app.py`
1. Go to PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/`
3. Click **"Upload a file"**
4. Select your local `app.py` file
5. Click **"Upload"** (it will replace the old one)

### Step 2: Upload `index.html`
1. Still in PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/templates/`
3. Click **"Upload a file"**
4. Select your local `templates/index.html` file
5. Click **"Upload"** (it will replace the old one)

### Step 3: Upload `add_post.html`
1. Still in PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/templates/`
3. Click **"Upload a file"**
4. Select your local `templates/add_post.html` file
5. Click **"Upload"** (it will replace the old one)

### Step 4: Upload `edit_post.html`
1. Still in PythonAnywhere → **Files** tab
2. Navigate to: `/home/helpertesh/footballnews/templates/`
3. Click **"Upload a file"**
4. Select your local `templates/edit_post.html` file
5. Click **"Upload"** (it will replace the old one)

### Step 5: Reload Web App
1. Go to PythonAnywhere → **Web** tab
2. Click the green **"Reload"** button
3. Wait for it to finish (usually 10-30 seconds)

### Step 6: Test It!
1. Visit: `https://helpertesh.pythonanywhere.com/`
2. Check the homepage - you should see **"News Hub"** instead of "Kenya trending news"
3. Visit: `https://helpertesh.pythonanywhere.com/news`
4. Check the page title - should show **"News Hub"**
5. Go to admin panel and add/edit a post - the dropdown should show **"News Hub"**

---

## 🎯 Where You'll See "News Hub"

After uploading, you'll see "News Hub" in these places:

1. ✅ **Homepage** - Section heading for trending news
2. ✅ **News Category Page** (`/news`) - Page title and heading
3. ✅ **Admin Panel** - When adding a new post (category dropdown)
4. ✅ **Admin Panel** - When editing an existing post (category dropdown)

---

## 📝 Quick Checklist

Before uploading, make sure you have:
- [ ] `app.py` file (modified)
- [ ] `templates/index.html` file (modified)
- [ ] `templates/add_post.html` file (modified)
- [ ] `templates/edit_post.html` file (modified)

After uploading:
- [ ] Uploaded `app.py` to `/home/helpertesh/footballnews/`
- [ ] Uploaded `index.html` to `/home/helpertesh/footballnews/templates/`
- [ ] Uploaded `add_post.html` to `/home/helpertesh/footballnews/templates/`
- [ ] Uploaded `edit_post.html` to `/home/helpertesh/footballnews/templates/`
- [ ] Reloaded web app in PythonAnywhere
- [ ] Tested homepage - shows "News Hub"
- [ ] Tested `/news` page - shows "News Hub"
- [ ] Tested admin panel - dropdown shows "News Hub"

---

## ⚠️ Important Notes

- The database category value (`'news'`) remains the same - only the display name changed
- Existing posts with category "news" will automatically show as "News Hub" after upload
- No database migration needed - this is just a display name change

---

## 🆘 Troubleshooting

**If "News Hub" doesn't appear on the homepage:**
- Make sure you uploaded `templates/index.html`
- Make sure you reloaded the web app

**If the category page still shows "Kenya Trending News":**
- Make sure you uploaded `app.py`
- Make sure you reloaded the web app

**If the admin dropdown doesn't show "News Hub":**
- Make sure you uploaded both `templates/add_post.html` and `templates/edit_post.html`
- Make sure you reloaded the web app

**If nothing works:**
- Double-check all 4 files were uploaded correctly
- Make sure you clicked "Reload" in the Web tab
- Clear your browser cache and try again

---

## ✅ You're All Set!

Once you upload these 4 files and reload, "News Hub" will appear throughout your site!





