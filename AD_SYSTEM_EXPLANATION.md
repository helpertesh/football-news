# Ad Management System - How It Works

## Overview
This system allows you to manage ads and affiliate links through an admin panel. Ads are stored in a database and dynamically displayed on your website.

---

## 1. Database Structure (The Foundation)

### Ad Model (`app.py`)
```python
class Ad(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)          # Name for admin reference
    ad_type = db.Column(db.String(50), nullable=False)         # 'adsense', 'affiliate', 'banner', 'custom'
    position = db.Column(db.String(50), nullable=False)       # 'hero', 'sidebar', 'inline', 'bottom', etc.
    ad_code = db.Column(db.Text, nullable=True)                # HTML/JavaScript code (for AdSense)
    affiliate_url = db.Column(db.String(500), nullable=True)   # Link URL (for affiliate links)
    affiliate_text = db.Column(db.String(200), nullable=True)  # Display text (for affiliate links)
    image_url = db.Column(db.String(500), nullable=True)      # Banner image URL
    active = db.Column(db.Boolean, default=True)               # Show/hide ad
    date = db.Column(db.DateTime, default=datetime.utcnow)    # When created
```

**Concept**: Think of this like a filing cabinet. Each ad is a file with:
- **name**: Label on the file (e.g., "Bet365 Sidebar Ad")
- **ad_type**: What kind of ad it is (AdSense code, affiliate link, banner image)
- **position**: Where it should appear on the website
- **active**: Whether it's currently being shown

---

## 2. How Ads Are Stored (Admin Panel)

### Step-by-Step Process:

1. **Admin clicks "Add New Ad"** → Goes to `/admin/ads/add`

2. **Form Submission** (`add_ad()` function):
   ```python
   ad = Ad(
       name=request.form['name'],              # User enters: "Bet365 Promo"
       ad_type=request.form['ad_type'],        # User selects: "affiliate"
       position=request.form['position'],      # User selects: "sidebar"
       affiliate_url=request.form['affiliate_url'],  # User enters: "https://bet365.com/ref=123"
       affiliate_text=request.form['affiliate_text'], # User enters: "Get 100% Bonus"
       active=True
   )
   db.session.add(ad)    # Add to database
   db.session.commit()   # Save permanently
   ```

3. **Result**: Ad is now stored in the database and can be displayed

---

## 3. How Ads Are Retrieved (Display Logic)

### Getting Ads by Position:
```python
def get_ads_by_position(position, active_only=True):
    query = Ad.query.filter_by(position=position)  # Find ads in this position
    if active_only:
        query = query.filter_by(active=True)       # Only show active ads
    return query.order_by(Ad.date.desc()).all()    # Return newest first
```

**Concept**: Like asking "Give me all sidebar ads that are currently active"

### In the Homepage Route:
```python
@app.route('/')
def index():
    # Get ads for different positions
    hero_ads = Ad.get_ads_by_position('hero')      # Ads for homepage sidebar
    sidebar_ads = Ad.get_ads_by_position('sidebar') # Sidebar ads
    inline_ads = Ad.get_ads_by_position('inline')   # Between content
    bottom_ads = Ad.get_ads_by_position('bottom')  # Bottom of page
    
    # Pass to template
    return render_template('index.html', 
                         hero_ads=hero_ads,
                         sidebar_ads=sidebar_ads,
                         ...)
```

---

## 4. How Ads Are Displayed (Frontend)

### Template Logic (`templates/index.html`):

```jinja2
{% if hero_ads %}
    {% for ad in hero_ads[:1] %}  {# Show only first ad #}
        {% if ad.ad_type == 'adsense' %}
            {# Google AdSense: Just display the code #}
            {{ ad.ad_code|safe }}
            
        {% elif ad.ad_type == 'affiliate' %}
            {# Affiliate Link: Create clickable link #}
            <a href="{{ ad.affiliate_url }}" target="_blank" rel="nofollow">
                {% if ad.image_url %}
                    <img src="{{ ad.image_url }}" alt="{{ ad.name }}">
                {% endif %}
                {{ ad.affiliate_text }}
            </a>
            
        {% elif ad.ad_type == 'banner' %}
            {# Banner Ad: Show image with optional link #}
            <a href="{{ ad.affiliate_url }}">
                <img src="{{ ad.image_url }}" alt="{{ ad.name }}">
            </a>
        {% endif %}
    {% endfor %}
{% else %}
    {# No ads: Show placeholder #}
    <div>Ad space available</div>
{% endif %}
```

