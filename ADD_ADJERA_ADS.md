# 🎯 How to Add AdJera Ads to Your Site

## ✅ Your Site Already Supports This!

Your ad system is already set up to handle AdJera ads. Just follow these simple steps:

---

## 📝 Step-by-Step Instructions

### 1. **Log into Admin Panel**
   - Go to: `https://helpertesh.pythonanywhere.com/admin`
   - Log in with your admin credentials

### 2. **Go to Ads Management**
   - Click on **"Manage Ads"** or go to: `/admin/ads`
   - Click **"Add New Ad"** button

### 3. **Fill in the Form**

   **Ad Name:**
   ```
   AdJera Sidebar Ad
   ```
   (or any name you prefer)

   **Ad Type:**
   - Select: **"Custom HTML/Code"**

   **Position:**
   - Choose where you want the ad to appear:
     - **Sidebar** - Right side of homepage
     - **Hero** - Homepage sidebar (top)
     - **Inline** - Between content
     - **Bottom** - Bottom of pages
     - **Header** - Top of page
     - **Footer** - Bottom of page

   **Ad Code:**
   - Paste this code:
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

   **Active:**
   - ✅ Check the box (to make it visible)

### 4. **Click "Add Ad"**

That's it! The ad will now appear on your site in the position you selected.

---

## 🎨 Recommended Positions

### **Best for AdJera (300x250 size):**
1. **Sidebar** - Perfect size for sidebar ads
2. **Hero** - Homepage sidebar (top right)
3. **Inline** - Between content sections

### **Multiple Ads:**
You can add the same AdJera code to multiple positions by creating separate ad entries with different positions.

---

## 📊 Ad Sizes Reference

Your AdJera ad is: **300x250 pixels** (width x height)

This works well for:
- ✅ Sidebar positions
- ✅ Inline content
- ✅ Hero sidebar

---

## 🔧 Troubleshooting

### Ad Not Showing?
1. Check that **"Active"** is checked
2. Make sure you selected the correct **Position**
3. Clear your browser cache
4. Check browser console for JavaScript errors

### Want to Edit the Ad?
- Go to `/admin/ads`
- Click the edit icon (pencil) next to your ad
- Make changes and save

### Want to Remove the Ad?
- Go to `/admin/ads`
- Click the delete icon (trash) next to your ad
- Or uncheck "Active" to hide it temporarily

---

## 💡 Pro Tips

1. **Test Different Positions**: Try the ad in different positions to see which performs best
2. **Multiple Placements**: You can add the same ad code to multiple positions
3. **Monitor Performance**: Check your AdJera dashboard to see which positions get the most clicks
4. **Don't Overdo It**: Too many ads can hurt user experience. 2-3 ads per page is usually good.

---

## ✅ Quick Checklist

- [ ] Logged into admin panel
- [ ] Went to "Manage Ads" → "Add New Ad"
- [ ] Selected "Custom HTML/Code" as ad type
- [ ] Chose a position (Sidebar recommended)
- [ ] Pasted the AdJera code
- [ ] Checked "Active" box
- [ ] Clicked "Add Ad"
- [ ] Verified ad appears on site

---

That's it! Your AdJera ads are now live! 🎉



