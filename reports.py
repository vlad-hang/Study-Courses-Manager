def get_students_courses_count(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT
                    project_students.id AS student_id,
                    project_students.full_name AS student_name,
                    project_students.email AS student_email,
                    project_students.age AS student_age,
                    COUNT(project_courses.id) AS course_count
                FROM project_students
                LEFT JOIN project_enrollments
                ON project_enrollments.student_id = project_students.id
                LEFT JOIN project_courses
                ON project_enrollments.course_id = project_courses.id
                GROUP BY project_students.id, project_students.full_name;
            """)
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Студентов нет")
    else:
        print("Студенты и кол-во курсов:")
    for i in result:
        print(i)
    cur.close()

def get_courses_students_count(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT
                    project_courses.id AS course_id,
                    project_courses.title AS course_title,
                    project_courses.difficulty AS course_difficulty,
                    project_courses.duration_hours AS course_duration_hours,
                    project_courses.price AS course_price,
                    COUNT(project_students.id) AS student_count
                FROM project_courses
                LEFT JOIN project_enrollments
                ON project_enrollments.course_id = project_courses.id
                LEFT JOIN project_students
                ON project_enrollments.student_id = project_students.id
                GROUP BY project_courses.id, project_courses.title;
            """)
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Курсов нет")
    else:
        print("Курсы и кол-во студентов:")
    for i in result:
        print(i)
    cur.close()

def get_courses_above_average_price(conn):
    cur = conn.cursor()
    cur.execute("""
                WITH avg_price_data AS (
                    SELECT AVG(price) AS avg_price
                    FROM project_courses
                )
                SELECT
                    project_courses.id AS course_id,
                    project_courses.title AS course_title,
                    project_courses.difficulty AS course_difficulty,
                    project_courses.duration_hours AS course_duration_hours,
                    project_courses.price AS course_price,
                    avg_price_data.avg_price AS avg_price
                FROM project_courses, avg_price_data
                WHERE project_courses.price > avg_price_data.avg_price
                GROUP BY project_courses.id, project_courses.title, avg_price_data.avg_price;
            """)
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Курсов нет")
    else:
        print("курсы дороже средней цены:")
    for i in result:
        print(i)
    cur.close()

def get_courses_price_rank(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT
                    id,
                    title,
                    difficulty,
                    duration_hours,
                    price,
                    RANK() OVER(ORDER BY price DESC) AS rank_price
                FROM project_courses;
            """)
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Курсов нет")
    else:
        print("рейтинг курсов по цене:")
    for i in result:
        print(i)
    cur.close()

def get_students_without_courses(conn):
    cur = conn.cursor()
    cur.execute("""
                SELECT
                    project_students.id AS student_id,
                    project_students.full_name AS student_name,
                    project_students.email AS student_email,
                    project_students.age AS student_age
                FROM project_students
                LEFT JOIN project_enrollments
                ON project_enrollments.student_id = project_students.id
                WHERE project_enrollments.student_id IS NULL;
            """)
    result = cur.fetchall()
    if cur.rowcount == 0:
        print("Студентов нет")
    else:
        print("студенты без курсов:")
    for i in result:
        print(i)
    cur.close()