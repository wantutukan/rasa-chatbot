
import random
import mysql.connector


from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
from mysql.connector import Error

# ===============================
# DATABASE CONNECTION
# ===============================
def get_db():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="chatbot"
    )


# ===============================
# RESPONSE STYLE
# ===============================
def gaya_jawaban(text):

    return random.choice([
        text,
        text + " 😊",
        "Berikut informasinya:\n" + text
    ])


# ===============================
# SAVE CHAT LOG
# ===============================
def save_chat_log(
    user_message,
    bot_response,
    intent,
    confidence
):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chat_logs (
            user_message,
            bot_response,
            intent,
            confidence
        )
        VALUES (%s, %s, %s, %s)
    """, (
        user_message,
        bot_response,
        intent,
        confidence
    ))

    conn.commit()


# ===============================
# 1. LIST AKTIVITAS
# ===============================
class ActionGetAktivitas(Action):

    def name(self):
        return "action_get_aktivitas"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, judul
            FROM aktivitas
        """)

        data = cursor.fetchall()

        if not data:

            bot_response = "Tidak ada aktivitas tersedia."

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        text = "📋 Daftar Aktivitas:\n\n"

        for id_, judul in data:

            text += f"{id_}. {judul}\n"

        bot_response = gaya_jawaban(text)

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 2. DETAIL AKTIVITAS
# ===============================
class ActionGetDetail(Action):

    def name(self):
        return "action_get_detail"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower().strip()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                a.id,
                a.judul,
                a.tanggal,
                s.nama_mk,
                s.materi
            FROM aktivitas a
            JOIN silabus s
            ON a.silabus_id = s.id
        """)

        data = cursor.fetchall()

        for id_, judul, tanggal, nama_mk, materi in data:

            if (
                user_text == str(id_)
                or judul.lower() in user_text
            ):

                bot_response = f"""
📌 {judul}

📅 Tanggal:
{tanggal}

📚 Konsultasi:
{nama_mk}

📖 Materi:
{materi}
"""

                dispatcher.utter_message(
                    text=bot_response
                )

                save_chat_log(
                    user_text,
                    bot_response,
                    intent,
                    confidence
                )

                return []

        bot_response = "Detail aktivitas tidak ditemukan."

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 3. JADWAL AKTIVITAS
# ===============================
class ActionGetJadwal(Action):

    def name(self):
        return "action_get_jadwal"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT judul, tanggal
            FROM aktivitas
        """)

        data = cursor.fetchall()

        if not data:

            bot_response = "Tidak ada jadwal."

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        text = "📅 Jadwal Aktivitas:\n\n"

        for judul, tanggal in data:

            text += f"- {judul} | {tanggal}\n"

        bot_response = gaya_jawaban(text)

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 4. SILABUS
# ===============================
class ActionGetSilabus(Action):

    def name(self):
        return "action_get_silabus"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT nama_mk
            FROM silabus
        """)

        data = cursor.fetchall()

        if not data:

            bot_response = "Silabus belum tersedia."

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        text = "📚 Silabus:\n\n"

        for nama_mk in data:

            text += f"- {nama_mk[0]}\n"

        bot_response = text

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 5. BANTUAN / FAQ
# ===============================
class ActionGetBantuan(Action):

    def name(self):
        return "action_get_bantuan"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT pertanyaan, jawaban
            FROM panduan
        """)

        data = cursor.fetchall()

        best_match = None
        best_score = 0

        for pertanyaan, jawaban in data:

            q = pertanyaan.lower()

            score = 0

            for word in q.split():

                if word in user_text:
                    score += 1

            if score > best_score:

                best_score = score
                best_match = jawaban

        if best_match and best_score > 0:

            bot_response = best_match

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

        else:

            daftar = "\n".join(
                [f"- {d[0]}" for d in data]
            )

            bot_response = (
                "🛠️ Panduan tersedia:\n\n" + daftar
            )

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

        return []


# ===============================
# 6. GLOSARIUM / FITUR
# ===============================
class ActionGetFitur(Action):

    def name(self):
        return "action_get_fitur"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT istilah, deskripsi
            FROM glosarium
        """)

        data = cursor.fetchall()

        best_match = None
        best_score = 0

        for istilah, deskripsi in data:

            term = istilah.lower()

            score = 0

            if term in user_text:
                score += 3

            for word in term.split():

                if word in user_text:
                    score += 1

            if score > best_score:

                best_score = score
                best_match = deskripsi

        if best_match and best_score > 0:

            bot_response = best_match

            dispatcher.utter_message(
                text=bot_response
            )

        else:

            daftar = "\n".join(
                [f"- {d[0]}" for d in data]
            )

            bot_response = (
                "📖 Glosarium:\n\n" + daftar
            )

            dispatcher.utter_message(
                text=bot_response
            )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 7. SET SLOT TOPIK
# ===============================
class ActionSetTopik(Action):

    def name(self):
        return "action_set_topik"

    def run(self, dispatcher, tracker, domain):

        text = tracker.latest_message.get(
            "text", ""
        ).lower()

        if "kesehatan" in text:

            return [
                SlotSet("topik", "kesehatan")
            ]

        if "karir" in text:

            return [
                SlotSet("topik", "karir")
            ]

        return []


# ===============================
# 8. KONSULTASI
# ===============================
class ActionGetKonsultasi(Action):

    def name(self):
        return "action_get_konsultasi"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        topik = tracker.get_slot("topik")

        if not topik:

            bot_response = (
                "Kamu ingin konsultasi apa? (kesehatan / karir)"
            )

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        if topik == "karir":

            bot_response = (
                "Maaf, konsultasi karir belum tersedia 😊"
            )

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, judul
            FROM aktivitas
            WHERE konsultasi_id = 1
        """)

        data = cursor.fetchall()

        if not data:

            bot_response = (
                "Belum ada konsultasi tersedia."
            )

            dispatcher.utter_message(
                text=bot_response
            )

            save_chat_log(
                user_text,
                bot_response,
                intent,
                confidence
            )

            return []

        text = "💬 Konsultasi kesehatan tersedia:\n\n"

        for id_, judul in data:

            text += f"{id_}. {judul}\n"

        text += "\nSilakan pilih nomor aktivitas."

        bot_response = text

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []


# ===============================
# 9. FALLBACK LOGGER
# ===============================
class ActionFallbackLogger(Action):

    def name(self):
        return "action_fallback_logger"

    def run(self, dispatcher, tracker, domain):

        user_text = tracker.latest_message.get(
            "text", ""
        ).lower().strip()

        intent = tracker.latest_message.get(
            "intent", {}
        ).get("name")

        confidence = tracker.latest_message.get(
            "intent", {}
        ).get("confidence")

        if not user_text:
            return []

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, jumlah
            FROM pertanyaan_tidak_dikenali
            WHERE pertanyaan = %s
        """, (user_text,))

        data = cursor.fetchone()

        if data:

            id_, jumlah = data

            cursor.execute("""
                UPDATE pertanyaan_tidak_dikenali
                SET jumlah = %s
                WHERE id = %s
            """, (jumlah + 1, id_))

        else:

            cursor.execute("""
                INSERT INTO pertanyaan_tidak_dikenali (
                    pertanyaan
                )
                VALUES (%s)
            """, (user_text,))

        conn.commit()

        bot_response = (
            "Maaf, saya belum memahami pertanyaan itu 😊"
        )

        dispatcher.utter_message(
            text=bot_response
        )

        save_chat_log(
            user_text,
            bot_response,
            intent,
            confidence
        )

        return []