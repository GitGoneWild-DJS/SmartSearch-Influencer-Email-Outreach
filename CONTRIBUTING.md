# Contributing to SmartSearch - Influencer Email Outreach

Thank you for your interest in contributing to SmartSearch! We welcome contributions from the community.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear title and description
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Screenshots (if applicable)
- Your environment details (OS, Python version, etc.)

### Suggesting Enhancements

We love new ideas! Please open an issue with:
- A clear description of the enhancement
- Why this enhancement would be useful
- Any implementation suggestions

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following our code style
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Commit your changes** with a clear commit message
6. **Push to your fork** and submit a pull request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/SmartSearch-Influencer-Email-Outreach.git
cd SmartSearch-Influencer-Email-Outreach

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Initialize database
python create_db.py

# Run the app
python app.py
```

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and small

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters
- Reference issues and pull requests when relevant

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and encourage diverse contributions
- Focus on constructive feedback
- Respect differing viewpoints and experiences

## Questions?

Feel free to open an issue with the label "question" if you have any questions about contributing.

Thank you for contributing! 🎉
