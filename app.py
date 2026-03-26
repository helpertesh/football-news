from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os

# Try to import Flask-Mail, but handle if it's not installed
try:
    from flask_mail import Mail, Message
    MAIL_AVAILABLE = True
except ImportError:
    MAIL_AVAILABLE = False
    print("Warning: Flask-Mail not installed. Email functionality will be disabled.")

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Handle database URL for production (Render/Railway use postgres://)
database_url = os.environ.get('DATABASE_URL', 'sqlite:///footballnews.db')
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)
app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['BACKGROUND_IMAGE'] = os.environ.get('BACKGROUND_IMAGE', '')  # URL or path to background image

# File upload configuration
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'webm', 'ogg', 'mov'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def allowed_video_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_VIDEO_EXTENSIONS

db = SQLAlchemy(app)

# Email configuration (only if Flask-Mail is available)
if MAIL_AVAILABLE:
    app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
    app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', 'True').lower() in ['true', '1', 'yes']
    app.config['MAIL_USE_SSL'] = os.environ.get('MAIL_USE_SSL', 'False').lower() in ['true', '1', 'yes']
    app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME', '')
    app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD', '')
    app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_DEFAULT_SENDER', app.config['MAIL_USERNAME'])
    mail = Mail(app)
else:
    mail = None

# Database Models
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(500))
    category = db.Column(db.String(50), nullable=False)  # 'football', 'predictions', 'news'
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'image_url': self.image_url,
            'category': self.category,
            'date': self.date.strftime('%Y-%m-%d %H:%M:%S')
        }

