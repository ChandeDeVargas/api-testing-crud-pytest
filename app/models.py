from app.database import get_connection
from contextlib import closing

def create_user(name, email):
    if not name or not email:
        raise ValueError("Name and email are required")
        
    with closing(get_connection()) as conn:
        with closing(conn.cursor()) as cursor:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s)",
                (name, email)
            )
            conn.commit()
            return cursor.lastrowid

def get_user(user_id):
    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:
            cursor.execute(
                "SELECT id, name, email FROM users WHERE id = %s",
                (user_id,)
            )
            return cursor.fetchone()
