from config.db import get_connection

def add_student(student):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO students (roll_no, name, course, year, email)
            VALUES (%s,%s,%s,%s,%s)
        """, student)
        conn.commit()
    finally:
        conn.close()

def update_student(student):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
            UPDATE students
            SET name=%s, course=%s, year=%s, email=%s
            WHERE roll_no=%s
        """, student)
        conn.commit()
    finally:
        conn.close()
