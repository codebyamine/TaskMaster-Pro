from flask import Flask, render_template, request, redirect, session, url_for, flash, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Translations Dictionary

TRANSLATIONS = {
    'en': {
        'app_name': 'TaskMaster Pro',
        'my_tasks': 'My Tasks',
        'logout': 'Logout',
        'welcome': 'Welcome',
        'welcome_back': 'Welcome back',
        'hello': 'Hello',
        'login': 'Login',
        'register': 'Register',
        'username': 'Username',
        'password': 'Password',
        'confirm_password': 'Confirm Password',
        'login_button': 'Login',
        'register_button': 'Create Account',
        'no_account': "Don't have an account?",
        'have_account': 'Already have an account?',
        'dashboard': 'My Tasks Dashboard',
        'total_tasks': 'Total Tasks',
        'completed': 'Completed',
        'pending': 'Pending',
        'add_new_task': 'Add New Task',
        'task_title': 'Task Title',
        'description': 'Description',
        'priority': 'Priority',
        'due_date': 'Due Date',
        'add_task': 'Add Task',
        'edit': 'Edit',
        'delete': 'Delete',
        'complete': 'Complete',
        'mark_incomplete': 'Mark Incomplete',
        'high': 'High',
        'medium': 'Medium',
        'low': 'Low',
        'no_tasks': 'No tasks yet!',
        'add_first_task': 'Start by adding your first task above.',
        'edit_task': 'Edit Task',
        'save_changes': 'Save Changes',
        'cancel': 'Cancel',
        'close': 'Close',
        'required': 'required',
        'task_added': 'Task added successfully!',
        'task_updated': 'Task updated successfully!',
        'task_deleted': 'Task deleted successfully!',
        'task_completed': 'Task completed! Great job!',
        'task_incomplete': 'Task marked as incomplete.',
        'registration_success': 'Registration successful! Welcome aboard!',
        'invalid_credentials': 'Invalid username or password. Please try again.',
        'username_exists': 'Username already exists. Please choose another.',
        'goodbye': 'Goodbye',
        'see_you': 'See you soon!',
        'username_min': 'Username must be at least 3 characters.',
        'password_min': 'Password must be at least 6 characters.',
        'task_empty': 'Task title cannot be empty!',
        'delete_confirm': 'Are you sure you want to delete this task?',
        'task_placeholder': 'e.g., Complete CS50 Final Project',
        'desc_placeholder': 'Add more details about this task…',
        'username_placeholder': 'Enter your username',
        'password_placeholder': 'Enter your password',
        'username_register_placeholder': 'Choose a username (min. 3 characters)',
        'password_register_placeholder': 'Create a strong password (min. 6 characters)',
        'password_confirm_placeholder': 'Confirm your password',
        'at_least_3': 'At least 3 characters',
        'at_least_6': 'At least 6 characters',
        'login_to_manage': 'Login to manage your tasks',
        'create_account_text': 'Create your account to get started',
        'due': 'Due'
    },
    'de': {
        'app_name': 'AufgabenMeister Pro',
        'my_tasks': 'Meine Aufgaben',
        'logout': 'Abmelden',
        'welcome': 'Willkommen',
        'welcome_back': 'Willkommen zurück',
        'hello': 'Hallo',
        'login': 'Anmelden',
        'register': 'Registrieren',
        'username': 'Benutzername',
        'password': 'Passwort',
        'confirm_password': 'Passwort bestätigen',
        'login_button': 'Anmelden',
        'register_button': 'Konto erstellen',
        'no_account': 'Noch kein Konto?',
        'have_account': 'Bereits ein Konto?',
        'dashboard': 'Mein Aufgaben-Dashboard',
        'total_tasks': 'Aufgaben gesamt',
        'completed': 'Erledigt',
        'pending': 'Ausstehend',
        'add_new_task': 'Neue Aufgabe hinzufügen',
        'task_title': 'Aufgabentitel',
        'description': 'Beschreibung',
        'priority': 'Priorität',
        'due_date': 'Fälligkeitsdatum',
        'add_task': 'Aufgabe hinzufügen',
        'edit': 'Bearbeiten',
        'delete': 'Löschen',
        'complete': 'Erledigen',
        'mark_incomplete': 'Als unerledigt markieren',
        'high': 'Hoch',
        'medium': 'Mittel',
        'low': 'Niedrig',
        'no_tasks': 'Noch keine Aufgaben!',
        'add_first_task': 'Fügen Sie oben Ihre erste Aufgabe hinzu.',
        'edit_task': 'Aufgabe bearbeiten',
        'save_changes': 'Änderungen speichern',
        'cancel': 'Abbrechen',
        'close': 'Schließen',
        'required': 'erforderlich',
        'task_added': 'Aufgabe erfolgreich hinzugefügt!',
        'task_updated': 'Aufgabe erfolgreich aktualisiert!',
        'task_deleted': 'Aufgabe erfolgreich gelöscht!',
        'task_completed': 'Aufgabe erledigt! Großartige Arbeit!',
        'task_incomplete': 'Aufgabe als unerledigt markiert.',
        'registration_success': 'Registrierung erfolgreich! Willkommen an Bord!',
        'invalid_credentials': 'Ungültiger Benutzername oder Passwort. Bitte versuchen Sie es erneut.',
        'username_exists': 'Benutzername existiert bereits. Bitte wählen Sie einen anderen.',
        'goodbye': 'Auf Wiedersehen',
        'see_you': 'Bis bald!',
        'username_min': 'Benutzername muss mindestens 3 Zeichen lang sein.',
        'password_min': 'Passwort muss mindestens 6 Zeichen lang sein.',
        'task_empty': 'Aufgabentitel darf nicht leer sein!',
        'delete_confirm': 'Sind Sie sicher, dass Sie diese Aufgabe löschen möchten?',
        'task_placeholder': 'z.B. CS50 Abschlussprojekt fertigstellen',
        'desc_placeholder': 'Fügen Sie weitere Details zu dieser Aufgabe hinzu…',
        'username_placeholder': 'Geben Sie Ihren Benutzernamen ein',
        'password_placeholder': 'Geben Sie Ihr Passwort ein',
        'username_register_placeholder': 'Wählen Sie einen Benutzernamen (mind. 3 Zeichen)',
        'password_register_placeholder': 'Erstellen Sie ein starkes Passwort (mind. 6 Zeichen)',
        'password_confirm_placeholder': 'Bestätigen Sie Ihr Passwort',
        'at_least_3': 'Mindestens 3 Zeichen',
        'at_least_6': 'Mindestens 6 Zeichen',
        'login_to_manage': 'Melden Sie sich an, um Ihre Aufgaben zu verwalten',
        'create_account_text': 'Erstellen Sie Ihr Konto, um loszulegen',
        'due': 'Fällig'
    }
}

