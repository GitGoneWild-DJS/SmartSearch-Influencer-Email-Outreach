# Quick Start Guide

## For First-Time Users

### Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
python setup.py

# Follow the on-screen instructions
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment file
copy .env.example .env  # Windows
# cp .env.example .env  # macOS/Linux

# 5. Initialize database
python create_db.py

# 6. Run the application
python app.py
```

## Accessing the Application

1. Open your browser
2. Navigate to: `http://localhost:5000`
3. Click "Login" button
4. Use credentials from your `.env` file:
   - Username: value of `DEMO_USERNAME`
   - Password: value of `DEMO_PASSWORD`

**Important**: Set these in your `.env` file before running the app!

## Project Structure Quick Reference

```
├── app.py                    # Main Flask application
├── create_db.py             # Database initialization
├── setup.py                 # Automated setup script
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── static/                 # CSS, JS, images
│   ├── css/
│   └── js/
├── templates/              # HTML templates
│   ├── hero.html          # Landing page
│   ├── login.html         # Login page
│   └── index.html         # Dashboard
└── instance/              # SQLite database (auto-generated)
```

## Common Tasks

### Starting the Server
```bash
python app.py
```
Access at: `http://localhost:5000`

### Reinitialize Database
```bash
python create_db.py
```

### Install New Package
```bash
pip install package-name
pip freeze > requirements.txt
```

### Update Dependencies
```bash
pip install -r requirements.txt --upgrade
```

## Development Tips

- Always activate the virtual environment before working
- Keep the `.env` file secure and never commit it to Git
- Use `.env.example` as a template for required environment variables
- Test changes locally before pushing to GitHub
- Update `CHANGELOG.md` when making significant changes

## Troubleshooting

### Port Already in Use
```bash
# The app runs on port 5000 by default
# Kill the process using the port or change the port in app.py
```

### Database Errors
```bash
# Delete the database and recreate it
rm instance/login-database.db  # macOS/Linux
del instance\login-database.db  # Windows
python create_db.py
```

### Virtual Environment Issues
```bash
# Remove and recreate the virtual environment
rm -rf venv  # macOS/Linux
rmdir /s venv  # Windows
python -m venv venv
```

## Production Deployment Checklist

- [ ] Change `SECRET_KEY` in `.env` file
- [ ] Update default login credentials
- [ ] Set `FLASK_ENV=production`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Use a production-grade web server (e.g., Gunicorn)
- [ ] Set up HTTPS
- [ ] Configure proper CORS settings
- [ ] Use a production database (PostgreSQL, MySQL)
- [ ] Implement rate limiting
- [ ] Add CSRF protection
- [ ] Set up proper logging
- [ ] Configure backup strategy

## Getting Help

- 📖 Read the full [README.md](README.md)
- 🐛 Report bugs via [GitHub Issues](https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach/issues)
- 💡 Request features via [GitHub Issues](https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach/issues)
- 🤝 See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines

## Useful Links

- [Demo Video](https://youtu.be/EGEmPvWGKpw)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
