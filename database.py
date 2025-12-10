import sqlite3

connection = sqlite3.connect("chaters.db", check_same_thread=False)

cursor = connection.cursor()

# Creating the the chaterstable
cursor.execute("""CREATE TABLE IF NOT EXISTS users 
               (
               id PRIMARY KEY AUTOINCREMENT,
               first_name TEXT NOT NULL,
               room TEXT NOT NULL
               )
""")

# Function for inserting users
def insert_user(first_name, room):
    cursor.execute("INSERT INTO users (first_name, room) VALUES (?, ?)", (first_name, room))
    connection.commit()

def get_user():
    users = cursor.execute("SELECT * FROM users").fetchall()
    for user in users:
        print(user)