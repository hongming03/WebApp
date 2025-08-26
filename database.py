import mysql.connector

config = {
    'user' : 'root',
    'password' : 'AnimentalBlue10',
    'host' : 'localhost',
    'database' : 'log'
}

db = mysql.connector.connect(**config)
cursor = db.cursor()
