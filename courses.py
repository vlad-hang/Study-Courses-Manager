#Не забыть в консольном меню сделать try/except
def create_course(conn, id, title, difficulty, duration_hours, price):
    cur = conn.cursor()
    cur.execute("""
                INSERT INTO project_courses (id, title, difficulty, duration_hours, price)
                VALUES (%s, %s, %s, %s, %s);
            """,
            (id, title, difficulty, duration_hours, price))
    cur.close()

def get_all_courses(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT id, title, difficulty, duration_hours, price
                FROM project_courses;
            """)
    result = cur.fetchall()
    listt = []
    if not listt:
        print("Нечего не найдено")
    else:
        print("Все курсы:")
    for i in result:
        listt.append(i)
    cur.close()
    return listt

def get_course_by_id(conn, course_id):
    cur = conn.cursor()
    cur.execute("""
                SELECT id, title, difficulty, duration_hours, price
                FROM project_courses
                WHERE id = %s;
            """,
            (course_id,))
    result = cur.fetchone()
    if cur.rowcount == 0:
        print("Курс с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Курс найден")
    cur.close()
    return result

#Не забыть в консольном меню сделать try/except
def update_course_price(conn, course_id, new_price):
    cur = conn.cursor()
    cur.execute("""
                UPDATE project_courses
                SET price = %s
                WHERE id = %s;
            """,
            (new_price, course_id))
    if cur.rowcount == 0:
        print("Курс с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("цена обновлена")
    cur.close()

#Не забыть в консольном меню сделать try/except
def deactivate_course(conn, course_id):
    cur = conn.cursor()
    cur.execute("""
                UPDATE project_courses
                SET active = false
                WHERE id = %s;
            """,
            (course_id,))
    if cur.rowcount == 0:
        print("Курс с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Курс деактивирован")
    cur.close()

#Не забыть в консольном меню сделать try/except
def delete_course(conn, course_id):
    cur = conn.cursor()
    cur.execute("""
                DELETE FROM project_courses
                WHERE id = %s;
            """,
            (course_id,))
    if cur.rowcount == 0:
        print("Курс с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Курс удалён")
    cur.close()