class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(500), nullable=False)
    option1 = db.Column(db.String(200), nullable=False)
    option2 = db.Column(db.String(200), nullable=False)
    option3 = db.Column(db.String(200), nullable=True)
    option4 = db.Column(db.String(200), nullable=True)
    option1_image = db.Column(db.String(500), nullable=True)  # Image URL for option 1
    option2_image = db.Column(db.String(500), nullable=True)  # Image URL for option 2
    option3_image = db.Column(db.String(500), nullable=True)  # Image URL for option 3
    option4_image = db.Column(db.String(500), nullable=True)  # Image URL for option 4
    votes1 = db.Column(db.Integer, default=0)
    votes2 = db.Column(db.Integer, default=0)
    votes3 = db.Column(db.Integer, default=0)
    votes4 = db.Column(db.Integer, default=0)
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    active = db.Column(db.Boolean, default=True)
    # Many-to-many relationship with Ad
    ads = db.relationship('Ad', secondary='quiz_ads', lazy='subquery',
                         backref=db.backref('quizzes', lazy=True))

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_superuser = db.Column(db.Boolean, default=True)
    date_created = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if password is correct"""
        return check_password_hash(self.password_hash, password)

class Setting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), unique=True, nullable=False)
    value = db.Column(db.Text, nullable=True)
    
    @staticmethod
    def get_setting(key, default=''):
        setting = Setting.query.filter_by(key=key).first()
        return setting.value if setting else default
    
    @staticmethod
    def set_setting(key, value):
        setting = Setting.query.filter_by(key=key).first()
        if setting:
            setting.value = value
        else:
            setting = Setting(key=key, value=value)
            db.session.add(setting)
        db.session.commit()
        return setting

class Ad(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    ad_type = db.Column(db.String(50), nullable=False)  # 'adsense', 'affiliate', 'banner', 'custom'
    position = db.Column(db.String(50), nullable=False)  # 'sidebar', 'header', 'footer', 'inline', 'hero', 'bottom', 'post'
    ad_code = db.Column(db.Text, nullable=True)  # HTML/JavaScript code for ads
    affiliate_url = db.Column(db.String(500), nullable=True)  # URL for affiliate links
    affiliate_text = db.Column(db.String(200), nullable=True)  # Text for affiliate link
    image_url = db.Column(db.String(500), nullable=True)  # Banner image URL
    active = db.Column(db.Boolean, default=True)
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Many-to-many relationship with Post
    posts = db.relationship('Post', secondary='post_ads', backref=db.backref('ads', lazy='dynamic'))
    
    @staticmethod
    def get_ads_by_position(position, active_only=True):
        query = Ad.query.filter_by(position=position)
        if active_only:
            query = query.filter_by(active=True)
        return query.order_by(Ad.date.desc()).all()

# Junction table for Post-Ad many-to-many relationship
post_ads = db.Table('post_ads',
    db.Column('post_id', db.Integer, db.ForeignKey('post.id'), primary_key=True),
    db.Column('ad_id', db.Integer, db.ForeignKey('ad.id'), primary_key=True),
    db.Column('position_in_post', db.String(50), nullable=True),  # 'top', 'middle', 'bottom'
    db.Column('order', db.Integer, default=0)  # Order of ad in post
)

# Junction table for Quiz-Ad many-to-many relationship
quiz_ads = db.Table('quiz_ads',
    db.Column('quiz_id', db.Integer, db.ForeignKey('quiz.id'), primary_key=True),
    db.Column('ad_id', db.Integer, db.ForeignKey('ad.id'), primary_key=True),
    db.Column('position_in_quiz', db.String(50), nullable=True),  # 'top', 'middle', 'bottom'
    db.Column('order', db.Integer, default=0)  # Order of ad in quiz
)

class Subscriber(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    date_subscribed = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    active = db.Column(db.Boolean, default=True)

class PostImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    image_url = db.Column(db.String(500), nullable=False)
    description = db.Column(db.Text, nullable=True)  # Description for this image
    order = db.Column(db.Integer, default=0)  # Order of images in the post
    date_added = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    post = db.relationship('Post', backref='images')

class PostVideo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    video_url = db.Column(db.String(500), nullable=False)  # Can be file path or YouTube/Vimeo URL
    video_type = db.Column(db.String(50), default='file')  # 'file', 'youtube', 'vimeo'
    description = db.Column(db.Text, nullable=True)  # Description for this video
    order = db.Column(db.Integer, default=0)  # Order of videos in the post
    date_added = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    post = db.relationship('Post', backref='videos')

# Initialize database
with app.app_context():
    db.create_all()
    # Create default superuser if no users exist
    if User.query.count() == 0:
        default_user = User(
            username='admin',
            email='admin@footballnews.com',
            is_superuser=True
        )
        default_user.set_password('admin123')  # Change this password!
        db.session.add(default_user)
        db.session.commit()
        print("=" * 50)
        print("DEFAULT SUPERUSER CREATED!")
        print("Username: admin")
        print("Password: admin123")
        print("PLEASE CHANGE THIS PASSWORD IMMEDIATELY!")
        print("=" * 50)

# Helper function to get background image
def get_background_image():
    # First check database settings, then environment variable
    bg_image = Setting.get_setting('background_image', '')
    if not bg_image:
        bg_image = os.environ.get('BACKGROUND_IMAGE', '')
    return bg_image

# Context processor to make header and footer ads available globally
@app.context_processor
def inject_ads():
    """Make header and footer ads available to all templates"""
    try:
        header_ads = Ad.get_ads_by_position('header')
        footer_ads = Ad.get_ads_by_position('footer')
        return dict(header_ads=header_ads, footer_ads=footer_ads)
    except Exception as e:
        # If database error, return empty lists
        print(f"Error loading ads in context processor: {e}")
        return dict(header_ads=[], footer_ads=[])

# Authentication decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access the admin panel.', 'error')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    """Homepage showing top 3 football + top 3 news posts"""
    top_football = Post.query.filter_by(category='football').order_by(Post.date.desc()).limit(3).all()
    top_news = Post.query.filter_by(category='news').order_by(Post.date.desc()).limit(3).all()
    # Get ads for homepage
    hero_ads = Ad.get_ads_by_position('hero')
    sidebar_ads = Ad.get_ads_by_position('sidebar')
    inline_ads = Ad.get_ads_by_position('inline')
    bottom_ads = Ad.get_ads_by_position('bottom')
    return render_template('index.html', top_football=top_football, top_news=top_news, 
                          background_image=get_background_image(), hero_ads=hero_ads, 
                          sidebar_ads=sidebar_ads, inline_ads=inline_ads, bottom_ads=bottom_ads)

@app.route('/football')
def football():
    """Football category posts"""
    posts = Post.query.filter_by(category='football').order_by(Post.date.desc()).all()
    return render_template('category.html', posts=posts, category='Football', category_icon='⚽', background_image=get_background_image())

@app.route('/predictions')
def predictions():
    """Today's match predictions"""
    today = datetime.now().date()
    posts = Post.query.filter_by(category='predictions').filter(
        db.func.date(Post.date) == today
    ).order_by(Post.date.desc()).all()
    
    # If no predictions for today, show recent ones
    if not posts:
        posts = Post.query.filter_by(category='predictions').order_by(Post.date.desc()).limit(10).all()
    
    return render_template('category.html', posts=posts, category="Today's Predictions", category_icon='🎯', background_image=get_background_image())

