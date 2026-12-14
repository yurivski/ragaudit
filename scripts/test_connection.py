import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_name = os.getenv("DB_NAME")

connection = None

try:
    with psycopg2.connect(
        host=db_host,
        port=db_port,
        user=db_user,
        password=db_password,
        dbname=db_name,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1;")
            print("Conectado com sucesso!")            

    cursor = connection.cursor()

    cursor.execute("SELECT 1")
    result = cursor.fetchone()
    print("Teste 1 (SELECT 1)", result)

    cursor.execute("SELECT extname FROM pg_extension WHERE extname = 'vector'")
    extension = cursor.fetchone()
    print("Teste 2 (extensão vector):", extension)

    cursor.execute(
        "SELECT table_name FROM information_schema.tables "
        "WHERE table_schema = 'public' ORDER BY table_name"
    )

    tables = cursor.fetchall()
    print("Teste 3 (tabelas):", tables)

    cursor.close()

except psycopg2.Error as erro:
    print("Falha ao conectar ou consultar:", erro)

finally:
    if connection is not None:
        connection.close()
        print("Conexão fechada.")
