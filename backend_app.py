"""
Tomato Disease Prediction System - Complete Backend
Features: Auth, Roles (Farmer/Agri_Officer/Admin), MySQL, Predictions, Admin Dashboard, OTP, Email
"""

import sys, io
# Fix Windows console encoding so emoji/unicode in print() doesn't crash
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import json, os, io, base64, hashlib, secrets
from datetime import datetime, timedelta
import mysql.connector
from mysql.connector import Error

import smtplib
import string
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load .env file (SMTP_USER, SMTP_PASSWORD, etc.)
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("[OK] .env file loaded")
except ImportError:
    print("[WARN] python-dotenv not installed. Run: pip install python-dotenv")
except Exception as e:
    print(f"[WARN] Could not load .env: {e}")

app = Flask(__name__)
CORS(app)

# ─── Rwanda Administrative Locations ─────────────────────────────
RWANDA_LOCATIONS = {
    "provinces": [
        "Kigali City", "Northern Province", "Southern Province",
        "Eastern Province", "Western Province"
    ],
    "districts": {
        "Kigali City":        ["Gasabo", "Kicukiro", "Nyarugenge"],
        "Northern Province":  ["Burera", "Gakenke", "Gicumbi", "Musanze", "Rulindo"],
        "Southern Province":  ["Gisagara", "Huye", "Kamonyi", "Muhanga", "Nyamagabe", "Nyanza", "Nyaruguru", "Ruhango"],
        "Eastern Province":   ["Bugesera", "Gatsibo", "Kayonza", "Kirehe", "Ngoma", "Nyagatare", "Rwamagana"],
        "Western Province":   ["Karongi", "Ngororero", "Nyabihu", "Nyamasheke", "Rubavu", "Rusizi", "Rutsiro"]
    },
    "hierarchy": {
        "Huye": {
            "Gishamvu": {
                "Gishamvu": ["Cyabatanzi", "Gishamvu", "Kabacuzi", "Kabingo", "Kabuye", "Karama", "Kivumu", "Mushubi", "Nyagasozi", "Nyakabingo"],
                "Kabuye":   ["Gasharu", "Huye", "Kabugondo", "Kabuye", "Kageshi", "Nyabisindu", "Rugogwe", "Rwoga"],
                "Karehe":   ["Gakindo", "Karehe", "Kinazi", "Murama", "Rwintare", "Rwirabure"],
                "Kibirizi": ["Gitifu", "Karambi", "Kibirizi", "Mbirizi", "Muduha", "Munanira", "Runyinya"],
                "Kigembe":  ["Akagera", "Kigembe", "Murama", "Muvumba", "Nyagasozi"]
            },
            "Huye": {
                "Butare":   ["Cyarwa Cyimana", "Cyarwa Sumo", "Matyazo", "Ngoma", "Rwasave", "Save"],
                "Matyazo":  ["Gahombo", "Karama", "Matyazo", "Nyaruteja", "Rubona"],
                "Ngoma":    ["Butare", "Giheta", "Kabutare", "Ngoma", "Ruhande"],
                "Taba":     ["Karubanda", "Rango", "Taba", "Tumba", "Uwimpundu"]
            },
            "Karama": {
                "Biryogo":  ["Biryogo", "Gatare", "Karama", "Nyabirama", "Ruhanga"],
                "Karama":   ["Giheta", "Karama", "Murama", "Nyagahinga", "Runyinya"],
                "Mbazi":    ["Cyayi", "Mbazi", "Munanira", "Rugendabari", "Taba"],
                "Ruhite":   ["Cyayi", "Gitwa", "Ruhite", "Rushebeya", "Rwoga"]
            },
            "Kigoma": {
                "Kajevuba":   ["Gikundiro", "Kajevuba", "Karama", "Murama", "Nyagasozi"],
                "Kigoma":     ["Gasharu", "Kigoma", "Kirehe", "Mugombwa", "Runyinya"],
                "Mubumbano": ["Cyabajwa", "Gishinwa", "Mubumbano", "Nyabikingi", "Rwinkwavu"],
                "Nyarurama": ["Cyarwa", "Munanira", "Nyarurama", "Rwoga", "Taba"]
            },
            "Kinazi": {
                "Cyaruzinge": ["Cyaruzinge", "Giheta", "Murama", "Runyinya", "Rwoga"],
                "Kinazi":     ["Gasharu", "Kinazi", "Murambo", "Nyabisindu", "Ruhororo"],
                "Ruhororo":   ["Kibingo", "Murama", "Ruhororo", "Rwimpundu", "Taba"],
                "Rwinkwavu": ["Cyayi", "Gishinwa", "Kabuye", "Rwinkwavu", "Ryaruharo"]
            },
            "Maraba": {
                "Cyeru":   ["Cyeru", "Gasharu", "Karama", "Murambo", "Runyinya"],
                "Maraba":  ["Gahombo", "Karama", "Maraba", "Mugina", "Nyagasozi"],
                "Rango":   ["Giheta", "Karambi", "Rango", "Rwoga", "Taba"],
                "Rusave":  ["Cyayi", "Gitwa", "Murama", "Rusave", "Rusebeya"]
            },
            "Mbazi": {
                "Mbazi":   ["Cyarwa", "Kabuye", "Mbazi", "Munanira", "Nyabirama"],
                "Ndago":   ["Gasharu", "Kibingo", "Ndago", "Runyinya", "Taba"],
                "Ngara":   ["Cyabajwa", "Gikindo", "Ngara", "Rwoga", "Ryaruharo"],
                "Ruheru":  ["Giheta", "Karama", "Ruheru", "Ruhororo", "Rwintare"]
            },
            "Mukura": {
                "Cyunuzi":    ["Cyunuzi", "Gasharu", "Kabuye", "Murambo", "Runyinya"],
                "Mukura":     ["Karama", "Mugina", "Mukura", "Nyagasozi", "Rwoga"],
                "Nyagahinga": ["Cyarwa", "Nyagahinga", "Runyinya", "Rwintare", "Taba"],
                "Ruhinga":    ["Giheta", "Murama", "Ruhinga", "Rusebeya", "Ryaruharo"]
            },
            "Ngoma": {
                "Gitwa":   ["Cyabajwa", "Gitwa", "Karama", "Murama", "Nyabisindu"],
                "Karama":  ["Gasharu", "Karama", "Mugina", "Runyinya", "Rwoga"],
                "Ngoma":   ["Cyarwa", "Giheta", "Ngoma", "Ruhororo", "Taba"],
                "Rwesero": ["Kibingo", "Murambo", "Rwesero", "Ryaruharo", "Uwingabo"]
            },
            "Ruhashya": {
                "Karambi":  ["Cyayi", "Gasharu", "Karambi", "Murama", "Runyinya"],
                "Ruhashya": ["Giheta", "Karama", "Mugina", "Ruhashya", "Rwoga"],
                "Rwintare": ["Cyarwa", "Kibingo", "Ruhororo", "Rwintare", "Taba"],
                "Taba":     ["Gakindo", "Murambo", "Nyabirama", "Taba", "Uwingabo"]
            },
            "Rusatira": {
                "Gako":      ["Cyabajwa", "Gako", "Kabuye", "Munanira", "Runyinya"],
                "Rusatira":  ["Gasharu", "Karama", "Mugina", "Rusatira", "Rwoga"],
                "Rusebeya":  ["Cyarwa", "Giheta", "Ruhororo", "Rusebeya", "Taba"],
                "Rusengeri": ["Kibingo", "Murambo", "Rusengeri", "Ryaruharo", "Uwingabo"]
            },
            "Rwaniro": {
                "Cyabajwa":  ["Cyabajwa", "Gasharu", "Karama", "Murama", "Runyinya"],
                "Gatare":    ["Cyayi", "Gatare", "Giheta", "Mugina", "Rwoga"],
                "Rwaniro":   ["Cyarwa", "Kibingo", "Ruhororo", "Rwaniro", "Taba"],
                "Ryabitamo": ["Gakindo", "Murambo", "Nyabirama", "Ryabitamo", "Uwingabo"]
            },
            "Simbi": {
                "Gatare":   ["Cyabajwa", "Gatare", "Kabuye", "Munanira", "Runyinya"],
                "Karama":   ["Gasharu", "Giheta", "Karama", "Mugina", "Rwoga"],
                "Simbi":    ["Cyarwa", "Kibingo", "Ruhororo", "Simbi", "Taba"],
                "Uwingabo": ["Gakindo", "Murambo", "Nyabirama", "Ryaruharo", "Uwingabo"]
            },
            "Tumba": {
                "Cyarwa":    ["Cyarwa", "Gasharu", "Kabuye", "Murama", "Runyinya"],
                "Karubanda": ["Cyayi", "Giheta", "Karama", "Karubanda", "Rwoga"],
                "Rango":     ["Cyarwa Sumo", "Kibingo", "Murambo", "Rango", "Taba"],
                "Tumba":     ["Gakindo", "Karubanda", "Nyabirama", "Ryaruharo", "Tumba"]
            }
        }
    }
}

