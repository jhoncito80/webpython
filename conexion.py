import os
import mysql.connector
from mysql.connector import Error


def create_connection():
    """Create and return a MySQL connection using environment variables.

    Environment variables used (with defaults):
    - DB_HOST (default: localhost)
    - DB_USER (default: root)
    - DB_PASSWORD (default: empty)
    - DB_NAME (default: lenguajesdos)
    - DB_PORT (default: 3306)
    """
    host = os.getenv('DB_HOST', 'localhost')
    user = os.getenv('DB_USER', 'root')
    password = os.getenv('DB_PASSWORD', '')
    database = os.getenv('DB_NAME', 'lenguajesdos')
    port = int(os.getenv('DB_PORT', '3306'))

    connection = None
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
        )
        print("Conexion exitosa a la base de datos")
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
    return connection