import sqlite3
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # baca file .env
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def tanya_bot(pertanyaan):
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produk")
    semua_produk = cursor.fetchall()
    conn.close()
    
    context = "Data produk yang tersedia:\n"
    for produk in semua_produk:
        context += f"- {produk[1]}: Rp {produk[2]}, stok {produk[3]}\n"
    
    prompt = f"{context}\nBerdasarkan data di atas, jawab pertanyaan customer ini: {pertanyaan}"
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text

print(tanya_bot("Stok Aqua masih ada ga?"))
print(tanya_bot("Produk apa aja yang dijual?"))
print(tanya_bot("Ada barang yang harganya di bawah 10000?"))