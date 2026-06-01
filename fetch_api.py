import requests
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chatbot"
)

cursor = conn.cursor()

url = "https://etcc.intansc.com/webservice/rest/server.php"

params = {
    "wstoken": "63de20d3ef7e229a9ded7d22f10003c2",
    "wsfunction": "local_courseapi_get_glossary_documents",
    "moodlewsrestformat": "json",
    "category": "forum"
}

response = requests.get(url, params=params)
data = response.json()

items = data["items"]

for item in items:
    istilah = item.get("term", "")
    deskripsi = item.get("content", "")

    cursor.execute("""
        INSERT INTO glosarium (istilah, deskripsi)
        VALUES (%s, %s)
    """, (istilah, deskripsi))

conn.commit()

print("Data glosarium berhasil masuk!")
