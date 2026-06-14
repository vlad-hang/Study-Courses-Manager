from db import get_connection
from students import *
from courses import *
from enrollments import *
from reports import *


conn = get_connection()

while True:
    print(
        "1 - Показать всех студентов\n" \
        "2 - Добавить студента\n" \
        "3 - Найти студента по id\n" \
        "4 - Изменить email студента\n" \
        "5 - Деактивировать студента\n" \
        "6 - Удалить студента\n\n" \
        "7 - Показать все курсы\n" \
        "8 - Добавить курс\n" \
        "9 - Найти курс по id\n" \
        "10 - Изменить цену курса\n" \
        "11 - Деактивировать курс\n" \
        "12 - Удалить курс\n\n" \
        "13 - Записать студента на курс\n" \
        "14 - Отменить запись студента на курс\n" \
        "15 - Показать курсы студента\n" \
        "16 - Показать студентов курса\n\n" \
        "17 - Отчёт: студенты и количество курсов\n" \
        "18 - Отчёт: курсы и количество студентов\n" \
        "19 - Отчёт: курсы дороже средней цены\n" \
        "20 - Отчёт: рейтинг курсов по цене\n" \
        "21 - Отчёт: студенты без курсов\n\n" \
        "0 - Выход"
        )
    
    try:
        command = int(input("Введите команду: "))
    except ValueError:
        print("Введена неверная команда")
    else:
        if command == 1:
            result = get_all_students(conn)    
            for i in result:
                print(i)
        elif command == 2:
            try:
                id = input("Введите id студента: ")
                full_name = input("Введите имя студента: ")
                email = input("Введите почту для студента: ")
                age = input("Введите возраст студента: ")
                create_student(conn, id, full_name, email, age)
                conn.commit()
                print("Студент успешно добавлен")
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 3:
            try:
                student_id = int(input("Введите id студента: "))
            except ValueError:
                print("Такого id не существует")
                continue
            result = get_student_by_id(conn, student_id)
            print(result)
        elif command == 4:
            try:
                student_id = int(input("Введите id студента: "))
                new_email = input("Введите новую почту для студента: ")
                update_student_email(conn, student_id, new_email)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 5:
            try:
                student_id = int(input("Введите id студента: "))
                deactivate_student(conn, student_id)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 6:
            try:
                student_id = int(input("Введите id студента: "))
                delete_student(conn, student_id)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 7:
            result = get_all_courses(conn)    
            for i in result:
                print(i)
        elif command == 8:
            try:
                id = input("Введите id курса: ")
                title = input("Введите название курса: ")
                difficulty = input("Введите сложность курса: ")
                duration_hours = input("Введите кол-во часов курса: ")
                price = input("Введите стоимость курса: ")
                create_course(conn, id, title, difficulty, duration_hours, price)
                conn.commit()
                print("Курс успешно добавлен")
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 9:
            try:
                course_id = int(input("Введите id курса: "))
            except ValueError:
                print("Такого id не существует")
                continue
            result = get_course_by_id(conn, course_id)
            print(result)
        elif command == 10:
            try:
                course_id = int(input("Введите id курса: "))
                new_price = input("Введите новую стоимость курса: ")
                update_course_price(conn, course_id, new_price)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 11:
            try:
                course_id = int(input("Введите id курса: "))
                deactivate_course(conn, course_id)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 12:
            try:
                course_id = int(input("Введите id курса: "))
                delete_course(conn, course_id)
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 13:
            try:
                student_id = int(input("Введите id студента: "))
                course_id = int(input("Введите id курса: "))
            except ValueError:
                print("Введён не верный id")
                continue
            try:
                enroll_student(conn, student_id, course_id)
                print("Студент записан на курс")
                conn.commit()
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 14:
            try:
                student_id = int(input("Введите id студента: "))
                course_id = int(input("Введите id курса: "))
            except ValueError:
                print("Введён не верный id")
                continue
            try:
                cancel_enrollment(conn, student_id, course_id)
                conn.commit()
            except Exception as error:
                conn.rollback()
                print("Ошибка:", error)
        elif command == 15:
            try:
                student_id = int(input("Введите id студента: "))
            except ValueError:
                print("Введён не верный id")
                continue
            get_student_courses(conn, student_id)
        elif command == 16:
            try:
                course_id = int(input("Введите id курса: "))
            except ValueError:
                print("Введён не верный id")
                continue
            get_course_students(conn, course_id)
        elif command == 17:
            get_students_courses_count(conn)   
        elif command == 18:
            get_courses_students_count(conn)   
        elif command == 19:
            get_courses_above_average_price(conn)   
        elif command == 20:
            get_courses_price_rank(conn)
        elif command == 21:
            get_students_without_courses(conn)
        elif command == 0:
            conn.close()
            break
        else:
            print("Такой команды не существует")