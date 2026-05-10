from dotenv import load_dotenv
load_dotenv()

import json
import re
import os
from twilio.rest import Client

# Twilio credentials
ACCOUNT_SID = os.environ.get("ACCOUNT_SID", "ACa2a6253d2dea6fdf4f75df2e65ec3d61")
AUTH_TOKEN = os.environ.get("AUTH_TOKEN", "24a995c527ddc9aa1a7e6b636c151c62")
TWILIO_WA_NUMBER = 'whatsapp:+14155238886'
KELURAHAN_WA_NUMBER = 'whatsapp:+6285314721355'

# Load dataset
with open("dataset.json", "r", encoding="utf-8") as f:
    dataset = json.load(f)

def preprocessing(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def kirim_wa_aspirasi(pesan_user):
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        client.messages.create(
            from_=TWILIO_WA_NUMBER,
            to=KELURAHAN_WA_NUMBER,
            body=(
                f"📬 *ASPIRASI BARU MASUK!*\n\n"
                f"💬 Pesan:\n{pesan_user}\n\n"
                f"_Dikirim otomatis dari Chatbot Kelurahan Dufa-Dufa_"
            )
        )
    except Exception as e:
        print(f"Gagal kirim WA: {e}")

def get_response(user_input):
    clean_input = preprocessing(user_input)

    best_match = None
    best_score = 0

    for intent_data in dataset:
        score = 0
        for keyword in intent_data["keywords"]:
            if keyword in clean_input:
                score += 1
        if score > best_score:
            best_score = score
            best_match = intent_data

    if best_match and best_score > 0:
        if best_match["intent"] == "aspirasi":
            kirim_wa_aspirasi(user_input)
        return best_match["response"]
    else:
        return (
            "Maaf, saya belum bisa menjawab pertanyaan tersebut 🙏\n\n"
            "Saya hanya dapat membantu informasi seputar:\n"
            "- Pembuatan KTP / KK\n"
            "- Surat pengantar\n"
            "- Jam operasional kantor\n"
            "- Kegiatan kelurahan\n"
            "- Penyampaian aspirasi\n\n"
            "Untuk pertanyaan lainnya, silakan hubungi langsung\n"
            "📍 Kantor Kelurahan Dufa-Dufa\n"
            "🕐 Senin–Jumat, 08.00–14.00 WITA"
        )