@app.route('/news')
def news():
    """News Hub posts"""
    posts = Post.query.filter_by(category='news').order_by(Post.date.desc()).all()
    return render_template('category.html', posts=posts, category='News Hub', category_icon='🔥', background_image=get_background_image())

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    """View individual post detail"""
    post = Post.query.get_or_404(post_id)
    # Get related posts from same category
    related_posts = Post.query.filter_by(category=post.category).filter(Post.id != post.id).order_by(Post.date.desc()).limit(4).all()
    # Get ads assigned to this post (active only)
    post_ads = [ad for ad in post.ads if ad.active] if post.ads else []
    return render_template('post_detail.html', post=post, related_posts=related_posts, post_ads=post_ads, background_image=get_background_image())

@app.route('/quiz')
def quiz():
    """Show polls and quizzes"""
    active_quizzes = Quiz.query.filter_by(active=True).order_by(Quiz.date.desc()).all()
    # Get ads for each quiz (active only)
    quizzes_with_ads = []
    for quiz in active_quizzes:
        quiz_ads = [ad for ad in quiz.ads if ad.active] if quiz.ads else []
        quizzes_with_ads.append({'quiz': quiz, 'ads': quiz_ads})
    return render_template('quiz.html', quizzes_with_ads=quizzes_with_ads, background_image=get_background_image())

@app.route('/quiz/vote/<int:quiz_id>/<int:option>', methods=['POST'])
def vote_quiz(quiz_id, option):
    """Vote on a quiz option"""
    quiz = Quiz.query.get_or_404(quiz_id)
    if option == 1:
        quiz.votes1 += 1
    elif option == 2:
        quiz.votes2 += 1
    elif option == 3:
        quiz.votes3 += 1
    elif option == 4:
        quiz.votes4 += 1
    
    db.session.commit()
    return jsonify({
        'votes1': quiz.votes1,
        'votes2': quiz.votes2,
        'votes3': quiz.votes3,
        'votes4': quiz.votes4,
        'total': quiz.votes1 + quiz.votes2 + quiz.votes3 + quiz.votes4
    })

# Static Pages Routes
@app.route('/about')
def about():
    """About page"""
    return render_template('about.html', background_image=get_background_image())

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html', background_image=get_background_image())

@app.route('/privacy')
def privacy():
    """Privacy Policy page"""
    return render_template('privacy.html', background_image=get_background_image())

@app.route('/terms')
def terms():
    """Terms of Service page"""
    return render_template('terms.html', background_image=get_background_image())

@app.route('/subscribe', methods=['POST'])
def subscribe():
    """Handle email subscription"""
    email = request.form.get('email', '').strip().lower()
    
    if not email or '@' not in email:
        flash('Please enter a valid email address.', 'error')
        return redirect(request.referrer or '/')
    
    # Check if email already exists
    existing = Subscriber.query.filter_by(email=email).first()
    if existing:
        if existing.active:
            flash('You are already subscribed!', 'info')
        else:
            existing.active = True
            db.session.commit()
            flash('Welcome back! You have been resubscribed.', 'success')
    else:
        # Create new subscriber
        subscriber = Subscriber(email=email, active=True)
        db.session.add(subscriber)
        db.session.commit()
        flash('Thank you for subscribing! You will receive weekly predictions and news.', 'success')
    
    return redirect(request.referrer or '/')

# Authentication Routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_superuser:
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Login successful!', 'success')
            return redirect(url_for('admin'))
        else:
            flash('Invalid username or password.', 'error')
    
    # If already logged in, redirect to admin
    if 'user_id' in session:
        return redirect(url_for('admin'))
    
    return render_template('admin_login.html', background_image=get_background_image())

