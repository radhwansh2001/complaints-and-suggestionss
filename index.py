from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os
import mysql.connector
import uuid

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# استخدام مسار مطلق للمجلد
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50 MB

ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'avi', 'mov', 'webm'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234',
    'database': 'complaints',
    'charset': 'utf8mb4'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

def allowed_file(filename, allowed_exts):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_exts

def save_file(file_storage):
    if not file_storage or file_storage.filename == '':
        return None
    filename = secure_filename(file_storage.filename)
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    unique_name = f"{uuid.uuid4().hex}.{ext}" if ext else uuid.uuid4().hex
    dest = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
    file_storage.save(dest)
    return unique_name

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        type_ = request.form.get('type')
        name = request.form.get('name')
        college = request.form.get('college')
        department = request.form.get('department')
        role = request.form.get('role')
        email = request.form.get('email')
        message = request.form.get('message')

        image = request.files.get('image-upload')
        video = request.files.get('video-upload')

        image_filename = None
        video_filename = None

        if image and allowed_file(image.filename, ALLOWED_IMAGE_EXTENSIONS):
            image_filename = save_file(image)

        if video and allowed_file(video.filename, ALLOWED_VIDEO_EXTENSIONS):
            video_filename = save_file(video)

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            # تغليف اسم العمود `type` لأنّه قد يكون كلمة محجوزة في SQL
            cursor.execute("""
                INSERT INTO complaints (`type`, name, college, department, role, email, message, image_filename, video_filename)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (type_, name, college, department, role, email, message, image_filename, video_filename))
            conn.commit()
            cursor.close()
            flash('تم إرسال الطلب بنجاح!', 'success')
        except Exception as e:
            flash('حدث خطأ أثناء حفظ البيانات: {}'.format(e), 'danger')
        finally:
            if conn:
                conn.close()

        return redirect(url_for('index'))

    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/requests')
def api_requests():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM complaints ORDER BY created_at DESC")
        requests = cursor.fetchall()
        cursor.close()
        conn.close()
        for r in requests:
            r['image'] = url_for('uploaded_file', filename=r['image_filename']) if r.get('image_filename') else ""
            r['video'] = url_for('uploaded_file', filename=r['video_filename']) if r.get('video_filename') else ""
        return jsonify(requests)
    except Exception:
        return jsonify([])

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)