def get_translation(key):
    lang = session.get('language', 'en')
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)

@app.context_processor
def inject_translations():
    return dict(t=get_translation, current_lang=session.get('language', 'en'))

# ----- Database Setup -----

def init_db():
    conn = sqlite3.connect('project.db')
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        description TEXT,
        done BOOLEAN NOT NULL DEFAULT 0,
        priority TEXT DEFAULT 'medium',
        due_date TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ----- Helper Function -----

def get_db_connection():
    conn = sqlite3.connect('project.db')
    conn.row_factory = sqlite3.Row
    return conn

# ----- Language Switcher -----

@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in ['en', 'de']:
        session['language'] = lang
    return redirect(request.referrer or '/')

# ----- Authentication -----

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        if len(username) < 3:
            flash(get_translation('username_min'), "error")
            return redirect('/register')
        
        if len(password) < 6:
            flash(get_translation('password_min'), "error")
            return redirect('/register')
        
        conn = get_db_connection()
        existing = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        
        if existing:
            flash(get_translation('username_exists'), "error")
            conn.close()
            return redirect('/register')

        hashed_pw = generate_password_hash(password)
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_pw))
        conn.commit()
        conn.close()
        
        flash(get_translation('registration_success'), "success")
        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash(f"{get_translation('welcome_back')}, {username}! 👋", "success")
            return redirect('/')
        else:
            flash(get_translation('invalid_credentials'), "error")
            return redirect('/login')

    return render_template('login.html')

@app.route('/logout')
def logout():
    username = session.get('username', 'User')
    session.clear()
    flash(f"{get_translation('goodbye')}, {username}! {get_translation('see_you')} 👋", "info")
    return redirect('/login')

# ----- Main Routes -----

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    tasks = conn.execute(
        'SELECT * FROM tasks WHERE user_id = ? ORDER BY done ASC, priority DESC, created_at DESC',
        (session['user_id'],)
    ).fetchall()

    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t['done'])
    pending_tasks = total_tasks - completed_tasks

    conn.close()

    return render_template('index.html', 
                         tasks=tasks, 
                         username=session['username'],
                         total=total_tasks,
                         completed=completed_tasks,
                         pending=pending_tasks)

@app.route('/add', methods=['POST'])
def add():
    if 'user_id' not in session:
        return redirect('/login')

    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority', 'medium')
    due_date = request.form.get('due_date', '')

    if not title:
        flash(get_translation('task_empty'), "error")
        return redirect('/')

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO tasks (user_id, title, description, priority, due_date) VALUES (?, ?, ?, ?, ?)',
        (session['user_id'], title, description, priority, due_date if due_date else None)
    )
    conn.commit()
    conn.close()

    flash(get_translation('task_added'), "success")
    return redirect('/')

@app.route('/edit/<int:task_id>', methods=['POST'])
def edit(task_id):
    if 'user_id' not in session:
        return redirect('/login')

    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority', 'medium')
    due_date = request.form.get('due_date', '')

    if not title:
        flash(get_translation('task_empty'), "error")
        return redirect('/')

    conn = get_db_connection()
    conn.execute(
        'UPDATE tasks SET title = ?, description = ?, priority = ?, due_date = ? WHERE id = ? AND user_id = ?',
        (title, description, priority, due_date if due_date else None, task_id, session['user_id'])
    )
    conn.commit()
    conn.close()

    flash(get_translation('task_updated'), "success")
    return redirect('/')

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete(task_id):
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ? AND user_id = ?', (task_id, session['user_id']))
    conn.commit()
    conn.close()

    flash(get_translation('task_deleted'), "info")
    return redirect('/')

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete(task_id):
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    task = conn.execute('SELECT done FROM tasks WHERE id = ? AND user_id = ?', (task_id, session['user_id'])).fetchone()

    if task:
        new_status = not task['done']
        conn.execute('UPDATE tasks SET done = ? WHERE id = ? AND user_id = ?', (new_status, task_id, session['user_id']))
        conn.commit()
        conn.close()

        if new_status:
            flash(get_translation('task_completed'), "success")
        else:
            flash(get_translation('task_incomplete'), "info")
    
    return redirect('/')

@app.route('/api/task/<int:task_id>', methods=['GET'])
def get_task_details(task_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ? AND user_id = ?', (task_id, session['user_id'])).fetchone()
    conn.close()

    if task:
        return jsonify({
            'id': task['id'],
            'title': task['title'],
            'description': task['description'],
            'priority': task['priority'],
            'due_date': task['due_date']
        })
    else:
        return jsonify({'error': 'Task not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