@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('admin_login'))

@app.route('/admin/create-user', methods=['GET', 'POST'])
@login_required
def create_user():
    """Create a new admin user"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('create_user'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return redirect(url_for('create_user'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists!', 'error')
            return redirect(url_for('create_user'))
        
        # Create user
        new_user = User(
            username=username,
            email=email,
            is_superuser=True
        )
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        
        flash(f'User {username} created successfully!', 'success')
        return redirect(url_for('admin'))
    
    return render_template('create_user.html', background_image=get_background_image())

@app.route('/admin/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    """Change password for current logged-in user"""
    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        
        # Get current user
        user = User.query.get(session['user_id'])
        
        # Validate current password
        if not user.check_password(current_password):
            flash('Current password is incorrect!', 'error')
            return redirect(url_for('change_password'))
        
        # Validate new password
        if new_password != confirm_password:
            flash('New passwords do not match!', 'error')
            return redirect(url_for('change_password'))
        
        if len(new_password) < 6:
            flash('New password must be at least 6 characters long!', 'error')
            return redirect(url_for('change_password'))
        
        # Update password
        user.set_password(new_password)
        db.session.commit()
        
        flash('Password changed successfully!', 'success')
        return redirect(url_for('admin'))
    
    return render_template('change_password.html', background_image=get_background_image())

# Admin Routes
@app.route('/admin')
def admin():
    """Admin dashboard - redirects to login if not authenticated"""
    if 'user_id' not in session:
        return redirect(url_for('admin_login'))
    
    posts = Post.query.order_by(Post.date.desc()).all()
    quizzes = Quiz.query.order_by(Quiz.date.desc()).all()
    subscriber_count = Subscriber.query.filter_by(active=True).count()
    return render_template('admin.html', posts=posts, quizzes=quizzes, subscriber_count=subscriber_count, background_image=get_background_image())

@app.route('/admin/settings', methods=['GET', 'POST'])
@login_required
def admin_settings():
    """Admin settings page for site configuration"""
    if request.method == 'POST':
        # Check if clearing background
        if request.form.get('clear') == '1':
            Setting.set_setting('background_image', '')
            flash('Background image cleared successfully!', 'success')
            return redirect(url_for('admin_settings'))
        
        # Handle background image upload
        background_url = request.form.get('background_url', '').strip()
        if 'background_file' in request.files:
            file = request.files['background_file']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                background_url = url_for('uploaded_file', filename=filename)
        
        # Save background image setting
        if background_url:
            Setting.set_setting('background_image', background_url)
            flash('Background image updated successfully!', 'success')
        else:
            # Clear background image if empty
            Setting.set_setting('background_image', '')
            flash('Background image cleared.', 'success')
        
        return redirect(url_for('admin_settings'))
    
    current_bg = Setting.get_setting('background_image', '')
    return render_template('admin_settings.html', current_background=current_bg, background_image=get_background_image())

@app.route('/admin/post/add', methods=['GET', 'POST'])
@login_required
def add_post():
    """Add a new post"""
    if request.method == 'POST':
        date_str = request.form.get('date', '')
        if date_str:
            try:
                post_date = datetime.strptime(date_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                post_date = datetime.now()
        else:
            post_date = datetime.now()
        
        # Handle image upload
        image_url = request.form.get('image_url', '')
        if 'image_file' in request.files:
            file = request.files['image_file']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to make filename unique
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                image_url = url_for('uploaded_file', filename=filename)
        
        post = Post(
            title=request.form['title'],
            content=request.form['content'],
            image_url=image_url,
            category=request.form['category'],
            date=post_date
        )
        db.session.add(post)
        db.session.flush()  # Get post.id before committing
        
        # Handle additional images
        additional_images = request.files.getlist('additional_images')
        additional_image_urls = request.form.getlist('additional_image_urls')
        image_descriptions = request.form.getlist('image_descriptions')
        
        for idx, img_file in enumerate(additional_images):
            if img_file and img_file.filename and allowed_file(img_file.filename):
                filename = secure_filename(img_file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                unique_filename = f"{timestamp}{idx}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                img_file.save(filepath)
                img_url = url_for('uploaded_file', filename=unique_filename)
                
                post_image = PostImage(
                    post_id=post.id,
                    image_url=img_url,
                    description=image_descriptions[idx] if idx < len(image_descriptions) else '',
                    order=idx
                )
                db.session.add(post_image)
        
        # Handle image URLs (if no file uploaded)
        for idx, img_url in enumerate(additional_image_urls):
            if img_url and img_url.strip():
                # Check if we already processed this index as a file
                if idx >= len(additional_images) or not (additional_images[idx] and additional_images[idx].filename):
                    post_image = PostImage(
                        post_id=post.id,
                        image_url=img_url.strip(),
                        description=image_descriptions[idx] if idx < len(image_descriptions) else '',
                        order=len(additional_images) + idx
                    )
                    db.session.add(post_image)
        
        # Handle videos
        video_files = request.files.getlist('video_files')
        video_urls = request.form.getlist('video_urls')
        video_descriptions = request.form.getlist('video_descriptions')
        
        for idx, video_file in enumerate(video_files):
            if video_file and video_file.filename:
                if allowed_video_file(video_file.filename):
                    filename = secure_filename(video_file.filename)
                    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                    unique_filename = f"{timestamp}{idx}_{filename}"
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                    video_file.save(filepath)
                    video_url = url_for('uploaded_file', filename=unique_filename)
                    
                    post_video = PostVideo(
                        post_id=post.id,
                        video_url=video_url,
                        video_type='file',
                        description=video_descriptions[idx] if idx < len(video_descriptions) else '',
                        order=idx
                    )
                    db.session.add(post_video)
        
        # Handle video URLs (YouTube/Vimeo)
        for idx, video_url in enumerate(video_urls):
            if video_url and video_url.strip():
                # Check if we already processed this index as a file
                if idx >= len(video_files) or not (video_files[idx] and video_files[idx].filename):
                    # Detect video type
                    video_type = 'youtube' if 'youtube.com' in video_url or 'youtu.be' in video_url else 'vimeo' if 'vimeo.com' in video_url else 'file'
                    
                    post_video = PostVideo(
                        post_id=post.id,
                        video_url=video_url.strip(),
                        video_type=video_type,
                        description=video_descriptions[idx] if idx < len(video_descriptions) else '',
                        order=len(video_files) + idx
                    )
                    db.session.add(post_video)
        
        db.session.commit()
        flash('Post added successfully!', 'success')
        return redirect(url_for('admin'))
    
    default_date = datetime.now().strftime('%Y-%m-%dT%H:%M')
    return render_template('add_post.html', default_date=default_date, background_image=get_background_image())

@app.route('/admin/post/edit/<int:post_id>', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    """Edit an existing post"""
    post = Post.query.get_or_404(post_id)
    if request.method == 'POST':
        post.title = request.form['title']
        post.content = request.form['content']
        
        # Handle image upload
        image_url = request.form.get('image_url', '')
        if 'image_file' in request.files:
            file = request.files['image_file']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to make filename unique
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                image_url = url_for('uploaded_file', filename=filename)
        
        if image_url:
            post.image_url = image_url
        
        post.category = request.form['category']
        date_str = request.form.get('date', '')
        if date_str:
            try:
                post.date = datetime.strptime(date_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                pass  # Keep existing date if parsing fails
        db.session.commit()
        flash('Post updated successfully!', 'success')
        return redirect(url_for('admin'))
    return render_template('edit_post.html', post=post, background_image=get_background_image())

@app.route('/admin/post/delete/<int:post_id>', methods=['POST'])
@login_required
def delete_post(post_id):
    """Delete a post"""
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('Post deleted successfully!', 'success')
    return redirect(url_for('admin'))

@app.route('/admin/quiz/add', methods=['GET', 'POST'])
@login_required
def add_quiz():
    """Add a new quiz"""
    if request.method == 'POST':
        quiz = Quiz(
            question=request.form['question'],
            option1=request.form['option1'],
            option2=request.form['option2'],
            option3=request.form.get('option3', ''),
            option4=request.form.get('option4', ''),
            active=request.form.get('active') == 'on'
        )
        
        # Handle image uploads for each option
        for option_num in [1, 2, 3, 4]:
            image_key = f'option{option_num}_image'
            if image_key in request.files:
                file = request.files[image_key]
                if file and file.filename and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    unique_filename = f"quiz_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{option_num}_{filename}"
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                    file.save(filepath)
                    setattr(quiz, f'option{option_num}_image', f'/uploads/{unique_filename}')
        
        db.session.add(quiz)
        db.session.commit()
        flash('Quiz added successfully!', 'success')
        return redirect(url_for('admin'))
    return render_template('add_quiz.html', background_image=get_background_image())

@app.route('/admin/quiz/edit/<int:quiz_id>', methods=['GET', 'POST'])
@login_required
def edit_quiz(quiz_id):
    """Edit an existing quiz"""
    quiz = Quiz.query.get_or_404(quiz_id)
    if request.method == 'POST':
        quiz.question = request.form['question']
        quiz.option1 = request.form['option1']
        quiz.option2 = request.form['option2']
        quiz.option3 = request.form.get('option3', '')
        quiz.option4 = request.form.get('option4', '')
        quiz.active = request.form.get('active') == 'on'
        
        # Handle image uploads for each option (only update if new file uploaded)
        for option_num in [1, 2, 3, 4]:
            image_key = f'option{option_num}_image'
            if image_key in request.files:
                file = request.files[image_key]
                if file and file.filename and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    unique_filename = f"quiz_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{option_num}_{filename}"
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                    file.save(filepath)
                    setattr(quiz, f'option{option_num}_image', f'/uploads/{unique_filename}')
        
        db.session.commit()
        flash('Quiz updated successfully!', 'success')
        return redirect(url_for('admin'))
    return render_template('edit_quiz.html', quiz=quiz, background_image=get_background_image())

@app.route('/admin/quiz/delete/<int:quiz_id>', methods=['POST'])
@login_required
def delete_quiz(quiz_id):
    """Delete a quiz"""
    quiz = Quiz.query.get_or_404(quiz_id)
    db.session.delete(quiz)
    db.session.commit()
    flash('Quiz deleted successfully!', 'success')
    return redirect(url_for('admin'))

@app.route('/admin/subscribers')
@login_required
def view_subscribers():
    """View all email subscribers"""
    subscribers = Subscriber.query.order_by(Subscriber.date_subscribed.desc()).all()
    active_count = Subscriber.query.filter_by(active=True).count()
    total_count = Subscriber.query.count()
    return render_template('admin_subscribers.html', 
                         subscribers=subscribers, 
                         active_count=active_count,
                         total_count=total_count,
                         background_image=get_background_image())

@app.route('/admin/subscribers/unsubscribe/<int:subscriber_id>', methods=['POST'])
@login_required
def unsubscribe_subscriber(subscriber_id):
    """Unsubscribe a subscriber (set active=False)"""
    subscriber = Subscriber.query.get_or_404(subscriber_id)
    subscriber.active = False
    db.session.commit()
    flash(f'{subscriber.email} has been unsubscribed.', 'success')
    return redirect(url_for('view_subscribers'))

@app.route('/admin/subscribers/resubscribe/<int:subscriber_id>', methods=['POST'])
@login_required
def resubscribe_subscriber(subscriber_id):
    """Resubscribe a subscriber (set active=True)"""
    subscriber = Subscriber.query.get_or_404(subscriber_id)
    subscriber.active = True
    db.session.commit()
    flash(f'{subscriber.email} has been resubscribed.', 'success')
    return redirect(url_for('view_subscribers'))

@app.route('/admin/subscribers/delete/<int:subscriber_id>', methods=['POST'])
@login_required
def delete_subscriber(subscriber_id):
    """Permanently delete a subscriber"""
    subscriber = Subscriber.query.get_or_404(subscriber_id)
    email = subscriber.email
    db.session.delete(subscriber)
    db.session.commit()
    flash(f'{email} has been permanently deleted.', 'success')
    return redirect(url_for('view_subscribers'))

@app.route('/admin/subscribers/export')
@login_required
def export_subscribers():
    """Export active subscribers as CSV"""
    active_subscribers = Subscriber.query.filter_by(active=True).all()
    csv_data = "Email,Date Subscribed\n"
    for sub in active_subscribers:
        csv_data += f"{sub.email},{sub.date_subscribed.strftime('%Y-%m-%d %H:%M:%S')}\n"
    
    from flask import Response
    return Response(
        csv_data,
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=subscribers.csv'}
    )

@app.route('/admin/subscribers/send', methods=['GET', 'POST'])
@login_required
def send_newsletter():
    """Send newsletter email to all active subscribers"""
    if request.method == 'POST':
        subject = request.form.get('subject', '').strip()
        message_body = request.form.get('message', '').strip()
        
        if not subject or not message_body:
            flash('Please fill in both subject and message.', 'error')
            return redirect(url_for('send_newsletter'))
        
        # Get all active subscribers
        active_subscribers = Subscriber.query.filter_by(active=True).all()
        
        if not active_subscribers:
            flash('No active subscribers to send to.', 'error')
            return redirect(url_for('send_newsletter'))
        
        # Check if Flask-Mail is available
        if not MAIL_AVAILABLE or mail is None:
            flash('Flask-Mail is not installed. Please install it: pip install Flask-Mail', 'error')
            return redirect(url_for('send_newsletter'))
        
        # Check if email is configured
        if not app.config.get('MAIL_USERNAME') or not app.config.get('MAIL_PASSWORD'):
            flash('Email is not configured. Please set MAIL_USERNAME and MAIL_PASSWORD environment variables.', 'error')
            return redirect(url_for('send_newsletter'))
        
        try:
            sent_count = 0
            failed_count = 0
            
            for subscriber in active_subscribers:
                try:
                    msg = Message(
                        subject=subject,
                        recipients=[subscriber.email],
                        body=message_body,
                        html=message_body.replace('\n', '<br>')  # Convert newlines to HTML breaks
                    )
                    mail.send(msg)
                    sent_count += 1
                except Exception as e:
                    failed_count += 1
                    print(f"Failed to send to {subscriber.email}: {str(e)}")
            
            if sent_count > 0:
                flash(f'Newsletter sent successfully! {sent_count} emails sent. {failed_count} failed.', 'success')
            else:
                flash(f'Failed to send newsletter. {failed_count} errors occurred.', 'error')
            
        except Exception as e:
            flash(f'Error sending newsletter: {str(e)}', 'error')
        
        return redirect(url_for('view_subscribers'))
    
    # GET request - show form
    active_count = Subscriber.query.filter_by(active=True).count()
    email_configured = bool(MAIL_AVAILABLE and mail and app.config.get('MAIL_USERNAME') and app.config.get('MAIL_PASSWORD'))
    return render_template('send_newsletter.html', 
                         active_count=active_count, 
                         email_configured=email_configured,
                         mail_available=MAIL_AVAILABLE,
                         background_image=get_background_image())

# Admin Ads Routes
@app.route('/admin/ads')
@login_required
def admin_ads():
    """View all ads"""
    ads = Ad.query.order_by(Ad.date.desc()).all()
    return render_template('admin_ads.html', ads=ads, background_image=get_background_image())

@app.route('/admin/ads/add', methods=['GET', 'POST'])
@login_required
def add_ad():
    """Add a new ad"""
    if request.method == 'POST':
        ad = Ad(
            name=request.form['name'],
            ad_type=request.form['ad_type'],
            position=request.form['position'],
            ad_code=request.form.get('ad_code', ''),
            affiliate_url=request.form.get('affiliate_url', ''),
            affiliate_text=request.form.get('affiliate_text', ''),
            image_url=request.form.get('image_url', ''),
            active=request.form.get('active') == 'on'
        )
        db.session.add(ad)
        db.session.commit()
        flash('Ad added successfully!', 'success')
        return redirect(url_for('admin_ads'))
    
    return render_template('add_ad.html', background_image=get_background_image())

@app.route('/admin/ads/edit/<int:ad_id>', methods=['GET', 'POST'])
@login_required
def edit_ad(ad_id):
    """Edit an existing ad"""
    ad = Ad.query.get_or_404(ad_id)
    
    if request.method == 'POST':
        ad.name = request.form['name']
        ad.ad_type = request.form['ad_type']
        ad.position = request.form['position']
        ad.ad_code = request.form.get('ad_code', '')
        ad.affiliate_url = request.form.get('affiliate_url', '')
        ad.affiliate_text = request.form.get('affiliate_text', '')
        ad.image_url = request.form.get('image_url', '')
        ad.active = request.form.get('active') == 'on'
        db.session.commit()
        flash('Ad updated successfully!', 'success')
        return redirect(url_for('admin_ads'))
    
    return render_template('edit_ad.html', ad=ad, background_image=get_background_image())

@app.route('/admin/ads/delete/<int:ad_id>', methods=['POST'])
@login_required
def delete_ad(ad_id):
    """Delete an ad"""
    ad = Ad.query.get_or_404(ad_id)
    db.session.delete(ad)
    db.session.commit()
    flash('Ad deleted successfully!', 'success')
    return redirect(url_for('admin_ads'))

@app.route('/admin/ads/debug')
@login_required
def debug_ads():
    """Debug route to check ads in database"""
    all_ads = Ad.query.all()
    header_ads = Ad.get_ads_by_position('header')
    debug_info = {
        'total_ads': len(all_ads),
        'header_ads_count': len(header_ads),
        'all_ads': [{
            'id': ad.id,
            'name': ad.name,
            'type': ad.ad_type,
            'position': ad.position,
            'active': ad.active,
            'has_code': bool(ad.ad_code),
            'code_length': len(ad.ad_code) if ad.ad_code else 0
        } for ad in all_ads],
        'header_ads': [{
            'id': ad.id,
            'name': ad.name,
            'type': ad.ad_type,
            'active': ad.active,
            'has_code': bool(ad.ad_code),
            'code_preview': ad.ad_code[:100] if ad.ad_code else 'No code'
        } for ad in header_ads]
    }
    return jsonify(debug_info)

# Post-Ad Management Routes
@app.route('/admin/post/<int:post_id>/ads', methods=['GET', 'POST'])
@login_required
def manage_post_ads(post_id):
    """Manage ads for a specific post"""
    post = Post.query.get_or_404(post_id)
    
    if request.method == 'POST':
        # Get selected ad IDs from form
        selected_ad_ids = request.form.getlist('ad_ids')
        
        # Clear existing ads for this post
        post.ads = []
        
        # Add selected ads
        for ad_id in selected_ad_ids:
            ad = Ad.query.get(int(ad_id))
            if ad:
                post.ads.append(ad)
        
        db.session.commit()
        flash('Post ads updated successfully!', 'success')
        return redirect(url_for('manage_post_ads', post_id=post_id))
    
    # Get all active ads
    all_ads = Ad.query.filter_by(active=True).order_by(Ad.name).all()
    # Get currently assigned ad IDs
    assigned_ad_ids = [ad.id for ad in post.ads] if post.ads else []
    
    return render_template('manage_post_ads.html', 
                         post=post, 
                         all_ads=all_ads, 
                         assigned_ad_ids=assigned_ad_ids,
                         background_image=get_background_image())

@app.route('/admin/quiz/<int:quiz_id>/ads', methods=['GET', 'POST'])
@login_required
def manage_quiz_ads(quiz_id):
    """Manage ads for a specific quiz"""
    quiz = Quiz.query.get_or_404(quiz_id)
    
    if request.method == 'POST':
        # Get selected ad IDs from form
        selected_ad_ids = request.form.getlist('ad_ids')
        
        # Clear existing ads for this quiz
        quiz.ads = []
        
        # Add selected ads
        for ad_id in selected_ad_ids:
            ad = Ad.query.get(int(ad_id))
            if ad:
                quiz.ads.append(ad)
        
        db.session.commit()
        flash('Quiz ads updated successfully!', 'success')
        return redirect(url_for('manage_quiz_ads', quiz_id=quiz_id))
    
    # Get all active ads
    all_ads = Ad.query.filter_by(active=True).order_by(Ad.name).all()
    # Get currently assigned ad IDs
    assigned_ad_ids = [ad.id for ad in quiz.ads] if quiz.ads else []
    
    return render_template('manage_quiz_ads.html', 
                         quiz=quiz, 
                         all_ads=all_ads, 
                         assigned_ad_ids=assigned_ad_ids,
                         background_image=get_background_image())

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

