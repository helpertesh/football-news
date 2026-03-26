# WSGI Configuration File for PythonAnywhere
# This file tells PythonAnywhere how to run your Flask app

import sys
import os

# IMPORTANT: Replace 'yourusername' with your actual PythonAnywhere username!
# You can find your username in the top-right corner of PythonAnywhere dashboard
username = 'yourusername'  # CHANGE THIS!

# Add your project directory to Python path
project_path = f'/home/{username}/footballnews'
if project_path not in sys.path:
    sys.path.insert(0, project_path)

# Change to project directory (important for relative paths)
os.chdir(project_path)

# Import the Flask app
# The 'app' variable from app.py becomes 'application' for WSGI
from app import app as application

# Optional: Set environment variables
# os.environ['FLASK_ENV'] = 'production'

# That's it! PythonAnywhere will use 'application' to serve your site

