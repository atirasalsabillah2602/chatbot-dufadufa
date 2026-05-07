import json
import re

with open("dataset.json", "r", encoding="utf-8") as f:
    dataset = json.load(f)

def preprocessing(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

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
        return best_match["response"]
    else:
        return ("Maaf, saya belum memiliki informasi tentang itu. "
                "Silakan hubungi langsung Kantor Kelurahan Dufa-Dufa "
                "di jam kerja (Senin-Jumat, 08.00-14.00 WITA).")