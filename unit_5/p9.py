'''9. Write a program to connect Python with a
database and execute SQL queries.'''

import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS college")

con.close()