<div align="center">

# SmartSearch - Influencer Email Outreach ✨

### AI-Powered Influencer Discovery and Outreach Platform

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask Version](https://img.shields.io/badge/flask-2.3%2B-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach/graphs/commit-activity)

[Demo Video](https://youtu.be/EGEmPvWGKpw) • [Report Bug](https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach/issues) • [Request Feature](https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach/issues)

</div>

---

## 📖 About

SmartReach AI is an AI-powered influencer outreach platform designed to simplify and automate the process of discovering, analyzing, and contacting influencers across multiple platforms. Built with a modern tech stack and real-world usability in mind, it is ideal for startups, marketers, and growth hackers.

> **🔒 SECURITY NOTICE**: This application contains demo authentication. Before deploying to production, please review [SECURITY.md](SECURITY.md) and implement proper security measures. Never use default credentials in production!

---

## 🚀 Features

- 🔍 **SmartSearch**: Discover influencers by category, platform, region, followers & engagement rate
- 📊 **Influencer Analytics**: View detailed dashboards including audience quality, niche match, and more
- 🤖 **SmartReach AI**: Generate personalized outreach emails/messages using AI
- 🛠️ **Workflow Automation**: Integrated with tools like n8n to trigger campaigns automatically
- 🌐 **Multi-Platform Support**: Works with Instagram, YouTube, LinkedIn, and more
- 🔐 **User Authentication**: Secure login system for managing campaigns

---

## 💻 Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Workflow**: n8n.io
- **AI**: OpenAI API (for personalized message generation)

---

## 📽️ Demo Video

👉 Watch our YouTube demo: [SmartReach Demo](https://youtu.be/EGEmPvWGKpw)

---

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/N1KH1LT0X1N/SmartSearch-Influencer-Email-Outreach.git
cd SmartSearch-Influencer-Email-Outreach
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Configure Environment Variables

**CRITICAL SECURITY STEP**:

```bash
# Copy the example environment file
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux

# Generate a secure SECRET_KEY
python -c "import secrets; print(secrets.token_hex(32))"

# Edit .env file and:
# 1. Replace SECRET_KEY with the generated value
# 2. Change DEMO_USERNAME and DEMO_PASSWORD
# 3. Configure other settings as needed
```

⚠️ **NEVER commit the `.env` file to version control!**

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Initialize Database

```bash
python create_db.py
```

### Step 6: Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

---

## 🎯 Usage

1. **Landing Page**: Visit the homepage to learn about SmartReach AI
2. **Login**: Click the Login button
   - Development: Use credentials from your `.env` file
   - Set `DEMO_USERNAME` and `DEMO_PASSWORD` in your `.env` (see `.env.example`)
   - ⚠️ **Never use default/weak credentials** - see [SECURITY.md](SECURITY.md)
3. **Dashboard**: Access the influencer search and analytics dashboard
4. **Search Influencers**: Use SmartSearch to find influencers based on your criteria
5. **Generate Outreach**: Use AI to create personalized outreach messages

---

## 🔐 Configuration

### Environment Variables

Create a `.env` file in the root directory (never commit this file!):

```env
# Generate this using: python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=your-generated-secure-key-here

# Environment settings
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=127.0.0.1
FLASK_PORT=5000

# Database
SQLALCHEMY_DATABASE_URI=sqlite:///login-database.db

# Demo credentials (CHANGE THESE!)
DEMO_USERNAME=your-username
DEMO_PASSWORD=your-secure-password
```

### Security Configuration

**⚠️ CRITICAL**: Before deploying to production:

1. **Generate a secure SECRET_KEY** (32+ characters)
2. **Change default credentials** in `.env`
3. **Set `FLASK_ENV=production`** and **`FLASK_DEBUG=False`**
4. **Implement proper authentication** (replace demo login)
5. **Enable HTTPS** and configure SSL certificates
6. **Review and follow** [SECURITY.md](SECURITY.md) checklist

**See [SECURITY.md](SECURITY.md) for comprehensive security guidelines.**

---

## 📁 Project Structure

```
SmartSearch-Influencer-Email-Outreach/
├── app.py                 # Main Flask application
├── create_db.py           # Database initialization script
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── instance/             # Database files (auto-generated)
├── static/               # Static assets
│   ├── css/             # Stylesheets
│   └── js/              # JavaScript files
└── templates/            # HTML templates
    ├── hero.html        # Landing page
    ├── login.html       # Login page
    └── index.html       # Dashboard
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**N1KH1LT0X1N**

- GitHub: [@N1KH1LT0X1N](https://github.com/N1KH1LT0X1N)

---

## ⭐ Show your support

Give a ⭐️ if this project helped you!

---

## 📧 Contact

For questions or suggestions, please open an issue or reach out via GitHub.

---

## 🚧 Roadmap

- [ ] Add multi-user support with proper authentication
- [ ] Integrate OpenAI API for automated message generation
- [ ] Add email tracking and analytics
- [ ] Implement campaign management features
- [ ] Add support for more social media platforms
- [ ] Create API documentation
- [ ] Add automated testing suite
