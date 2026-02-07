from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import sqlite3
import os
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(__file__)
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
DB_PATH = os.path.join(BASE_DIR, 'textbooks.db')

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = 'dev-secret'

ALLOWED_EXT = {'pdf', 'epub', 'txt', 'md', 'zip'}

def init_db():
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS textbooks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT,
        isbn TEXT,
        description TEXT,
        filename TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM textbooks ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    return render_template('index.html', books=rows)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        isbn = request.form.get('isbn')
        description = request.form.get('description')
        f = request.files.get('file')
        filename = None
        if f and f.filename:
            filename = secure_filename(f.filename)
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('INSERT INTO textbooks (title,author,isbn,description,filename) VALUES (?,?,?,?,?)',
                  (title, author, isbn, description, filename))
        conn.commit()
        conn.close()
        flash('教科書を追加しました。')
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/download/<int:id>')
def download(id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT filename FROM textbooks WHERE id=?', (id,))
    row = c.fetchone()
    conn.close()
    if row and row[0]:
        return send_from_directory(app.config['UPLOAD_FOLDER'], row[0], as_attachment=True)
    flash('ファイルが見つかりません。')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
