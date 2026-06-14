import psycopg
def get_connection():
    return psycopg.connect(
        dbname="learning_sql_db",
        user="postgres",
        password="",
        host="localhost",
        port=5432,
    )