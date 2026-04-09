from flask import Flask, request, jsonify, send_from_directory
import os
import sqlite3
import json
import uuid
from datetime import datetime
from ocr_lib import process_image

app = Flask(__name__, static_url_path='', static_folder='.')

DATABASE = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            app_id TEXT UNIQUE,
            name TEXT,
            email TEXT,
            phone TEXT,
            aadhaar TEXT,
            category TEXT,
            board TEXT,
            program TEXT,
            grand_total INTEGER,
            subjects_json TEXT,
            status TEXT DEFAULT 'Pending',
            date_submitted TEXT,
            document_path TEXT
        )
    ''')
    try:
        conn.execute('ALTER TABLE applications ADD COLUMN document_path TEXT')
    except sqlite3.OperationalError:
        pass
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route('/api/applications', methods=['POST'])
def submit_application():
    try:
        data_str = request.form.get('data', '{}')
        data = json.loads(data_str)
        
        doc_path = ""
        if 'document' in request.files:
            file = request.files['document']
            if file.filename != '':
                os.makedirs('uploads', exist_ok=True)
                ext = file.filename.split('.')[-1]
                filename = f"{uuid.uuid4().hex}.{ext}"
                file.save(os.path.join('uploads', filename))
                doc_path = filename

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM applications")
        count = cursor.fetchone()[0]
        app_id_str = f"#APP{str(100000 + count + 1)}"
        date_sub = datetime.now().strftime("%b %d, %Y")
        
        cursor.execute('''
            INSERT INTO applications 
            (app_id, name, email, phone, aadhaar, category, board, program, grand_total, subjects_json, status, date_submitted, document_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            app_id_str,
            data.get('name', 'Unknown'),
            data.get('email', 'N/A'),
            data.get('phone', 'N/A'),
            data.get('aadhaar', 'N/A'),
            data.get('category', 'GEN'),
            data.get('board', 'N/A'),
            data.get('program', 'Undergraduate Course'),
            data.get('grandTotal', 0),
            json.dumps(data.get('subjects', {})),
            'Pending',
            date_sub,
            doc_path
        ))
        conn.commit()
        conn.close()
        return jsonify({"success": True, "app_id": app_id_str})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/uploads/<filename>')
def serve_upload(filename):
    return send_from_directory('uploads', filename)

@app.route('/api/applications/stats', methods=['GET'])
def get_stats():
    conn = get_db_connection()
    stats = {
        "total": conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0],
        "pending": conn.execute("SELECT COUNT(*) FROM applications WHERE status='Pending'").fetchone()[0],
        "approved": conn.execute("SELECT COUNT(*) FROM applications WHERE status='Approved'").fetchone()[0],
        "rejected": conn.execute("SELECT COUNT(*) FROM applications WHERE status='Rejected'").fetchone()[0],
    }
    conn.close()
    return jsonify(stats)

@app.route('/api/applications', methods=['GET'])
def get_applications():
    conn = get_db_connection()
    apps = conn.execute("SELECT * FROM applications ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()
    return jsonify([dict(ix) for ix in apps])

@app.route('/api/applications/<int:id>', methods=['GET'])
def get_application(id):
    conn = get_db_connection()
    app_data = conn.execute("SELECT * FROM applications WHERE id = ?", (id,)).fetchone()
    conn.close()
    if app_data:
        return jsonify(dict(app_data))
    return jsonify({"error": "Not found"}), 404

@app.route('/api/applications/<int:id>/status', methods=['PUT'])
def update_application_status(id):
    data = request.json
    status = data.get('status')
    if status not in ['Approved', 'Rejected', 'Pending']:
        return jsonify({"error": "Invalid status"}), 400
    
    try:
        conn = get_db_connection()
        conn.execute("UPDATE applications SET status = ? WHERE id = ?", (status, id))
        conn.commit()
        conn.close()
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/ocr', methods=['POST'])
def ocr_endpoint():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        # Save temp file
        temp_path = "temp_uplaod.png"
        file.save(temp_path)
        
        # Process
        result = process_image(temp_path)
        
        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)
            
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    print("Starting Python OCR Server on http://localhost:8000")
    app.run(port=8000, debug=True)
