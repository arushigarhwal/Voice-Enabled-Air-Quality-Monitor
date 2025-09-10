from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

DB_FILE = 'gas_data.db'

# Step 1: Create the table if it doesn't exist
def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS gas_reading (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                value INTEGER NOT NULL,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

# Step 2: Insert new reading
def insert_gas_value(value):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO gas_reading (value) VALUES (?)', (value,))
        conn.commit()

# Step 3: Get latest 10 readings
def get_latest_readings(limit=10):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT value, timestamp FROM gas_reading ORDER BY timestamp DESC LIMIT ?', (limit,))
        return cursor.fetchall()

# Step 4: Flask routes
latest_value = 0

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():
    global latest_value
    data = request.get_json()
    if data and 'gas_value' in data:
        latest_value = data['gas_value']
        insert_gas_value(latest_value)
        return jsonify({"status": "saved", "value": latest_value})
    return jsonify({"status": "error", "message": "Invalid data"}), 400

@app.route('/latest')
def latest():
    return jsonify({"gas_value": latest_value})


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
