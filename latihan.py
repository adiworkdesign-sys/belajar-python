import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("INSERT INTO users (nama, umur) VALUES (?, ?)", ("Adi", 23))
cursor.execute("INSERT INTO users (nama, umur) VALUES (?, ?)", ("Budi", 25))

conn.commit()
print("Data berhasil dimasukkan")

cursor.execute("SELECT * FROM users")
hasil = cursor.fetchall()

cursor.execute("UPDATE users SET umur = 24 WHERE nama = 'Adi'")
conn.commit()

cursor.execute("DELETE FROM users WHERE nama = 'Budi'")
conn.commit()