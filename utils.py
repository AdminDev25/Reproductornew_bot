import json
import os

DATA_FILE = "data/admin_data.json"

def save_admin_data(data: dict):
    """
    Admin ma'lumotlarini JSON faylga saqlash.
    Agar data None bo'lsa, fayl tozalanadi.
    """
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if data is None:
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
    else:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

def get_admin_data():
    """
    Saqlangan admin ma'lumotlarini JSON fayldan o'qish.
    Agar ma'lumot mavjud bo'lmasa, None qaytaradi.
    """
    if not os.path.exists(DATA_FILE):
        return None
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def is_admin(user_id: int, admin_id: int):
    """
    Foydalanuvchi admin ekanligini tekshiradi.
    """
    return str(user_id) == str(admin_id)
