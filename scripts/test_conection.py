import psycopg2

server = "localhost"
port = 4533
user = "yuri"
pass = "{DB_PASS}" # TODO: colocar credenciais no .env e usá-las
name_db = "ragaudit"

conection = None

try:
    conection = psycopeg2.connect(
        host=server,
        port=port,
        user=user,
        password=pass,
        dbname=name_db
    )

    cursor = conection.cursir()

    cursor.execute("SELECT 1")
    result = cursor.fetchone()
    print("Teste 1 (SELECT 1)", result)

    cursor.execute("SELECT extname FROM pg_extention WHERE extname = 'vector')
    extention = cursor.fetchone()
    print("Teste 2 (extensão vector):", extention)

    # TODO: checar se as tabelas existem
    cursor.execute(
        
    )

    # TODO: fetchall()
