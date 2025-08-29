import mysql.connector
from mysql.connector import Error
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

def get_connection():
    """
    MySQL bazasiga ulanishni qaytaradi.
    """
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"MySQL ulanishida xatolik: {e}")
        return None

def execute_query(query, params=None):
    """
    INSERT/UPDATE/DELETE so'rovlarni bajaradi.
    """
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            cursor.close()
        except Error as e:
            print(f"So'rov bajarishda xatolik: {e}")
        finally:
            conn.close()

def fetch_query(query, params=None):
    """
    SELECT so'rovlarni bajaradi va natijani qaytaradi.
    """
    conn = get_connection()
    result = None
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, params)
            result = cursor.fetchall()
            cursor.close()
        except Error as e:
            print(f"So'rov bajarishda xatolik: {e}")
        finally:
            conn.close()
    return result