**Concept**: 
- Check if ads exist for this position
- If yes, show the first active ad
- Display it based on its type (AdSense code, affiliate link, or banner)
- If no ads, show placeholder

---

## 5. Ad Types Explained

### Type 1: Google AdSense (`ad_type = 'adsense'`)
- **Stored**: HTML/JavaScript code in `ad_code` field
- **Display**: Rendered directly (using `|safe` filter to allow HTML)
- **Example**: 
  ```html
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"></script>
  <ins class="adsbygoogle" ...></ins>
  ```

### Type 2: Affiliate Link (`ad_type = 'affiliate'`)
- **Stored**: 
  - `affiliate_url`: The link (e.g., "https://bet365.com/ref=123")
  - `affiliate_text`: Display text (e.g., "Get 100% Bonus")
  - `image_url`: Optional banner image
- **Display**: Creates an `<a>` tag with the link
- **Why `rel="nofollow"`**: Tells search engines not to follow the link (SEO best practice)

### Type 3: Banner Ad (`ad_type = 'banner'`)
- **Stored**: 
  - `image_url`: Banner image location
  - `affiliate_url`: Optional link (if clicked)
- **Display**: Shows image, optionally wrapped in a link

### Type 4: Custom Code (`ad_type = 'custom'`)
- **Stored**: Any HTML/JavaScript in `ad_code`
- **Display**: Rendered directly (for custom ad networks)

---

## 6. The Complete Flow

```
┌─────────────────┐
│  Admin Panel    │
│  Add New Ad     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Form Submit    │
│  (POST request) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Create Ad      │
│  Object         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Save to        │
│  Database       │
│  (SQLite)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  User Visits    │
│  Homepage       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Flask Route    │
│  Queries DB     │
│  Gets Ads       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Template       │
│  Renders Ads    │
│  Based on Type  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  User Sees      │
│  Ad on Page     │
└─────────────────┘
```

---

## 7. Key Concepts

### Database Query
```python
Ad.query.filter_by(position='sidebar').filter_by(active=True).all()
```
- **`Ad.query`**: Start with all ads
- **`.filter_by(position='sidebar')`**: Only sidebar ads
- **`.filter_by(active=True)`**: Only active ones
- **`.all()`**: Get all matching results

### Template Rendering
```jinja2
{{ ad.ad_code|safe }}
```
- **`ad.ad_code`**: The stored code
- **`|safe`**: Jinja2 filter that allows HTML (prevents escaping)

### Position System
- Each ad has a `position` field
- Templates check for ads in specific positions
- Multiple ads can exist per position, but only first active one shows

---

## 8. Benefits of This System

1. **No Code Changes**: Add/remove ads without editing templates
2. **Easy Management**: Admin panel for non-technical users
3. **Flexible**: Supports multiple ad types
4. **Organized**: Ads organized by position
5. **Toggle On/Off**: Enable/disable without deleting

---

## 9. Example Use Cases

### Use Case 1: Google AdSense
1. Admin adds ad: Type="adsense", Position="sidebar"
2. Pastes AdSense code in `ad_code` field
3. Saves
4. Ad appears in sidebar automatically

### Use Case 2: Bet365 Affiliate
1. Admin adds ad: Type="affiliate", Position="bottom"
2. Enters: URL="https://bet365.com/ref=123", Text="Get Bonus"
3. Uploads banner image
4. Saves
5. Clickable banner appears at bottom of page

### Use Case 3: Disable Ad Temporarily
1. Admin goes to "Manage Ads"
2. Clicks edit on an ad
3. Unchecks "Active" checkbox
4. Saves
5. Ad disappears from site (but stays in database)

---

## 10. Technical Details

### Why `|safe` Filter?
- Jinja2 escapes HTML by default (security)
- AdSense code contains HTML/JavaScript
- `|safe` tells Jinja2: "This is trusted HTML, render it"

### Why `rel="nofollow"`?
- SEO best practice for affiliate links
- Tells search engines: "Don't pass link juice to this site"
- Prevents penalties for paid/affiliate links

### Why `target="_blank"`?
- Opens affiliate links in new tab
- Keeps user on your site
- Better user experience

---

## Summary

**The system works like a smart billboard:**
1. You add ads to a database (like putting posters in a storage room)
2. You assign them positions (like choosing where to hang them)
3. The website automatically displays them (like the billboard showing the right poster)
4. You can turn them on/off without removing them (like flipping a switch)

This makes monetization easy and flexible!

