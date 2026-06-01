import requests
import mysql.connector
from datetime import datetime

# =============================
# KONEKSI DATABASE
# =============================
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chatbot"
)

cursor = conn.cursor()

# =============================
# API CONFIG
# =============================
url = "https://etcc.intansc.com/webservice/rest/server.php"

params = {
    "wstoken": "63de20d3ef7e229a9ded7d22f10003c2",
    "wsfunction": "local_courseapi_get_learning_schedule",
    "moodlewsrestformat": "json",
    "perpage": 3
}

# =============================
# REQUEST API
# =============================
response = requests.get(url, params=params)
data = response.json()

# =============================
# INSERT DATA KE DATABASE
# =============================
for item in data.get("items", []):

    judul = item.get("name", "")
    deskripsi = item.get("description", "")

    # Konversi timestamp ke datetime MySQL
    timestamp = item.get("timestart", 0)

    if timestamp:
        tanggal = datetime.fromtimestamp(
            int(timestamp)
        ).strftime('%Y-%m-%d %H:%M:%S')
    else:
        tanggal = None

    # INSERT DATA
    cursor.execute("""
        INSERT INTO aktivitas
        (
            konsultasi_id,
            silabus_id,
            judul,
            deskripsi,
            tanggal,
            created_at,
            updated_at
        )
        VALUES (%s, %s, %s, %s, %s, NOW(), NOW())
    """, (
        1,  # konsultasi_id default
        1,  # silabus_id default
        judul,
        deskripsi,
        tanggal
    ))

# =============================
# SIMPAN & CLOSE
# =============================
conn.commit()

cursor.close()
conn.close()

print("✅ Data aktivitas berhasil diambil dari API dan disimpan!")