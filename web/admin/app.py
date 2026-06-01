from flask import Flask, render_template, send_from_directory, jsonify, request
import mysql.connector

# =========================
# FLASK APP
# =========================
app = Flask(__name__, template_folder=".")

# =========================
# STATIC FILES
# =========================

@app.route('/styleAdmin.css')
def style_css():
    return send_from_directory('.', 'styleAdmin.css')

@app.route('/admin.js')
def admin_js():
    return send_from_directory('.', 'admin.js')

@app.route('/botAdmin.png')
def bot_image():
    return send_from_directory('.', 'botAdmin.png')


# =========================
# DATABASE CONNECTION
# =========================
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="chatbot"
    )


# =========================
# DASHBOARD (SERVER RENDER)
# =========================
@app.route("/")
def dashboard():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM chat_logs")
    total_chat = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pertanyaan_tidak_dikenali")
    total_fallback = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM panduan")
    total_faq = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(confidence) FROM chat_logs")
    confidence = cursor.fetchone()[0]

    if confidence is None:
        confidence = 0

    confidence = round(confidence * 100, 1)

    cursor.execute("""
        SELECT pertanyaan, jumlah
        FROM pertanyaan_tidak_dikenali
        ORDER BY jumlah DESC
        LIMIT 10
    """)

    fallback_questions = cursor.fetchall()

    conn.close()

    return render_template(
        "admin.html",
        total_chat=total_chat,
        total_fallback=total_fallback,
        total_faq=total_faq,
        confidence=confidence,
        fallback_questions=fallback_questions
    )


# =========================
# FALLBACK API
# =========================
@app.route("/api/fallback")
def api_fallback():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT pertanyaan, jumlah
        FROM pertanyaan_tidak_dikenali
        ORDER BY jumlah DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})


@app.route("/api/fallback/delete", methods=["POST"])
def delete_fallback():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM pertanyaan_tidak_dikenali
        WHERE pertanyaan=%s
    """, (data["pertanyaan"],))

    conn.commit()
    conn.close()

    return {"message": "deleted"}


# =========================
# CHAT LOGS API
# =========================
@app.route("/api/chatlogs")
def api_chatlogs():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_message, bot_response, confidence, created_at
        FROM chat_logs
        ORDER BY id DESC
        LIMIT 50
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})


# =========================
# FAQ (CRUD)
# =========================

@app.route("/api/faq")
def get_faq():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, pertanyaan, jawaban
        FROM panduan
        ORDER BY id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})


@app.route("/api/faq/add", methods=["POST"])
def add_faq():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO panduan (pertanyaan, jawaban)
        VALUES (%s, %s)
    """, (data["pertanyaan"], data["jawaban"]))

    conn.commit()
    conn.close()

    return {"message": "success"}


@app.route("/api/faq/update/<int:id>", methods=["POST"])
def update_faq(id):

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE panduan
        SET pertanyaan=%s, jawaban=%s
        WHERE id=%s
    """, (data["pertanyaan"], data["jawaban"], id))

    conn.commit()
    conn.close()

    return {"message": "updated"}


@app.route("/api/faq/delete/<int:id>")
def delete_faq(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM panduan
        WHERE id=%s
    """, (id,))

    conn.commit()
    conn.close()

    return {"message": "deleted"}


# =========================
# GLOSARIUM (CRUD)
# =========================

@app.route("/api/glosarium")
def get_glosarium():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, istilah, deskripsi
        FROM glosarium
        ORDER BY id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})


@app.route("/api/glosarium/add", methods=["POST"])
def add_glosarium():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO glosarium (istilah, deskripsi)
        VALUES (%s, %s)
    """, (data["istilah"], data["deskripsi"]))

    conn.commit()
    conn.close()

    return {"message": "success"}


@app.route("/api/glosarium/update/<int:id>", methods=["POST"])
def update_glosarium(id):

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE glosarium
        SET istilah=%s, deskripsi=%s
        WHERE id=%s
    """, (data["istilah"], data["deskripsi"], id))

    conn.commit()
    conn.close()

    return {"message": "updated"}


