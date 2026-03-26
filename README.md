# Foot5Star & News Hub - Flask Backend

A Flask-based backend for a football and trending news website with SQLite database.

## Features

- **Posts Management**: Create, read, update, and delete posts for:
  - Football news
  - Match predictions
  - Kenya trending news
- **Quiz/Poll System**: Interactive polls and quizzes with voting
- **Admin Dashboard**: Full CRUD operations for content management
- **Responsive Design**: Modern UI with Tailwind CSS

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Access the application:**
   - Homepage: http://localhost:5000
   - Admin: http://localhost:5000/admin

## Routes

- `/` - Homepage (top 3 football + top 3 news posts)
- `/football` - All football posts
- `/predictions` - Today's match predictions
- `/news` - Kenya trending news posts
- `/quiz` - Polls and quizzes
- `/admin` - Admin dashboard for CRUD operations

## Database

The application uses SQLite database (`footballnews.db`). The database is automatically created on first run.

## Deployment

### Render

1. Connect your repository to Render
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `gunicorn app:app`
4. Add environment variable `PORT` (auto-set by Render)

### Railway

1. Connect your repository to Railway
2. Railway will auto-detect Python and install dependencies
3. Set start command: `gunicorn app:app`
4. The `PORT` environment variable is automatically set

### Environment Variables

- `SECRET_KEY` - Flask secret key (change in production)
- `DATABASE_URL` - Database connection string (optional, defaults to SQLite)
- `PORT` - Server port (auto-set by hosting platforms)

## Admin Features

- Add/Edit/Delete posts
- Add/Edit/Delete quizzes
- View all content in admin dashboard

## License

MIT

