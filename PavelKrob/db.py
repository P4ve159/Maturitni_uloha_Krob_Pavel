import mysql
from mysql.connector import Error
import hashlib
import os
import hmac

DB_CONFIG = {
    "host": "dbs.spskladno.cz",
    "user": "student11",
    "password": "spsnet",
    "database": "vyuka11",
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def save_score(user_id, points, character_class):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Zjistí nejlepší dosavadní skóre tohoto uživatele pro danou classu
        cursor.execute(
            """
            SELECT id, points
            FROM scoreses
            WHERE user_id = %s AND character_class = %s
            ORDER BY points DESC
            LIMIT 1
            """,
            (user_id, character_class),
        )
        row = cursor.fetchone()

        if row is not None:
            record_id, best_points = row
            if points <= best_points:
                return False

            cursor.execute(
                """
                UPDATE scoreses
                SET points = %s
                WHERE id = %s
                """,
                (points, record_id),
            )
        else:
            cursor.execute(
                """
                INSERT INTO scoreses (user_id, points, character_class)
                VALUES (%s, %s, %s)
                """,
                (user_id, points, character_class),
            )

        conn.commit()
        return True
    except Error as e:
        print(f"Chyba při ukládání skóre: {e}")
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_user_id(username):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT id FROM useres WHERE username = %s"
        cursor.execute(sql, (username,))
        row = cursor.fetchone()
        return row[0] if row else None
    except Error as e:
        print(f"Chyba při hledání uživatele: {e}")
        return None
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_top_scores(limit=10):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
            SELECT u.username, s.character_class, s.points
            FROM scoreses s
            JOIN useres u ON s.user_id = u.id
            ORDER BY s.points DESC
            LIMIT %s
        """
        cursor.execute(sql, (limit,))
        return cursor.fetchall()
    except Error as e:
        print(f"Chyba při načítání skóre: {e}")
        return []
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    # Rychlý test připojení a výpisu tabulek
    try:
        test_conn = get_connection()
        test_cursor = test_conn.cursor()
        test_cursor.execute("SHOW TABLES;")
        print("Tabulky v DB:", test_cursor.fetchall())
        test_cursor.close()
        test_conn.close()
    except Error as e:
        print("Připojení selhalo:", e)
def hash_password(password: str) -> str:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}${dk.hex()}"

def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, dk_hex = stored_hash.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(dk_hex)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
        return hmac.compare_digest(actual, expected)
    except Exception as e:
        print("DEBUG VERIFY ERROR:", e, repr(stored_hash))
        return False

def register_user(username: str, password: str):
    username = username.strip()
    print(f"DEBUG REG -> user: {repr(username)}, pass: {repr(password)}")
    if not username or not password:
        return False, "Vyplň jméno i heslo."
    if get_user_id(username) is not None:
        return False, "Tohle jméno už je obsazené."

    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        pw_hash = hash_password(password)
        cursor.execute(
            "INSERT INTO useres (username, password_hash) VALUES (%s, %s)",
            (username, pw_hash),
        )
        conn.commit()
        user_id = cursor.lastrowid
        return True, user_id
    except Error as e:
        return False, f"Chyba DB: {e}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()

def login_user(username: str, password: str):
    username = username.strip()
    print(f"DEBUG LOGIN -> user: {repr(username)}, pass: {repr(password)}")
    if not username or not password:
        return False, "Vyplň jméno i heslo."

    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, password_hash FROM useres WHERE username = %s",
            (username,),
        )
        row = cursor.fetchone()
        if not row:
            return False, "Uživatel neexistuje."

        user_id, stored_hash = row
        if verify_password(password, stored_hash):
            return True, user_id
        return False, "Špatné heslo."
    except Error as e:
        return False, f"Chyba DB: {e}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()

def get_user_stats(user_id):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
            SELECT character_class, MAX(points) AS best_points
            FROM scoreses
            WHERE user_id = %s
            GROUP BY character_class
            ORDER BY best_points DESC
        """
        cursor.execute(sql, (user_id,))
        return cursor.fetchall()
    except Error as e:
        print(f"Chyba při načítání statů: {e}")
        return []
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()