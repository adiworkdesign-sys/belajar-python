import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produk (
        id INTEGER PRIMARY KEY,
        nama TEXT,
        harga INTEGER,
        stok INTEGER
    )
""")

cursor.execute("INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)", ("Indomie", 25000, 100))
cursor.execute("INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)", ("Aqua 600ml", 5000, 200))
cursor.execute("INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)", ("Teh Botol", 8000, 50))

conn.commit()
print("Database produk siap")