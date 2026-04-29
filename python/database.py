import sqlite3

DB_FILE = "database.db"

""" Create DB """

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript(
    """ 
    CREATE TABLE IF NOT EXISTS muscle_groups (
        id   INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE              
    );

    CREATE TABLE IF NOT EXISTS exersices (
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
    """
    )

    conn.commit()
    conn.close()


""" Sructure """



# muscle groups

def get_muscle_groups() -> list[dict]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM muscle_groups")
    rows = cursor.fetchall()
    conn.close()
    return rows


def add_muscle_group( name: str ) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO muscle_groups (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()


def delete_muscle_group( name: str ) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM muscle_groups WHERE name = ?", (name,))
    group = cursor.fetchone()
    # delete everything connected to the group
    if group:
        cursor.execute("DELETE FROM muscle_groups WHERE id = ?", (group["id"],))
    # closing
    conn.commit()
    conn.close()



# exercises

def get_exercises( muscle_group_id: int ) -> list[dict]: 
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute( "SELECT * FROM exercises WHERE muscle_group_id = ?", (muscle_group_id,) )
    rows = cursor.fetchall()
    conn.close()
    return rows



def add_exercise( muscle_group_id: int, name: str, text: str, # 
                 technique: str ,who_its_for: str, effectiveness: str, # stats
                 photo_url: str, video_url: str ): # urls
    conn = get_connection()
    cursor = conn.cursor()


def modify_exercise( name: str ):
    conn = get_connection()
    cursor = conn.cursor()


# comments

def get_comments( exercise_id: int ):
    conn = get_connection()
    cursor = conn.cursor()

def add_comment( exercise_id: int, author, comment ):
    conn = get_connection()
    cursor = conn.cursor()



# likes

def get_likes( exercise_id: int ):
    conn = get_connection()
    cursor = conn.cursor()

def add_like( xercise_id: int, is_like: bool ):
    conn = get_connection()
    cursor = conn.cursor()



""" Deploy to db """

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()

