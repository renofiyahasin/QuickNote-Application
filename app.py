from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quicknote-development-key"
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "quicknotes.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        conn.commit()

@app.route("/")
def index():
    with get_db_connection() as conn:
        notes = conn.execute(
            "SELECT * FROM notes ORDER BY updated_at DESC"
        ).fetchall()
    return render_template("index.html", notes=notes)

@app.route("/notes", methods=["POST"])
def create_note():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        flash("Please enter both a title and note content.", "error")
        return redirect(url_for("index"))

    now = datetime.now().strftime("%d %b %Y, %I:%M %p")
    with get_db_connection() as conn:
        conn.execute(
            "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (title, content, now, now)
        )
        conn.commit()

    flash("Your note has been saved.", "success")
    return redirect(url_for("index"))

@app.route("/notes/<int:note_id>/edit", methods=["POST"])
def edit_note(note_id):
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        flash("Title and content cannot be empty.", "error")
        return redirect(url_for("index"))

    now = datetime.now().strftime("%d %b %Y, %I:%M %p")
    with get_db_connection() as conn:
        cursor = conn.execute(
            "UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?",
            (title, content, now, note_id)
        )
        conn.commit()

    if cursor.rowcount:
        flash("Note updated successfully.", "success")
    else:
        flash("That note could not be found.", "error")
    return redirect(url_for("index"))

@app.route("/notes/<int:note_id>/delete", methods=["POST"])
def delete_note(note_id):
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()

    if cursor.rowcount:
        flash("Note deleted.", "success")
    else:
        flash("That note could not be found.", "error")
    return redirect(url_for("index"))

@app.route("/api/notes")
def api_notes():
    with get_db_connection() as conn:
        rows = conn.execute(
            "SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
