import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="priyakrishna06",
        database="hotel_booking"
    )
