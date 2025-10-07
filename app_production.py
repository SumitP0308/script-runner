# Production Configuration for Script Runner
import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
import sqlite3
import subprocess
import json
import threading
import time
from datetime import datetime
import uuid
from functools import wraps

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-production-secret-key-change-this-immediately'
    DATABASE_PATH = os.environ.get('DATABASE_PATH') or 'script_runner.db'
    HOST = os.environ.get('HOST') or '0.0.0.0'
    PORT = int(os.environ.get('PORT') or 5000)
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

app = Flask(__name__)
app.config.from_object(Config)

# Use the config values
app.secret_key = app.config['SECRET_KEY']

# Database initialization
def init_db():
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    ''')
    
    # Scripts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scripts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            script_type TEXT NOT NULL,
            script_content TEXT NOT NULL,
            created_by INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
    ''')
    
    # Execution nodes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS execution_nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            node_type TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Execution history table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS execution_history (
            id TEXT PRIMARY KEY,
            script_id INTEGER,
            user_id INTEGER,
            node_id INTEGER,
            status TEXT DEFAULT 'running',
            output TEXT,
            error_output TEXT,
            started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP,
            FOREIGN KEY (script_id) REFERENCES scripts(id),
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (node_id) REFERENCES execution_nodes(id)
        )
    ''')
    
    # Create default admin user
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='admin'")
    if cursor.fetchone()[0] == 0:
        default_admin_password = os.environ.get('ADMIN_PASSWORD', 'admin123')
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                      ('admin', default_admin_password, 'admin'))
    
    # Create default execution node
    cursor.execute("SELECT COUNT(*) FROM execution_nodes")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO execution_nodes (name, description, node_type) VALUES (?, ?, ?)",
                      ('Local Node', 'Local execution environment', 'local'))
    
    conn.commit()
    conn.close()

# Authentication decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Admin access required')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Authentication routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect(app.config['DATABASE_PATH'])
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, role FROM users WHERE username=? AND password=?",
                      (username, password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['role'] = user[2]
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Health check endpoint for deployment monitoring
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

# Main dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    # Get scripts
    cursor.execute('''
        SELECT s.id, s.name, s.description, s.script_type, u.username, s.created_at
        FROM scripts s
        LEFT JOIN users u ON s.created_by = u.id
        ORDER BY s.created_at DESC
    ''')
    scripts = cursor.fetchall()
    
    # Get recent executions for this user
    cursor.execute('''
        SELECT eh.id, s.name, eh.status, eh.started_at, eh.completed_at
        FROM execution_history eh
        JOIN scripts s ON eh.script_id = s.id
        WHERE eh.user_id = ?
        ORDER BY eh.started_at DESC
        LIMIT 10
    ''', (session['user_id'],))
    recent_executions = cursor.fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', scripts=scripts, recent_executions=recent_executions)

# Script management (Admin only)
@app.route('/scripts')
@login_required
@admin_required
def scripts():
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    cursor.execute('''
        SELECT s.id, s.name, s.description, s.script_type, u.username, s.created_at
        FROM scripts s
        LEFT JOIN users u ON s.created_by = u.id
        ORDER BY s.created_at DESC
    ''')
    scripts = cursor.fetchall()
    conn.close()
    
    return render_template('scripts.html', scripts=scripts)

@app.route('/scripts/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_script():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        script_type = request.form['script_type']
        script_content = request.form['script_content']
        
        conn = sqlite3.connect(app.config['DATABASE_PATH'])
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO scripts (name, description, script_type, script_content, created_by)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, description, script_type, script_content, session['user_id']))
        conn.commit()
        conn.close()
        
        flash('Script added successfully')
        return redirect(url_for('scripts'))
    
    return render_template('add_script.html')

@app.route('/scripts/<int:script_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_script(script_id):
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        script_type = request.form['script_type']
        script_content = request.form['script_content']
        
        cursor.execute('''
            UPDATE scripts SET name=?, description=?, script_type=?, script_content=?
            WHERE id=?
        ''', (name, description, script_type, script_content, script_id))
        conn.commit()
        conn.close()
        
        flash('Script updated successfully')
        return redirect(url_for('scripts'))
    
    cursor.execute("SELECT * FROM scripts WHERE id=?", (script_id,))
    script = cursor.fetchone()
    conn.close()
    
    return render_template('edit_script.html', script=script)

@app.route('/scripts/<int:script_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_script(script_id):
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    cursor.execute("DELETE FROM scripts WHERE id=?", (script_id,))
    conn.commit()
    conn.close()
    
    flash('Script deleted successfully')
    return redirect(url_for('scripts'))

# Execution nodes management (Admin only)
@app.route('/nodes')
@login_required
@admin_required
def nodes():
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM execution_nodes ORDER BY created_at DESC")
    nodes = cursor.fetchall()
    conn.close()
    
    return render_template('nodes.html', nodes=nodes)

@app.route('/nodes/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_node():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        node_type = request.form['node_type']
        
        conn = sqlite3.connect(app.config['DATABASE_PATH'])
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO execution_nodes (name, description, node_type)
            VALUES (?, ?, ?)
        ''', (name, description, node_type))
        conn.commit()
        conn.close()
        
        flash('Execution node added successfully')
        return redirect(url_for('nodes'))
    
    return render_template('add_node.html')

# Script execution
@app.route('/execute/<int:script_id>')
@login_required
def execute_script(script_id):
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    # Get script details
    cursor.execute("SELECT * FROM scripts WHERE id=?", (script_id,))
    script = cursor.fetchone()
    
    # Get available nodes
    cursor.execute("SELECT * FROM execution_nodes WHERE status='active'")
    nodes = cursor.fetchall()
    
    conn.close()
    
    return render_template('execute_script.html', script=script, nodes=nodes)