@app.route("/api/glosarium/delete/<int:id>")
def delete_glosarium(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM glosarium
        WHERE id=%s
    """, (id,))

    conn.commit()
    conn.close()

    return {"message": "deleted"}


# =========================
# SILABUS (CRUD)
# =========================

@app.route("/api/silabus")
def get_silabus():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nama_mk, materi
        FROM silabus
        ORDER BY id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})


@app.route("/api/silabus/add", methods=["POST"])
def add_silabus():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO silabus (nama_mk, materi)
        VALUES (%s, %s)
    """, (data["nama_mk"], data["materi"]))

    conn.commit()
    conn.close()

    return {"message": "success"}


@app.route("/api/silabus/update/<int:id>", methods=["POST"])
def update_silabus(id):

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE silabus
        SET nama_mk=%s, materi=%s
        WHERE id=%s
    """, (data["nama_mk"], data["materi"], id))

    conn.commit()
    conn.close()

    return {"message": "updated"}


@app.route("/api/silabus/delete/<int:id>")
def delete_silabus(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM silabus
        WHERE id=%s
    """, (id,))

    conn.commit()
    conn.close()

    return {"message": "deleted"}



# =========================
# KONSULTASI (CRUD)
# =========================

@app.route("/api/konsultasi")
def get_konsultasi():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nama_konsultasi
        FROM konsultasi
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return jsonify({"data": data})


@app.route("/api/konsultasi/add", methods=["POST"])
def add_konsultasi():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO konsultasi (nama_konsultasi)
        VALUES (%s)
    """, (
        data["nama_konsultasi"],
    ))

    conn.commit()
    conn.close()

    return {"message": "success"}


@app.route("/api/konsultasi/update/<int:id>", methods=["POST"])
def update_konsultasi(id):

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE konsultasi
        SET nama_konsultasi=%s
        WHERE id=%s
    """, (
        data["nama_konsultasi"],
        id
    ))

    conn.commit()
    conn.close()

    return {"message": "updated"}


@app.route("/api/konsultasi/delete/<int:id>")
def delete_konsultasi(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM konsultasi
        WHERE id=%s
    """, (id,))

    conn.commit()
    conn.close()

    return {"message": "deleted"}


# =========================
# AKTIVITAS (CRUD + JOIN READ)
# =========================

@app.route("/api/aktivitas")
def get_aktivitas():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT 
        a.id,
        a.judul,
        a.deskripsi,
        a.tanggal,
        s.nama_mk,
        k.nama_konsultasi,
        a.silabus_id,
        a.konsultasi_id
    FROM aktivitas a
    LEFT JOIN silabus s ON a.silabus_id = s.id
    LEFT JOIN konsultasi k ON a.konsultasi_id = k.id
    ORDER BY a.id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return jsonify({"data": data})

@app.route("/api/aktivitas/add", methods=["POST"])
def add_aktivitas():

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO aktivitas 
        (judul, deskripsi, tanggal, silabus_id, konsultasi_id)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data["judul"],
        data["deskripsi"],
        data["tanggal"],
        data["silabus_id"],
        data["konsultasi_id"]
    ))

    conn.commit()
    conn.close()

    return {"message": "success"}


@app.route("/api/aktivitas/update/<int:id>", methods=["POST"])
def update_aktivitas(id):

    data = request.json

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE aktivitas
        SET judul=%s,
            deskripsi=%s,
            tanggal=%s,
            silabus_id=%s,
            konsultasi_id=%s
        WHERE id=%s
    """, (
        data["judul"],
        data["deskripsi"],
        data["tanggal"],
        data["silabus_id"],
        data["konsultasi_id"],
        id
    ))

    conn.commit()
    conn.close()

    return {"message": "updated"}


@app.route("/api/aktivitas/delete/<int:id>")
def delete_aktivitas(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM aktivitas
        WHERE id=%s
    """, (id,))

    conn.commit()
    conn.close()

    return {"message": "deleted"}


# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)