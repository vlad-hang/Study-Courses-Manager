# Study Courses Manager

## Описание

Study Courses Manager — консольное Python-приложение для управления студентами, курсами и записями студентов на курсы.

Проект сделан как учебный мини-проект после изучения SQL, PostgreSQL и подключения Python к базе данных.

## Технологии

* Python
* PostgreSQL
* psycopg
* SQL
* DBeaver / psql

## Возможности

### Студенты

* показать всех студентов;
* добавить студента;
* найти студента по id;
* изменить email студента;
* деактивировать студента;
* удалить студента.

### Курсы

* показать все курсы;
* добавить курс;
* найти курс по id;
* изменить цену курса;
* деактивировать курс;
* удалить курс.

### Записи на курсы

* записать студента на курс;
* отменить запись студента на курс;
* показать курсы конкретного студента;
* показать студентов конкретного курса.

### Отчёты

* студенты и количество курсов у каждого;
* курсы и количество студентов на каждом курсе;
* курсы дороже средней цены;
* рейтинг курсов по цене;
* студенты без курсов.

## Структура проекта

```text
study_courses_manager/
│
├── main.py
├── db.py
├── students.py
├── courses.py
├── enrollments.py
├── reports.py
├── schema.sql
├── requirements.txt
├── .gitignore
└── README.md
```

## Таблицы базы данных

### project_students

Хранит студентов.

Поля:

* id
* full_name
* email
* age
* active
* created_at

### project_courses

Хранит курсы.

Поля:

* id
* title
* difficulty
* duration_hours
* price
* active
* created_at

### project_enrollments

Хранит записи студентов на курсы.

Поля:

* student_id
* course_id
* enrolled_at
* status

## Как запустить проект

1. Создать базу данных PostgreSQL или использовать существующую `learning_sql_db`.

2. Выполнить SQL из файла:

```text
schema.sql
```

3. Установить зависимости:

```bash
pip install -r requirements.txt
```

4. В файле `db.py` указать свои данные подключения к PostgreSQL.

5. Запустить проект:

```bash
python main.py
```

## Что закрепляет проект

Проект закрепляет:

* создание таблиц в PostgreSQL;
* PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, DEFAULT;
* CRUD-операции;
* параметризованные SQL-запросы;
* защиту от SQL injection;
* JOIN и LEFT JOIN;
* GROUP BY и COUNT;
* WITH;
* оконную функцию RANK;
* commit и rollback;
* обработку ошибок через try/except;
* разделение Python-проекта по файлам;
* работу Python с PostgreSQL через psycopg.

## Важно

Пароль от базы данных нельзя публиковать на GitHub.

Перед загрузкой проекта нужно убрать реальный пароль из `db.py` или вынести его в `.env`.