@app.route('/run_script', methods=['POST'])
@login_required
def run_script():
    script_id = request.form['script_id']
    node_id = request.form['node_id']
    
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    # Get script content
    cursor.execute("SELECT script_type, script_content FROM scripts WHERE id=?", (script_id,))
    script_data = cursor.fetchone()
    
    if not script_data:
        return jsonify({'error': 'Script not found'}), 404
    
    script_type, script_content = script_data
    
    # Create execution record
    execution_id = str(uuid.uuid4())
    cursor.execute('''
        INSERT INTO execution_history (id, script_id, user_id, node_id, status)
        VALUES (?, ?, ?, ?, ?)
    ''', (execution_id, script_id, session['user_id'], node_id, 'running'))
    conn.commit()
    conn.close()
    
    # Execute script in background thread
    thread = threading.Thread(target=execute_script_background, 
                             args=(execution_id, script_type, script_content))
    thread.start()
    
    return jsonify({'execution_id': execution_id})

def execute_script_background(execution_id, script_type, script_content):
    try:
        # Create temporary file
        temp_dir = 'temp_scripts'
        os.makedirs(temp_dir, exist_ok=True)
        
        if script_type == 'powershell':
            temp_file = os.path.join(temp_dir, f'{execution_id}.ps1')
            with open(temp_file, 'w', encoding='utf-8') as f:
                f.write(script_content)
            
            # Execute PowerShell script
            process = subprocess.Popen(['powershell.exe', '-ExecutionPolicy', 'Bypass', '-File', temp_file],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        elif script_type == 'python':
            temp_file = os.path.join(temp_dir, f'{execution_id}.py')
            with open(temp_file, 'w', encoding='utf-8') as f:
                f.write(script_content)
            
            # Execute Python script
            process = subprocess.Popen(['python', temp_file],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Wait for completion
        stdout, stderr = process.communicate()
        
        # Update execution record
        conn = sqlite3.connect(app.config['DATABASE_PATH'])
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE execution_history 
            SET status=?, output=?, error_output=?, completed_at=?
            WHERE id=?
        ''', ('completed' if process.returncode == 0 else 'failed', 
              stdout, stderr, datetime.now(), execution_id))
        conn.commit()
        conn.close()
        
        # Clean up temporary file
        try:
            os.remove(temp_file)
        except:
            pass
            
    except Exception as e:
        # Update execution record with error
        conn = sqlite3.connect(app.config['DATABASE_PATH'])
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE execution_history 
            SET status=?, error_output=?, completed_at=?
            WHERE id=?
        ''', ('failed', str(e), datetime.now(), execution_id))
        conn.commit()
        conn.close()

@app.route('/execution_status/<execution_id>')
@login_required
def execution_status(execution_id):
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    cursor.execute('''
        SELECT status, output, error_output, started_at, completed_at
        FROM execution_history WHERE id=? AND user_id=?
    ''', (execution_id, session['user_id']))
    execution = cursor.fetchone()
    conn.close()
    
    if not execution:
        return jsonify({'error': 'Execution not found'}), 404
    
    return jsonify({
        'status': execution[0],
        'output': execution[1] or '',
        'error_output': execution[2] or '',
        'started_at': execution[3],
        'completed_at': execution[4]
    })

# Execution history
@app.route('/history')
@login_required
def execution_history():
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    if session.get('role') == 'admin':
        # Admin can see all executions
        cursor.execute('''
            SELECT eh.id, s.name, u.username, en.name, eh.status, eh.started_at, eh.completed_at
            FROM execution_history eh
            JOIN scripts s ON eh.script_id = s.id
            JOIN users u ON eh.user_id = u.id
            JOIN execution_nodes en ON eh.node_id = en.id
            ORDER BY eh.started_at DESC
        ''')
    else:
        # Regular users can only see their executions
        cursor.execute('''
            SELECT eh.id, s.name, u.username, en.name, eh.status, eh.started_at, eh.completed_at
            FROM execution_history eh
            JOIN scripts s ON eh.script_id = s.id
            JOIN users u ON eh.user_id = u.id
            JOIN execution_nodes en ON eh.node_id = en.id
            WHERE eh.user_id = ?
            ORDER BY eh.started_at DESC
        ''', (session['user_id'],))
    
    executions = cursor.fetchall()
    conn.close()
    
    return render_template('history.html', executions=executions)

@app.route('/execution_details/<execution_id>')
@login_required
def execution_details(execution_id):
    conn = sqlite3.connect(app.config['DATABASE_PATH'])
    cursor = conn.cursor()
    
    if session.get('role') == 'admin':
        cursor.execute('''
            SELECT eh.*, s.name as script_name, u.username, en.name as node_name
            FROM execution_history eh
            JOIN scripts s ON eh.script_id = s.id
            JOIN users u ON eh.user_id = u.id
            JOIN execution_nodes en ON eh.node_id = en.id
            WHERE eh.id = ?
        ''', (execution_id,))
    else:
        cursor.execute('''
            SELECT eh.*, s.name as script_name, u.username, en.name as node_name
            FROM execution_history eh
            JOIN scripts s ON eh.script_id = s.id
            JOIN users u ON eh.user_id = u.id
            JOIN execution_nodes en ON eh.node_id = en.id
            WHERE eh.id = ? AND eh.user_id = ?
        ''', (execution_id, session['user_id']))
    
    execution = cursor.fetchone()
    conn.close()
    
    if not execution:
        flash('Execution not found')
        return redirect(url_for('execution_history'))
    
    return render_template('execution_details.html', execution=execution)

if __name__ == '__main__':
    init_db()
    app.run(debug=app.config['DEBUG'], host=app.config['HOST'], port=app.config['PORT'])