# ─── Configuration ───────────────────────────────────────────────
DB_CONFIG = {
    'host':     os.getenv('DB_HOST',     'localhost'),
    'user':     os.getenv('DB_USER',     'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME',     'tomato_db')
}

SMTP_CONFIG = {
    'host':     os.getenv('SMTP_HOST',     'smtp.gmail.com'),
    'port':     int(os.getenv('SMTP_PORT', '587')),
    'user':     os.getenv('SMTP_USER',     ''),
    'password': os.getenv('SMTP_PASSWORD', '')
}

# ─── Database Setup ───────────────────────────────────────────────
def get_db():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    """Create database and tables if they don't exist."""
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.execute(f"USE {DB_CONFIG['database']}")

        # Users table (Updated)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id           INT AUTO_INCREMENT PRIMARY KEY,
                first_name   VARCHAR(100) NOT NULL,
                last_name    VARCHAR(100) NOT NULL,
                nid          VARCHAR(50),
                phone_number VARCHAR(20),
                email        VARCHAR(100) UNIQUE NOT NULL,
                password     VARCHAR(255) NOT NULL,
                role         ENUM('farmer', 'agri_officer', 'admin') DEFAULT 'farmer',
                province     VARCHAR(100),
                district     VARCHAR(100),
                sector       VARCHAR(100),
                cell         VARCHAR(100),
                village      VARCHAR(100),
                needs_password_change BOOLEAN DEFAULT FALSE,
                created_at   DATETIME DEFAULT CURRENT_TIMESTAMP,
                is_active    BOOLEAN DEFAULT TRUE
            )
        """)

        # Add location columns to existing users table (safe migration)
        for col in ['province', 'district', 'sector', 'cell', 'village']:
            try:
                cursor.execute(f'ALTER TABLE users ADD COLUMN {col} VARCHAR(100)')
                conn.commit()
            except Error:
                pass  # Column already exists

        # Add needs_password_change flag
        try:
            cursor.execute('ALTER TABLE users ADD COLUMN needs_password_change BOOLEAN DEFAULT FALSE')
            conn.commit()
        except Error:
            pass

        # Predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                user_id         INT NOT NULL,
                predicted_class VARCHAR(100) NOT NULL,
                confidence      FLOAT NOT NULL,
                is_healthy      BOOLEAN NOT NULL,
                image_name      VARCHAR(255),
                created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Treatments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS treatments (
                id             INT AUTO_INCREMENT PRIMARY KEY,
                disease        VARCHAR(100) UNIQUE NOT NULL,
                description    TEXT,
                treatment      TEXT,
                prevention     TEXT,
                description_rw TEXT,
                treatment_rw   TEXT,
                prevention_rw  TEXT,
                updated_by     INT,
                updated_at     DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (updated_by) REFERENCES users(id) ON DELETE SET NULL
            )
        """)

        # Sessions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id         INT AUTO_INCREMENT PRIMARY KEY,
                user_id    INT NOT NULL,
                token      VARCHAR(255) UNIQUE NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # OTPs table (for forgot password)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS otps (
                id         INT AUTO_INCREMENT PRIMARY KEY,
                email      VARCHAR(100) NOT NULL,
                otp_code   VARCHAR(10) NOT NULL,
                expires_at DATETIME NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # District Reports table (for agricultural officers)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS district_reports (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                officer_id      INT NOT NULL,
                report_title    VARCHAR(255) NOT NULL,
                report_content  TEXT NOT NULL,
                report_period   VARCHAR(100),
                total_farmers   INT DEFAULT 0,
                total_predictions INT DEFAULT 0,
                diseased_cases  INT DEFAULT 0,
                healthy_cases   INT DEFAULT 0,
                status          ENUM('draft', 'submitted') DEFAULT 'submitted',
                submitted_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (officer_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        conn.commit()

        # Insert default admin account
        hashed = hash_password('admin123')
        cursor.execute("""
            INSERT IGNORE INTO users (first_name, last_name, nid, phone_number, email, password, role)
            VALUES ('System', 'Admin', '000', '000', 'admin@gmail.com', %s, 'admin')
        """, (hashed,))

        # Insert default treatment recommendations
        defaults = [
            ('Tomato_Bacterial_spot',
             'Caused by Xanthomonas bacteria. Brown spots with yellow halos on leaves.',
             'Apply copper-based bactericides. Remove infected leaves. Avoid overhead irrigation.',
             'Use certified disease-free seeds. Rotate crops annually.',
             'Iterwa na bagiteri ya Xanthomonas. Amabara yijimye afite inkombe z\'umuhondo ku mababi.',
             'Koresha imiti yica bagiteri ikoze mu muringa. Kuraho amababi arwaye. Irinde kuhira ubishushanya hejuru y\'amababi.',
             'Koresha imbuto zizewe zitagira indwara. Hinduranya ibihingwa buri mwaka.'),
            ('Tomato_Early_blight',
             'Caused by Alternaria solani fungus. Dark concentric rings on lower leaves.',
             'Apply fungicides (chlorothalonil or mancozeb). Remove infected foliage.',
             'Mulch soil. Ensure proper plant spacing for air circulation.',
             'Iterwa n\'agahumyo ka Alternaria solani. Amabara yijimye y\'umuzenguruko ku mababi yo hasi.',
             'Koresha imiti yica uduhumyo (chlorothalonil cyangwa mancozeb). Kuraho amababi yarwaye.',
             'Sasa isaso mu murima. Tanga umwanya uhagije hagati y\'ibihingwa kugira ngo umwuka utambuke neza.'),
            ('Tomato_Late_blight',
             'Caused by Phytophthora infestans. Water-soaked lesions, white mold on leaves.',
             'Apply systemic fungicides immediately. Remove all infected plant parts.',
             'Plant resistant varieties. Avoid wet foliage. Improve drainage.',
             'Iterwa na Phytophthora infestans. Indwara igaragaza amabara yijimye, uruhumbu rwera ku mababi.',
             'Koresha imiti yica uduhumyo mu maguru mashya. Kuraho ibice byose by\'igihingwa byarwaye.',
             'Hinga imbuto zihanganira indwara. Irinde ko amababi atoha. Kora uburyo bwiza bwo kuyobora amazi.'),
            ('Tomato_Leaf_Mold',
             'Caused by Fulvia fulva. Yellow patches on upper leaf, olive mold below.',
             'Improve ventilation. Apply fungicides. Remove heavily infected leaves.',
             'Maintain low humidity. Space plants adequately.',
             'Iterwa n\'agahumyo ka Fulvia fulva. Amabara y\'umuhondo hejuru y\'ikibabi, uruhumbu hasi yacyo.',
             'Ongera uburyo umwuka utambuka. Koresha imiti yica uduhumyo. Kuraho amababi yarwaye cyane.',
             'Irinde ububobere bwinshi. Tanga umwanya uhagije hagati y\'ibihingwa.'),
            ('Tomato_Septoria_leaf_spot',
             'Caused by Septoria lycopersici. Small circular spots with dark borders.',
             'Remove infected leaves. Apply copper fungicides or chlorothalonil.',
             'Avoid working with wet plants. Stake plants to improve airflow.',
             'Iterwa n\'agahumyo ka Septoria lycopersici. Utubara duto tw\'uruziga dufite inkombe zijimye.',
             'Kuraho amababi yarwaye. Koresha imiti yica uduhumyo cyangwa chlorothalonil.',
             'Irinde gukora mu bihingwa bitose. Koresha imambo kugira ngo umwuka utambuke neza.'),
            ('Tomato_healthy',
             'No disease detected. Your tomato plant appears healthy!',
             'No treatment needed.',
             'Continue good agricultural practices. Monitor regularly.',
             'Nta ndwara yagaragaye. Igihingwa cyawe cy\'inyanya kimeze neza!',
             'Nta muti ukenewe.',
             'Komeza ibikorwa byiza by\'ubuhinzi. Bigenzure kenshi.'),
        ]
        for d in defaults:
            cursor.execute("""
                INSERT IGNORE INTO treatments (disease, description, treatment, prevention, description_rw, treatment_rw, prevention_rw)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, d)

        conn.commit()
        cursor.close()
        conn.close()
        print('✅ Database initialized successfully.')
        print('   Default admin: admin@gmail.com / admin123')

    except Error as e:
        print(f'❌ Database error: {e}')


# ─── Auth Helpers ─────────────────────────────────────────────────
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def generate_token() -> str:
    return secrets.token_hex(32)

def generate_random_password(length=8) -> str:
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_otp(length=6) -> str:
    return ''.join(random.choice(string.digits) for _ in range(length))

def send_email(to_email: str, subject: str, message_body: str):
    """Sends an email using SMTP. Falls back to console print if not configured."""
    print(f"\n[{datetime.now()}] 📧 EMAIL DISPATCH")
    print(f"TO: {to_email}\nSUBJECT: {subject}\nBODY:\n{message_body}\n")
    
    if not SMTP_CONFIG['user'] or not SMTP_CONFIG['password']:
        raise Exception("SMTP credentials missing from .env file!")

    try:
        msg = MIMEMultipart()
        msg['From'] = SMTP_CONFIG['user']
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(message_body, 'plain'))

        server = smtplib.SMTP(SMTP_CONFIG['host'], SMTP_CONFIG['port'])
        server.starttls()
        server.login(SMTP_CONFIG['user'], SMTP_CONFIG['password'])
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"❌ Failed to send email via SMTP: {e}")
        raise Exception(f"SMTP Error: {e}")

def get_user_from_token(token: str):
    if not token:
        return None
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT u.* FROM users u
            JOIN sessions s ON s.user_id = u.id
            WHERE s.token = %s AND u.is_active = TRUE
        """, (token,))
        user = cursor.fetchone()
        cursor.close(); conn.close()
        return user
    except:
        return None

def require_auth(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user  = get_user_from_token(token)
        if not user:
            return jsonify({'error': 'Unauthorized'}), 401
        request.current_user = user
        return f(*args, **kwargs)
    return decorated

def require_role(allowed_roles):
    def decorator(f):
        from functools import wraps
        @wraps(f)
        def decorated(*args, **kwargs):
            token = request.headers.get('Authorization', '').replace('Bearer ', '')
            user  = get_user_from_token(token)
            if not user:
                return jsonify({'error': 'Unauthorized'}), 401
            if user['role'] not in allowed_roles:
                return jsonify({'error': f'Access denied. Requires one of: {allowed_roles}'}), 403
            request.current_user = user
            return f(*args, **kwargs)
        return decorated
    return decorator


# ─── Load ML Model ────────────────────────────────────────────────
MODEL_PATH    = os.getenv('MODEL_PATH',    './best_tomato_model.h5')
METADATA_PATH = os.getenv('METADATA_PATH', './model_metadata.json')

model = None
metadata = None

def load_ml_model():
    global model, metadata
    try:
        with open(METADATA_PATH) as f:
            metadata = json.load(f)
        model = tf.keras.models.load_model(MODEL_PATH)
        print(f'✅ ML Model loaded | classes={metadata["num_classes"]}')
    except Exception as e:
        print(f'⚠️  ML Model not loaded: {e}')

load_ml_model()

def preprocess_image(img: Image.Image) -> np.ndarray:
    """
    Preprocess image for model prediction.
    Handles various image formats and ensures consistent preprocessing.
    Applies robust normalization to handle real-world images.
    """
    size = tuple(metadata['img_size']) if metadata else (128, 128)
    
    # Handle EXIF orientation (common in downloaded/phone images)
    try:
        from PIL import ImageOps, ImageEnhance
        img = ImageOps.exif_transpose(img)
    except Exception:
        pass  # If EXIF handling fails, continue with original image
    
    # Convert to RGB (handles RGBA, grayscale, palette mode, etc.)
    if img.mode != 'RGB':
        # If image has alpha channel, composite on white background
        if img.mode == 'RGBA':
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
            img = background
        else:
            img = img.convert('RGB')
    
    # Resize to expected dimensions using high-quality resampling
    img = img.resize(size, Image.Resampling.LANCZOS)
    
    # Convert to numpy array
    arr = np.array(img, dtype=np.float32)
    
    # Simple normalization to [0, 1] range (matches training data)
    arr = arr / 255.0
    
    # Ensure array is in correct shape
    if arr.shape != (size[0], size[1], 3):
        raise ValueError(f"Image preprocessing failed: unexpected shape {arr.shape}")
    
    # Add batch dimension
    return np.expand_dims(arr, axis=0)


# ══════════════════════════════════════════════════════════════════
# AUTH ROUTES
# ══════════════════════════════════════════════════════════════════

@app.route('/api/auth/signup', methods=['POST'])
def signup():
    data = request.json
    first_name = data.get('first_name', '').strip()
    last_name  = data.get('last_name', '').strip()
    nid        = data.get('nid', '').strip()
    phone      = data.get('phone_number', '').strip()
    email      = data.get('email', '').strip().lower()
    province   = data.get('province', '').strip()
    district   = data.get('district', '').strip()
    sector     = data.get('sector', '').strip()
    cell       = data.get('cell', '').strip()
    village    = data.get('village', '').strip()

    if not all([first_name, last_name, nid, phone, email]):
        return jsonify({'error': 'All fields are required'}), 400
    if not email.endswith('@gmail.com'):
        return jsonify({'error': 'Email must be a @gmail.com address'}), 400

    generated_password = generate_random_password()

    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO users (first_name, last_name, nid, phone_number, email, password, role, province, district, sector, cell, village, needs_password_change) '
            'VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)',
            (first_name, last_name, nid, phone, email, hash_password(generated_password), 'farmer',
             province, district, sector, cell, village)
        )
        conn.commit()
        cursor.close(); conn.close()

        subject = "Your TomatoGuard Account Password"
        body = f"""
Hello {first_name},

Your TomatoGuard account has been created successfully.

Your generated password is:

{generated_password}

Please login and change it after first login.

Thank you.
"""
        try:
            send_email(email, subject, body)
        except Exception as email_err:
            return jsonify({'error': f"Account created, but failed to send email: {email_err}"}), 500

        return jsonify({
            'message': 'Account created! Please check your email for the password.'
        }), 201

    except Error as e:
        if 'Duplicate entry' in str(e):
            return jsonify({'error': 'Email already registered'}), 409
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/login', methods=['POST'])
def login():
    data     = request.json
    email    = data.get('email', '').strip().lower()
    password = data.get('password', '')

    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            'SELECT * FROM users WHERE email=%s AND password=%s',
            (email, hash_password(password))
        )
        user = cursor.fetchone()
        
        if not user:
            return jsonify({'error': 'Invalid email or password'}), 401
        if not user['is_active']:
            return jsonify({'error': 'Account disabled by administrator'}), 403

        token = generate_token()
        cursor.execute('INSERT INTO sessions (user_id, token) VALUES (%s, %s)', (user['id'], token))
        conn.commit()
        cursor.close(); conn.close()

        return jsonify({
            'token': token,
            'user': {
                'id':           user['id'],
                'first_name':   user['first_name'],
                'last_name':    user['last_name'],
                'email':        user['email'],
                'role':         user['role'],
                'needs_password_change': bool(user.get('needs_password_change'))
            }
        })
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/logout', methods=['POST'])
@require_auth
def logout():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM sessions WHERE token=%s', (token,))
        conn.commit()
        cursor.close(); conn.close()
        return jsonify({'message': 'Logged out successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/forgot-password', methods=['POST'])
def forgot_password():
    data  = request.json
    email = data.get('email', '').strip().lower()

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT id FROM users WHERE email=%s', (email,))
        user_exists = cursor.fetchone()

        if user_exists:
            import random, string
            otp = ''.join(random.choices(string.digits, k=6))
            expiry = datetime.now() + timedelta(minutes=15)
            cursor.execute('DELETE FROM otps WHERE email=%s', (email,))
            cursor.execute('INSERT INTO otps (email, otp_code, expires_at) VALUES (%s, %s, %s)',
                           (email, otp, expiry))
            conn.commit()
            
            send_email(email, "Password Reset OTP", f"Your password reset OTP is: {otp}\nIt expires in 15 minutes.")
        
        cursor.close(); conn.close()
        return jsonify({'message': 'If that email exists, an OTP has been sent.'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/reset-password', methods=['POST'])
def reset_password():
    data  = request.json
    email = data.get('email', '').strip().lower()
    otp   = data.get('otp', '').strip()
    new_pwd = data.get('new_password', '')

    if not all([email, otp, new_pwd]):
        return jsonify({'error': 'Email, OTP, and new password are required'}), 400

    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT * FROM otps WHERE email=%s AND otp_code=%s', (email, otp))
        record = cursor.fetchone()
        
        if not record:
            return jsonify({'error': 'Invalid OTP'}), 400
            
        if record['expires_at'] < datetime.now():
            return jsonify({'error': 'OTP has expired. Please request a new one.'}), 400

        cursor.execute('UPDATE users SET password=%s WHERE email=%s', (hash_password(new_pwd), email))
        cursor.execute('DELETE FROM otps WHERE email=%s', (email,))
        conn.commit()
        cursor.close(); conn.close()
        
        return jsonify({'message': 'Password has been successfully updated.'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/change-password', methods=['POST'])
@require_auth
def change_password():
    data = request.json
    old_pwd = data.get('old_password', '')
    new_pwd = data.get('new_password', '')

    if not old_pwd or not new_pwd:
        return jsonify({'error': 'Old and new password are required'}), 400

    u = request.current_user
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT password FROM users WHERE id=%s', (u['id'],))
        user_db = cursor.fetchone()
        if user_db['password'] != hash_password(old_pwd):
            return jsonify({'error': 'Incorrect old password'}), 401

        cursor.execute('UPDATE users SET password=%s, needs_password_change=FALSE WHERE id=%s', 
                       (hash_password(new_pwd), u['id']))
        conn.commit()
        cursor.close(); conn.close()
        return jsonify({'message': 'Password changed successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/auth/me', methods=['GET'])
@require_auth
def me():
    u = request.current_user
    return jsonify({
        'id':         u['id'],
        'first_name': u['first_name'],
        'last_name':  u['last_name'],
        'email':      u['email'],
        'role':       u['role'],
        'needs_password_change': bool(u.get('needs_password_change'))
    })


@app.route('/api/user/profile', methods=['GET'])
@require_auth
def user_profile():
    """Get complete user profile with all activities"""
    u = request.current_user
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        
        # Get user details
        user_info = {
            'id': u['id'],
            'first_name': u['first_name'],
            'last_name': u['last_name'],
            'full_name': f"{u['first_name']} {u['last_name']}",
            'email': u['email'],
            'phone_number': u.get('phone_number'),
            'nid': u.get('nid'),
            'role': u['role'],
            'province': u.get('province'),
            'district': u.get('district'),
            'sector': u.get('sector'),
            'cell': u.get('cell'),
            'village': u.get('village'),
            'created_at': u['created_at'].strftime('%Y-%m-%d') if u.get('created_at') else None,
            'is_active': bool(u.get('is_active'))
        }
        
        # Get prediction statistics
        cursor.execute("""
            SELECT 
                COUNT(*) as total_predictions,
                SUM(CASE WHEN is_healthy = TRUE THEN 1 ELSE 0 END) as healthy_count,
                SUM(CASE WHEN is_healthy = FALSE THEN 1 ELSE 0 END) as diseased_count
            FROM predictions WHERE user_id = %s
        """, (u['id'],))
        stats = cursor.fetchone()
        
        # Get recent predictions (last 10)
        cursor.execute("""
            SELECT id, predicted_class, confidence, is_healthy, image_name, created_at
            FROM predictions 
            WHERE user_id = %s 
            ORDER BY created_at DESC 
            LIMIT 10
        """, (u['id'],))
        recent_predictions = cursor.fetchall()
        
        # Format dates
        for pred in recent_predictions:
            if pred.get('created_at'):
                pred['created_at'] = pred['created_at'].strftime('%Y-%m-%d %H:%M:%S')
        
        # Get disease distribution
        cursor.execute("""
            SELECT predicted_class, COUNT(*) as count
            FROM predictions 
            WHERE user_id = %s 
            GROUP BY predicted_class
            ORDER BY count DESC
        """, (u['id'],))
        disease_distribution = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'user': user_info,
            'statistics': {
                'total_predictions': stats['total_predictions'] or 0,
                'healthy_count': stats['healthy_count'] or 0,
                'diseased_count': stats['diseased_count'] or 0
            },
            'recent_predictions': recent_predictions,
            'disease_distribution': disease_distribution
        })
        
    except Error as e:
        return jsonify({'error': str(e)}), 500


# ══════════════════════════════════════════════════════════════════
# PREDICTION ROUTES
# ══════════════════════════════════════════════════════════════════

@app.route('/api/predict', methods=['POST'])
@require_auth
def predict():
    if model is None:
        return jsonify({'error': 'ML model not loaded'}), 500
    try:
        # Parse image from request
        if 'file' in request.files:
            file = request.files['file']
            image_name = file.filename
            
            # Validate file type
            allowed_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}
            file_ext = os.path.splitext(image_name)[1].lower()
            if file_ext not in allowed_extensions:
                return jsonify({'error': f'Invalid file type. Allowed: {", ".join(allowed_extensions)}'}), 400
            
            try:
                img = Image.open(file.stream)
            except Exception as e:
                return jsonify({'error': f'Failed to open image: {str(e)}'}), 400
                
        elif request.is_json and 'image' in request.json:
            try:
                b64 = request.json['image'].split(',')[-1]
                img = Image.open(io.BytesIO(base64.b64decode(b64)))
                image_name = 'uploaded_image.jpg'
            except Exception as e:
                return jsonify({'error': f'Failed to decode base64 image: {str(e)}'}), 400
        else:
            return jsonify({'error': 'No image provided'}), 400

        # Validate image dimensions
        if img.width < 50 or img.height < 50:
            return jsonify({'error': 'Image too small. Please upload a larger image (minimum 50x50 pixels)'}), 400
        
        if img.width > 5000 or img.height > 5000:
            return jsonify({'error': 'Image too large. Please upload a smaller image (maximum 5000x5000 pixels)'}), 400

        # ADDITIONAL CHECK: Verify image has green content (leaves are green)
        # This helps reject non-plant images like documents, people, QR codes, etc.
        img_array = np.array(img.convert('RGB'))
        
        # Calculate average color channels
        avg_red = np.mean(img_array[:, :, 0])
        avg_green = np.mean(img_array[:, :, 1])
        avg_blue = np.mean(img_array[:, :, 2])
        
        # Check if image has significant green content (typical for leaves)
        # For plant images, green should be dominant
        green_dominance = avg_green - max(avg_red, avg_blue)
        
        # Also check if image has enough color variation (not grayscale/BW)
        color_std = np.std([avg_red, avg_green, avg_blue])
        
        # Calculate percentage of green pixels (leaf-like green)
        # A pixel is "leaf green" if green is dominant AND in the right range
        # Typical leaf green: RGB(50-150, 100-200, 50-120)
        leaf_green_mask = (
            (img_array[:, :, 1] > img_array[:, :, 0] + 15) &  # Green > Red
            (img_array[:, :, 1] > img_array[:, :, 2] + 15) &  # Green > Blue
            (img_array[:, :, 1] > 60) &  # Green channel not too dark
            (img_array[:, :, 1] < 220) &  # Green channel not too bright
            (img_array[:, :, 0] < 180) &  # Red not too high (avoid yellow/bright)
            (img_array[:, :, 2] < 180)    # Blue not too high (avoid cyan/bright)
        )
        leaf_green_percentage = (np.sum(leaf_green_mask) / (img_array.shape[0] * img_array.shape[1])) * 100
        
        # Calculate image brightness (to detect overexposed/underexposed)
        avg_brightness = np.mean(img_array)
        
        # Reject if:
        # 1. Image lacks green dominance AND has low color variation (grayscale/BW)
        # 2. OR very low percentage of leaf-green pixels
        # 3. OR image is too bright/dark (overexposed/underexposed)
        if (green_dominance < -10 and color_std < 15):
            return jsonify({
                'error': '🍅 This does not appear to be a plant image!',
                'message': 'The image appears to be grayscale or lacks plant-like colors.',
                'suggestion': 'Take a photo of a green tomato leaf with good lighting.'
            }), 400
        
        if leaf_green_percentage < 15:
            return jsonify({
                'error': '🍅 This does not appear to be a tomato leaf!',
                'message': f'Insufficient leaf-like green content ({leaf_green_percentage:.1f}%). Please upload a close-up photo of a tomato leaf.',
                'suggestion': 'Take a close-up photo focusing on the tomato leaf, not the background.'
            }), 400
        
        if avg_brightness < 30 or avg_brightness > 225:
            return jsonify({
                'error': '📸 Image quality issue!',
                'message': 'Image is too dark or too bright. Please retake with better lighting.',
                'suggestion': 'Use natural daylight or good indoor lighting.'
            }), 400

        # Preprocess and predict
        try:
            tensor = preprocess_image(img)
        except Exception as e:
            return jsonify({'error': f'Image preprocessing failed: {str(e)}'}), 400
            
        probs  = model.predict(tensor, verbose=0)[0]
        
        # Ensure probabilities are valid and normalized
        if len(probs) == 0:
            return jsonify({'error': 'Model returned invalid predictions'}), 500
        
        # Clip probabilities to valid range and normalize
        probs = np.clip(probs, 0, 1)
        probs = probs / np.sum(probs) if np.sum(probs) > 0 else probs
        
        idx = int(np.argmax(probs))
        
        # Validate index is within bounds
        if metadata and (idx < 0 or idx >= len(metadata['class_names'])):
            return jsonify({'error': 'Model prediction out of range. Please upload a clear tomato leaf image.'}), 400
        
        raw_class_name = metadata['class_names'][idx] if metadata else f"Class_{idx}"
        class_name = raw_class_name.replace("___", "_")
        confidence = float(probs[idx]) * 100
        is_healthy = 'healthy' in class_name.lower()
        
        # STRICT REJECTION: Require high confidence for acceptance
        # Since model has no "Other_Plants" class, we use confidence as a proxy
        
        # Reject if confidence is too low (likely not a tomato)
        if confidence < 65:
            return jsonify({
                'error': '🍅 Please upload a clear tomato leaf image only!',
                'message': f'Low confidence ({confidence:.1f}%). This may not be a tomato plant or the image quality is poor.',
                'suggestion': 'Please upload a clear, close-up photo of a tomato leaf with good lighting.',
                'debug_info': {
                    'predicted_class': class_name,
                    'confidence': round(confidence, 2)
                }
            }), 400
        
        # Additional check: Look at the distribution of probabilities
        # If probabilities are evenly distributed, it's likely not a tomato
        sorted_probs = sorted(probs, reverse=True)
        top1_prob = float(sorted_probs[0])
        top2_prob = float(sorted_probs[1]) if len(sorted_probs) > 1 else 0
        
        # If top prediction is not significantly higher than second, reject
        confidence_gap = (top1_prob - top2_prob) * 100
        if confidence_gap < 20:
            return jsonify({
                'error': '🍅 Unclear prediction - please upload a tomato leaf image!',
                'message': f'The model is uncertain (confidence gap: {confidence_gap:.1f}%). This may not be a tomato plant.',
                'suggestion': 'Please upload a clear photo of a tomato leaf.',
                'debug_info': {
                    'predicted_class': class_name,
                    'confidence': round(confidence, 2),
                    'confidence_gap': round(confidence_gap, 2)
                }
            }), 400

        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM treatments WHERE disease=%s', (class_name,))
        treatment = cursor.fetchone()

        # Fix: convert any datetime fields so JSON serialization works
        if treatment:
            for key, val in treatment.items():
                if isinstance(val, datetime):
                    treatment[key] = val.strftime('%Y-%m-%d %H:%M')

        cursor.execute("""
            INSERT INTO predictions (user_id, predicted_class, confidence, is_healthy, image_name)
            VALUES (%s, %s, %s, %s, %s)
        """, (request.current_user['id'], class_name, confidence, is_healthy, image_name))
        conn.commit()
        cursor.close(); conn.close()

        all_probs = []
        if metadata:
            all_probs = sorted(
                [{'class': metadata['class_names'][i], 'probability': round(float(probs[i]) * 100, 2)}
                 for i in range(len(metadata['class_names']))],
                key=lambda x: x['probability'], reverse=True
            )

        # Prepare response
        response = {
            'predicted_class':   class_name,
            'confidence':        round(confidence, 2),
            'is_healthy':        is_healthy,
            'disease_info':      treatment,
            'all_probabilities': all_probs
        }
        
        # Add warning for low-medium confidence
        if 20 <= confidence < 50:
            response['warning'] = f'Low confidence ({confidence:.1f}%). Consider uploading a clearer image for better accuracy.'
        
        return jsonify(response)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/my-predictions', methods=['GET'])
@require_auth
def my_predictions():
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM predictions
            WHERE user_id=%s ORDER BY created_at DESC LIMIT 20
        """, (request.current_user['id'],))
        rows = cursor.fetchall()
        cursor.close(); conn.close()
        for r in rows:
            if isinstance(r.get('created_at'), datetime):
                r['created_at'] = r['created_at'].strftime('%Y-%m-%d %H:%M')
        return jsonify(rows)
    except Error as e:
        return jsonify({'error': str(e)}), 500


# ══════════════════════════════════════════════════════════════════
# MANAGEMENT ROUTES (ADMIN / AGRI OFFICER)
# ══════════════════════════════════════════════════════════════════

@app.route('/api/officer/users', methods=['GET'])
@require_role(['admin', 'agri_officer'])
def get_users():
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        u = request.current_user
        query = """
            SELECT id, first_name, last_name, email, role, province, district, sector, cell, village,
                   created_at, is_active,
                   (SELECT COUNT(*) FROM predictions WHERE user_id=users.id) as total_predictions
            FROM users 
            WHERE role != 'admin'
        """
        params = []
        if u['role'] == 'agri_officer':
            query += " AND sector = %s"
            params.append(u.get('sector', ''))
            
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, tuple(params))
        rows = cursor.fetchall()
        cursor.close(); conn.close()
        for r in rows:
            if isinstance(r.get('created_at'), datetime):
                r['created_at'] = r['created_at'].strftime('%Y-%m-%d %H:%M')
        return jsonify(rows)
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/users/add', methods=['POST'])
@require_role(['admin'])
def add_user():
    data = request.json
    first_name = data.get('first_name', '').strip()
    last_name  = data.get('last_name', '').strip()
    nid        = data.get('nid', '').strip()
    phone      = data.get('phone_number', '').strip()
    email      = data.get('email', '').strip().lower()
    role       = data.get('role', 'agri_officer')
    province   = data.get('province', '').strip()
    district   = data.get('district', '').strip()
    sector     = data.get('sector', '').strip()
    cell       = data.get('cell', '').strip()
    village    = data.get('village', '').strip()

    if not all([first_name, last_name, nid, phone, email]):
        return jsonify({'error': 'All fields are required'}), 400

    generated_password = generate_random_password()

    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO users (first_name, last_name, nid, phone_number, email, password, role, province, district, sector, cell, village, needs_password_change) '
            'VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)',
            (first_name, last_name, nid, phone, email, hash_password(generated_password), role,
             province, district, sector, cell, village)
        )
        conn.commit()
        cursor.close(); conn.close()

        subject = f"Your TomatoGuard {role.title().replace('_',' ')} Account"
        body = f"Hello {first_name},\n\nAn administrator has created your account. Here is your generated password:\n\n{generated_password}\n\nPlease keep it safe!"
        send_email(email, subject, body)

        return jsonify({'message': f'{role} added successfully. Password sent to email.'}), 201

    except Error as e:
        if 'Duplicate entry' in str(e):
            return jsonify({'error': 'Email already registered'}), 409
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/users/<int:user_id>', methods=['DELETE'])
@require_role(['admin'])
def delete_user(user_id):
    if user_id == request.current_user['id']:
        return jsonify({'error': 'Cannot delete your own account'}), 400
    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM users WHERE id=%s', (user_id,))
        conn.commit()
        cursor.close(); conn.close()
        return jsonify({'message': 'User deleted successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/users/<int:user_id>/toggle', methods=['PUT'])
@require_role(['admin'])
def toggle_user(user_id):
    if user_id == request.current_user['id']:
        return jsonify({'error': 'Cannot toggle your own status'}), 400
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT is_active, role FROM users WHERE id=%s', (user_id,))
        user = cursor.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        new_status = not user['is_active']
        cursor.execute('UPDATE users SET is_active=%s WHERE id=%s', (new_status, user_id))
        conn.commit()
        cursor.close(); conn.close()
        return jsonify({'message': 'User status updated', 'is_active': new_status})
    except Error as e:
        return jsonify({'error': str(e)}), 500

# Farmer-accessible endpoint: read-only treatments for all authenticated users
@app.route('/api/treatments', methods=['GET'])
@require_auth
def get_treatments_public():
    """Get all treatments. Accessible by all authenticated users (farmers, officers, admin)."""
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM treatments ORDER BY disease')
        rows = cursor.fetchall()
        cursor.close(); conn.close()
        for r in rows:
            if isinstance(r.get('updated_at'), datetime):
                r['updated_at'] = r['updated_at'].strftime('%Y-%m-%d %H:%M')
        return jsonify(rows)
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/treatments', methods=['GET'])
@require_role(['admin', 'agri_officer'])
def get_treatments():
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM treatments ORDER BY disease')
        rows = cursor.fetchall()
        cursor.close(); conn.close()
        for r in rows:
            if isinstance(r.get('updated_at'), datetime):
                r['updated_at'] = r['updated_at'].strftime('%Y-%m-%d %H:%M')
        return jsonify(rows)
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/treatments/<int:tid>', methods=['PUT'])
@require_role(['admin', 'agri_officer'])
def update_treatment(tid):
    data = request.json
    try:
        conn   = get_db()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE treatments
            SET description=%s, treatment=%s, prevention=%s,
                description_rw=%s, treatment_rw=%s, prevention_rw=%s,
                updated_by=%s
            WHERE id=%s
        """, (data.get('description'), data.get('treatment'), data.get('prevention'),
              data.get('description_rw'), data.get('treatment_rw'), data.get('prevention_rw'),
              request.current_user['id'], tid))
        conn.commit()
        cursor.close(); conn.close()
        return jsonify({'message': 'Treatment updated successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/stats', methods=['GET'])
@require_role(['admin', 'agri_officer'])
def get_stats():
    try:
        conn   = get_db()
        cursor = conn.cursor(dictionary=True)

        u = request.current_user
        
        user_filter = ""
        pred_filter = ""
        params = []
        if u['role'] == 'agri_officer':
            sector = u.get('sector', '')
            user_filter = " AND sector = %s"
            pred_filter = " JOIN users u ON p.user_id = u.id WHERE u.sector = %s"
            params.append(sector)

        cursor.execute(f'SELECT COUNT(*) as total FROM users WHERE role="farmer"{user_filter}', tuple(params) if params else ())
        total_farmers = cursor.fetchone()['total']

        cursor.execute(f'SELECT COUNT(*) as total FROM predictions p{pred_filter}', tuple(params) if params else ())
        total_predictions = cursor.fetchone()['total']

        where_clause = " AND p.is_healthy=FALSE" if params else " WHERE p.is_healthy=FALSE"
        cursor.execute(f'SELECT COUNT(*) as total FROM predictions p{pred_filter}{where_clause}', tuple(params) if params else ())
        total_diseased = cursor.fetchone()['total']

        cursor.execute(f"""
            SELECT p.predicted_class, COUNT(*) as count
            FROM predictions p{pred_filter}
            GROUP BY p.predicted_class ORDER BY count DESC
        """, tuple(params) if params else ())
        disease_dist = cursor.fetchall()

        date_cond = " AND p.created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)" if params else " WHERE p.created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)"
        cursor.execute(f"""
            SELECT DATE(p.created_at) as date, COUNT(*) as count
            FROM predictions p{pred_filter}{date_cond}
            GROUP BY DATE(p.created_at) ORDER BY date
        """, tuple(params) if params else ())
        weekly = cursor.fetchall()
        for r in weekly:
            if hasattr(r.get('date'), 'strftime'):
                r['date'] = r['date'].strftime('%Y-%m-%d')

        cursor.close(); conn.close()

        return jsonify({
            'total_farmers':     total_farmers,
            'total_predictions': total_predictions,
            'total_diseased':    total_diseased,
            'disease_distribution': disease_dist,
            'weekly_activity':   weekly
        })
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/locations', methods=['GET'])
def get_locations():
    """Public endpoint — returns Rwanda administrative hierarchy."""
    return jsonify(RWANDA_LOCATIONS)


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})


# ══════════════════════════════════════════════════════════════════
# DISTRICT REPORT ROUTES (Agricultural Officer)
# ══════════════════════════════════════════════════════════════════

@app.route('/api/officer/reports', methods=['GET'])
@require_role(['agri_officer', 'admin'])
def get_officer_reports():
    """Get all reports submitted by the officer"""
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        
        u = request.current_user
        
        if u['role'] == 'agri_officer':
            cursor.execute("""
                SELECT * FROM district_reports 
                WHERE officer_id = %s 
                ORDER BY submitted_at DESC
            """, (u['id'],))
        else:  # admin can see all reports
            cursor.execute("""
                SELECT dr.*, u.first_name, u.last_name, u.sector, u.district
                FROM district_reports dr
                JOIN users u ON dr.officer_id = u.id
                ORDER BY dr.submitted_at DESC
            """)
        
        reports = cursor.fetchall()
        
        # Format dates
        for report in reports:
            if report.get('submitted_at'):
                report['submitted_at'] = report['submitted_at'].strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.close()
        conn.close()
        
        return jsonify(reports)
        
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/reports', methods=['POST'])
@require_role(['agri_officer'])
def submit_officer_report():
    """Submit a new district report"""
    try:
        data = request.json
        u = request.current_user
        
        # Validate required fields
        if not data.get('report_title') or not data.get('report_content'):
            return jsonify({'error': 'Report title and content are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        
        # Get statistics for the officer's sector
        sector = u.get('sector', '')
        
        # Count farmers in sector
        cursor.execute("""
            SELECT COUNT(*) as total FROM users 
            WHERE role='farmer' AND sector=%s
        """, (sector,))
        total_farmers = cursor.fetchone()['total']
        
        # Count predictions from farmers in sector
        cursor.execute("""
            SELECT COUNT(*) as total FROM predictions p
            JOIN users u ON p.user_id = u.id
            WHERE u.sector=%s
        """, (sector,))
        total_predictions = cursor.fetchone()['total']
        
        # Count diseased cases
        cursor.execute("""
            SELECT COUNT(*) as total FROM predictions p
            JOIN users u ON p.user_id = u.id
            WHERE u.sector=%s AND p.is_healthy=FALSE
        """, (sector,))
        diseased_cases = cursor.fetchone()['total']
        
        healthy_cases = total_predictions - diseased_cases
        
        # Insert report
        cursor.execute("""
            INSERT INTO district_reports 
            (officer_id, report_title, report_content, report_period, 
             total_farmers, total_predictions, diseased_cases, healthy_cases, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'submitted')
        """, (u['id'], data['report_title'], data['report_content'], 
              data.get('report_period', 'Monthly'), 
              total_farmers, total_predictions, diseased_cases, healthy_cases))
        
        conn.commit()
        report_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Report submitted successfully',
            'report_id': report_id
        }), 201
        
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/officer/reports/<int:report_id>', methods=['DELETE'])
@require_role(['agri_officer', 'admin'])
def delete_officer_report(report_id):
    """Delete a report"""
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        
        u = request.current_user
        
        # Check if report exists and belongs to officer
        if u['role'] == 'agri_officer':
            cursor.execute("""
                SELECT * FROM district_reports 
                WHERE id=%s AND officer_id=%s
            """, (report_id, u['id']))
        else:  # admin can delete any report
            cursor.execute("""
                SELECT * FROM district_reports WHERE id=%s
            """, (report_id,))
        
        report = cursor.fetchone()
        
        if not report:
            return jsonify({'error': 'Report not found or access denied'}), 404
        
        cursor.execute("DELETE FROM district_reports WHERE id=%s", (report_id,))
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'message': 'Report deleted successfully'})
        
    except Error as e:
        return jsonify({'error': str(e)}), 500


# ─── Start ────────────────────────────────────────────────────────
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=False)
