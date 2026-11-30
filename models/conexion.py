import mysql.connector
import os


def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD", ""),
        database="miniso_citas_db"
    )

    return conexion