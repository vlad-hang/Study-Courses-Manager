from courses import get_course_by_id
from students import get_student_by_id


#Не забыть в консольном меню сделать try/except
def enroll_student(conn, student_id, course_id):
    cur = conn.cursor()
    cur.execute("""
                INSERT INTO project_enrollments (student_id, course_id)
                VALUES (%s, %s);
            """,
            (student_id, course_id))
    cur.close()

#Не забыть в консольном меню сделать try/except
def cancel_enrollment(conn, student_id, course_id):
    cur = conn.cursor()
    cur.execute("""
                DELETE FROM project_enrollments
                WHERE student_id = %s AND course_id = %s;
            """,
            (student_id, course_id))
    if cur.rowcount == 0:
        print("Курс и студент с такими id не существуют")
        conn.rollback()
    else:
        conn.commit()
        print("Отменена запись студента на курс")
    cur.close()

def get_student_courses(conn, student_id):
    cur = conn.cursor()
    cur.execute("""
                SELECT course_id
                FROM project_enrollments
                WHERE student_id = %s;
            """,
            (student_id,))
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Студент с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Курсы студента:")
    for i in result:
        print(get_course_by_id(conn, i[0]))
    cur.close()

def get_course_students(conn, course_id):
    cur = conn.cursor()
    cur.execute("""
                SELECT student_id
                FROM project_enrollments
                WHERE course_id = %s;
            """,
            (course_id,))
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Курс с таким id не существует")
        conn.rollback()
    else:
        conn.commit()
        print("Студенты курса:")
    for i in result:
        print(get_student_by_id(conn, i[0]))
    cur.close()