from flask import Flask, render_template, session, flash, request, url_for, jsonify, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from dotenv import load_dotenv
import os
import secrets

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, template_folder='templates')
CORS(app)

# Security: Load configuration from environment variables
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SQLALCHEMY_DATABASE_URI', 'sqlite:///login-database.db')
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', secrets.token_hex(32))
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Security: Disable debug mode in production
if os.getenv('FLASK_ENV') == 'production':
    app.config['DEBUG'] = False

db = SQLAlchemy(app)


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(80), nullable=False)

@app.route('/')
def hero():
    return render_template('hero.html') # this will be hero next

@app.route('/dashboard')
def dashboard():
    return render_template('index.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'GET':
        return render_template("login.html")
    elif request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # TODO: Replace with proper database authentication and password hashing
        # This is a temporary implementation for development only
        demo_username = os.getenv('DEMO_USERNAME', 'admin')
        demo_password = os.getenv('DEMO_PASSWORD', 'admin')
        
        if username == demo_username and password == demo_password:  
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for("dashboard"))
        else:
            flash('Invalid credentials. Please try again.', 'error')
            return redirect(url_for('login'))


if __name__ == '__main__':
    # Security: Only allow debug mode in development
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    # Security: Bind to localhost only in development, unless explicitly configured
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', '5000'))
    
    app.run(host=host, port=port, debug=debug_mode)