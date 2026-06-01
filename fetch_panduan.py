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
    "wsfunction": "local_courseapi_get_helpdesk_guides",
    "moodlewsrestformat": "json",
    "perpage": 3
}

response = requests.get(url, params=params)
data = response.json()

for item in data.get("items", []):
    pertanyaan = item.get("title", "")
    jawaban = item.get("content", "")

    cursor.execute("""
        INSERT INTO panduan (pertanyaan, jawaban)
        VALUES (%s, %s)
    """, (pertanyaan, jawaban))

conn.commit()
print("Panduan teknis berhasil dimasukkan!")
