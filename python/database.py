import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "data.db")


def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS muscle_groups (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS exercises (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            muscle_group_id  INTEGER NOT NULL,
            name             TEXT NOT NULL,
            technique        TEXT,
            who_its_for      TEXT,
            effectiveness    INTEGER,
            difficulty       INTEGER,
            type             TEXT,
            photo_url        TEXT,
            video_url        TEXT,
            FOREIGN KEY (muscle_group_id) REFERENCES muscle_groups(id)
        );

        CREATE TABLE IF NOT EXISTS comments (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            exercise_id INTEGER NOT NULL,
            author      TEXT DEFAULT 'Anonymous',
            text        TEXT NOT NULL,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id)
        );

        CREATE TABLE IF NOT EXISTS likes (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            exercise_id INTEGER NOT NULL,
            is_like     INTEGER NOT NULL,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id)
        );
    """)

    conn.commit()
    conn.close()


# --- Muscle Groups ---

def get_all_muscle_groups():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM muscle_groups")
    rows = cursor.fetchall()
    conn.close()
    return rows


def add_muscle_group(name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO muscle_groups (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()


def delete_muscle_group(name: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM muscle_groups WHERE name = ?", (name,))
    group = cursor.fetchone()

    if group:
        cursor.execute("DELETE FROM exercises WHERE muscle_group_id = ?", (group["id"],))
        cursor.execute("DELETE FROM muscle_groups WHERE id = ?", (group["id"],))
    else:
        print(f"No muscle group named '{name}' found")

    conn.commit()
    conn.close()


# --- Exercises ---

def get_exercises_by_group(muscle_group_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM exercises WHERE muscle_group_id = ?",
        (muscle_group_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_all_exercises():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exercises")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_exercise_by_id(exercise_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exercises WHERE id = ?", (exercise_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def get_exercise_by_name(name: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exercises WHERE name = ?", (name,))
    row = cursor.fetchone()
    conn.close()
    return row


def add_exercise(muscle_group_id, name, technique, who_its_for,
                 effectiveness, difficulty, type_,
                 photo_url=None, video_url=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO exercises
            (muscle_group_id, name, technique, who_its_for,
             effectiveness, difficulty, type, photo_url, video_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (muscle_group_id, name, technique, who_its_for,
          effectiveness, difficulty, type_, photo_url, video_url))
    conn.commit()
    conn.close()


def delete_exercise(exercise_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM exercises WHERE id = ?", (exercise_id,))
    conn.commit()
    conn.close()


# --- Comments ---

def get_comments(exercise_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM comments WHERE exercise_id = ? ORDER BY created_at DESC",
        (exercise_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def add_comment(exercise_id, author, text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO comments (exercise_id, author, text) VALUES (?, ?, ?)",
        (exercise_id, author, text)
    )
    conn.commit()
    conn.close()


# --- Likes ---

def add_like(exercise_id, is_like: bool):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO likes (exercise_id, is_like) VALUES (?, ?)",
        (exercise_id, 1 if is_like else 0)
    )
    conn.commit()
    conn.close()


def get_likes_count(exercise_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            SUM(CASE WHEN is_like = 1 THEN 1 ELSE 0 END) as likes,
            SUM(CASE WHEN is_like = 0 THEN 1 ELSE 0 END) as dislikes
        FROM likes
        WHERE exercise_id = ?
    """, (exercise_id,))
    row = cursor.fetchone()
    conn.close()
    return row


# --- Seed ---

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM muscle_groups")
    count = cursor.fetchone()[0]
    conn.close()

    if count == 0:
        add_muscle_group("Chest")
        add_muscle_group("Shoulders")
        add_muscle_group("Triceps")
        add_muscle_group("Back")
        add_muscle_group("Biceps")
        add_muscle_group("Forearms")
        add_muscle_group("Quads")
        add_muscle_group("Hamstrings")
        add_muscle_group("Glutes")
        add_muscle_group("Calves")
        add_muscle_group("Abs")
        add_muscle_group("Obliques")
        add_muscle_group("Lower Back")
        print("Starter data added.")