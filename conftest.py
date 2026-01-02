import pytest  # Importa el framework para hacer pruebas unitarias
import mysql.connector  # Importa el conector para comunicarse con MySQL

# Define una 'fixture', que es una función de preparación
# scope="session": se ejecuta solo una vez para todas las pruebas
# autouse=True: se ejecuta automáticamente sin llamarla en cada test
@pytest.fixture(scope="session", autouse=True)
def setup_database():
    # Establece la conexión con el servidor local
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin", # Aquí va la contraseña que acabas de verificar
    )
    cursor = conn.cursor() # Crea un cursor para enviar comandos SQL

    # Crea la base de datos si no existe todavía
    cursor.execute("CREATE DATABASE IF NOT EXISTS qa_testing")
    
    # Selecciona la base de datos para empezar a crear tablas dentro
    cursor.execute("USE qa_testing")
    
    # Crea la tabla 'users' con columnas para ID, nombre y email
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
    )
    """)
    
    conn.commit() # Guarda los cambios realizados
    conn.close()  # Cierra la conexión para liberar recursos