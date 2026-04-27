from flask import Flask, render_template, request
import sqlite3
def get_db_connection():
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tasks_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()


def add_initial_tasks():
    initial_tasks = [
        "Make Bed",
        "Wash Dishes",
        "Wipe Counters",
        "Vacuum Living Room",
        "Fold Laundry",
        "Take Out Trash",
        "Wipe Mirrors",
    ]
    conn = get_db_connection()
    existing_tasks = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    if existing_tasks == 0:
        for task in initial_tasks:
            conn.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        conn.commit()
    conn.close()

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            conn = get_db_connection()
            conn.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
            conn.commit()
            conn.close()
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    return render_template("index.html", tasks=tasks)

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    conn = get_db_connection()
    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task:
        new_status = 0 if task["completed"] else 1
        conn.execute("UPDATE tasks SET completed = ? WHERE id = ?", (new_status, task_id))
        conn.commit()
    conn.close()
    return "", 204

create_tasks_table()
add_initial_tasks()

if __name__ == "__main__":
    app.run(debug=True)