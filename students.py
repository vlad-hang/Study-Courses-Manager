#Не забыть в консольном меню сделать try/except
def create_student(conn, id, full_name, email, age):
    cur = conn.cursor()
    cur.execute("""
                INSERT INTO project_students (id, full_name, email, age)
                VALUES (%s, %s, %s, %s);
            """,
            (id, full_name, email, age))
    cur.close()

def get_all_students(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT id, full_name, email, age
                FROM project_students;
            """)
    result = cur.fetchall()
    listt = []
    for i in result:
        listt.append(i)
    if not listt:
        print("Нечего не найдено")
    else:
        print("Все студенты:")
    cur.close()
    return listt

def get_student_by_id(conn, student_id):
    cur = conn.cursor()
    cur.execute("""
                SELECT id, full_name, email, age
                FROM project_students
                WHERE id = %s;
            """,
            (student_id,))
    result = cur.fetchone()
    if cur.rowcount == 0:
        print("Студент с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Студент найден")
    cur.close()
    return result

#Не забыть в консольном меню сделать try/except
def update_student_email(conn, student_id, new_email):
    cur = conn.cursor()
    cur.execute("""
                UPDATE project_students
                SET email = %s
                WHERE id = %s;
            """,
            (new_email, student_id))
    if cur.rowcount == 0:
        print("Студент с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Email обновлён")
    cur.close()

#Не забыть в консольном меню сделать try/except
def deactivate_student(conn, student_id):
    cur = conn.cursor()
    cur.execute("""
                UPDATE project_students
                SET active = false
                WHERE id = %s;
            """,
            (student_id,))
    if cur.rowcount == 0:
        print("Студент с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Студент деактивирован")
    cur.close()

#Не забыть в консольном меню сделать try/except
def delete_student(conn, student_id):
    cur = conn.cursor()
    cur.execute("""
                DELETE FROM project_students
                WHERE id = %s;
            """,
            (student_id,))
    if cur.rowcount == 0:
        print("Студент с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Студент удалён")
    cur.close()