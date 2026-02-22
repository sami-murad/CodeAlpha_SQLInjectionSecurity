import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="codealpha",
        password="alpha123",
        database="codealpha_security"
    )