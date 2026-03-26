# 🔧 Troubleshooting: Ads Not Displaying

## Quick Checklist

### 1. **Verify Ad is Saved Correctly**
   - Go to: `https://helpertesh.pythonanywhere.com/admin/ads`
   - Check if your ad appears in the list
   - Verify:
     - ✅ **Name** is set
     - ✅ **Type** is "Custom HTML/Code"
     - ✅ **Position** is "Header"
     - ✅ **Status** shows "Active" (green badge)
     - ✅ **Ad Code** field has your AdJera script

### 2. **Check Ad Details**
   - Click the **Edit** icon (pencil) next to your ad
   - Verify:
     - Ad Type = "Custom HTML/Code"
     - Position = "Header"
     - Active checkbox is ✅ checked
     - Ad Code field contains your full AdJera script:
       ```html
       <script>
         atOptions = {
           'key' : 'ceb71904a5775d87fb9176eaaa442ed5',
           'format' : 'iframe',
           'height' : 250,
           'width' : 300,
           'params' : {}
         };
       </script>
       <script src="https://www.highperformanceformat.com/ceb71904a5775d87fb9176eaaa442ed5/invoke.js"></script>
       ```

### 3. **Debug Route** (After uploading updated app.py)
   - Go to: `https://helpertesh.pythonanywhere.com/admin/ads/debug`
   - This will show:
     - Total ads in database
     - Header ads count
     - Details of all ads
     - Whether ad_code is saved

### 4. **Common Issues & Fixes**

#### Issue 1: Ad Code is Empty
**Symptom**: Ad exists but code field is empty
**Fix**: 
- Edit the ad
- Paste the full AdJera script in "Ad Code" field
- Save

#### Issue 2: Ad is Inactive
**Symptom**: Ad exists but status shows "Inactive"
**Fix**:
- Edit the ad
- Check the "Active" checkbox
- Save

#### Issue 3: Wrong Position
**Symptom**: Ad exists but position is not "Header"
**Fix**:
- Edit the ad
- Change Position to "Header"
- Save

#### Issue 4: Wrong Ad Type
**Symptom**: Ad type is not "Custom HTML/Code"
**Fix**:
- Edit the ad
- Change Ad Type to "Custom HTML/Code"
- Paste code in "Ad Code" field
- Save

#### Issue 5: Files Not Uploaded
**Symptom**: Changes not showing
**Fix**:
- Upload `app.py` and `templates/base.html` to PythonAnywhere
- Reload web app in PythonAnywhere Web tab
- Clear browser cache (Ctrl+F5)

#### Issue 6: JavaScript Error
**Symptom**: Ad code loads but doesn't display
**Fix**:
- Open browser console (F12)
- Check for JavaScript errors
- Verify AdJera script URL is accessible
- Check if ad blocker is blocking the ad

### 5. **Step-by-Step: Re-add Ad Correctly**

1. **Delete existing ad** (if any issues)
   - Go to `/admin/ads`
   - Click delete (trash icon) on the problematic ad

2. **Add new ad**
   - Click "Add New Ad"
   - Fill in:
     - **Name**: "AdJera Header Ad"
     - **Ad Type**: Select "Custom HTML/Code"
     - **Position**: Select "Header"
     - **Ad Code**: Paste this EXACTLY:
       ```html
       <script>
         atOptions = {
           'key' : 'ceb71904a5775d87fb9176eaaa442ed5',
           'format' : 'iframe',
           'height' : 250,
           'width' : 300,
           'params' : {}
         };
       </script>
       <script src="https://www.highperformanceformat.com/ceb71904a5775d87fb9176eaaa442ed5/invoke.js"></script>
       ```
     - **Active**: ✅ Check the box
   - Click "Add Ad"

3. **Verify**
   - Visit your homepage
   - Ad should appear at the very top (above header navigation)
   - If not, check browser console for errors

### 6. **Test Different Positions**

If header doesn't work, try:
- **Sidebar** - Right side of homepage
- **Hero** - Homepage sidebar (top right)
- **Inline** - Between content sections

### 7. **Browser Testing**

- Try different browsers (Chrome, Firefox, Edge)
- Disable ad blockers temporarily
- Try incognito/private mode
- Clear browser cache

### 8. **Check PythonAnywhere Logs**

1. Go to PythonAnywhere Dashboard
2. Click "Web" tab
3. Click "Error log" link
4. Look for any errors related to ads or database

### 9. **Verify Database**

If ads still don't show:
1. Go to `/admin/ads/debug` (after uploading updated app.py)
2. Check if:
   - `header_ads_count` > 0
   - `has_code` is `true` for your ad
   - `active` is `true`

### 10. **Manual Test**

Temporarily add this to `base.html` to test:
```html
<!-- Temporary test -->
<div style="background: yellow; padding: 10px; text-align: center;">
  TEST: Header ads count: {{ header_ads|length }}
  {% if header_ads %}
    Found {{ header_ads|length }} header ad(s)
  {% else %}
    No header ads found
  {% endif %}
</div>
```

---

## Still Not Working?

1. **Check the debug route**: `/admin/ads/debug`
2. **Verify files uploaded**: Make sure `app.py` and `templates/base.html` are uploaded
3. **Reload web app**: PythonAnywhere Web tab → Reload button
4. **Check browser console**: F12 → Console tab for errors
5. **Verify ad is active**: Admin panel → Manage Ads → Check status

---

## Expected Result

When working correctly:
- Ad appears at the very top of the page (above header navigation)
- Ad is centered horizontally
- Ad displays the AdJera iframe (300x250)
- Ad appears on ALL pages (homepage, football, news, etc.)

---

Good luck! 🚀



