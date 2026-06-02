import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_cors import CORS
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app, supports_credentials=True)  # ✅ Allow frontend to call API

DB_PATH = os.path.join(os.path.dirname(__file__), 'portfolio.db')
ADMIN_USERNAME = 'walter_admin'
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'WalterData2026!')


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS meeting_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            service_type TEXT NOT NULL,
            preferred_date TEXT,
            message TEXT,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)

    return decorated_function


# ================= WEB ROUTES (for testing) =================
@app.route('/')
def index():
    return render_template('index.html', current_year=datetime.now().year)


@app.route('/request-meeting', methods=['POST'])
def request_meeting():
    name = request.form.get('name')
    email = request.form.get('email')
    service = request.form.get('service')
    date = request.form.get('date')
    message = request.form.get('message')

    if not all([name, email, service]):
        flash('Please fill in all required fields.', 'error')
        return redirect(url_for('index'))

    conn = get_db()
    conn.execute('''
        INSERT INTO meeting_requests (name, email, service_type, preferred_date, message)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, email, service, date, message))
    conn.commit()
    conn.close()

    flash('Meeting request sent successfully!', 'success')
    return redirect(url_for('index'))


@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['logged_in'] = True
            flash('Welcome back!', 'success')
            return redirect(url_for('admin'))
        flash('Invalid credentials.', 'error')
    return render_template('admin_login.html')


@app.route('/admin')
@login_required
def admin():
    conn = get_db()
    requests = conn.execute('SELECT * FROM meeting_requests ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('admin.html', requests=requests)


@app.route('/admin/update/<int:id>', methods=['POST'])
@login_required
def update_status(id):
    new_status = request.form.get('status')
    conn = get_db()
    conn.execute('UPDATE meeting_requests SET status = ? WHERE id = ?', (new_status, id))
    conn.commit()
    conn.close()
    flash('Status updated!', 'success')
    return redirect(url_for('admin'))


@app.route('/admin/delete/<int:id>', methods=['POST'])
@login_required
def delete_request(id):
    conn = get_db()
    conn.execute('DELETE FROM meeting_requests WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Request deleted.', 'success')
    return redirect(url_for('admin'))


@app.route('/admin/logout')
def admin_logout():
    session.clear()
    return redirect(url_for('admin_login'))


# ================= REST API ROUTES (for Vercel frontend) =================
@app.route('/api/bookings', methods=['POST'])
def api_create_booking():
    data = request.get_json()
    if not data or not all(k in data for k in ('name', 'email', 'service_type')):
        return jsonify({'error': 'Missing required fields'}), 400

    conn = get_db()
    cursor = conn.execute('''
        INSERT INTO meeting_requests (name, email, service_type, preferred_date, message)
        VALUES (?, ?, ?, ?, ?)
    ''', (data['name'], data['email'], data['service_type'], data.get('preferred_date'), data.get('message')))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({'id': new_id, 'message': 'Booking created successfully'}), 201


@app.route('/api/bookings', methods=['GET'])
@login_required
def api_get_bookings():
    conn = get_db()
    bookings = conn.execute('SELECT * FROM meeting_requests ORDER BY created_at DESC').fetchall()
    conn.close()
    return jsonify([dict(b) for b in bookings])


@app.route('/api/bookings/<int:id>', methods=['PATCH'])
@login_required
def api_update_booking(id):
    data = request.get_json()
    status = data.get('status')
    if not status:
        return jsonify({'error': 'Status required'}), 400

    conn = get_db()
    conn.execute('UPDATE meeting_requests SET status = ? WHERE id = ?', (status, id))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Booking updated', 'id': id})


@app.route('/api/bookings/<int:id>', methods=['DELETE'])
@login_required
def api_delete_booking(id):
    conn = get_db()
    conn.execute('DELETE FROM meeting_requests WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Booking deleted', 'id': id})


if __name__ == '__main__':
    init_db()
    app.run(debug=True)