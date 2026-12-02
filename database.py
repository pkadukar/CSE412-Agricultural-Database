import psycopg2
import os
import getpass


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "/tmp"),
        port=os.getenv("DB_PORT", "8888"),
        database=os.getenv("DB_NAME", "agricultural_db"),
        user=os.getenv("DB_USER", getpass.getuser())
    )


# Test database connection
if __name__ == "__main__":
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM observation;")
        count = cursor.fetchone()[0]

        print("Database connected successfully!")
        print(f"Total observations: {count}")

        cursor.close()
        conn.close()

    except Exception as e:
        print("Connection failed:", e)