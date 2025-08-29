import json
import os
import statistics

DATA_PATH = "data/statistics.json"

def save_statistics(game: str, result: dict):
    """
    O'yin natijalarini JSON faylga yozib qo'yish.
    """
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    stats = load_statistics()
    if game not in stats:
        stats[game] = []
    stats[game].append(result)
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=4)

def load_statistics():
    """
    JSON fayldan statistikani o'qish.
    """
    if not os.path.exists(DATA_PATH):
        return {}
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def analyze_game(game: str):
    """
    O'yinning statistik tahlilini qaytaradi.
    """
    stats = load_statistics()
    if game not in stats or len(stats[game]) == 0:
        return {"message": f"{game} uchun hali ma'lumot yo'q."}

    multipliers = [float(x.get("multiplier", 0)) for x in stats[game] if "multiplier" in x]
    avg = statistics.mean(multipliers) if multipliers else 0
    mx = max(multipliers) if multipliers else 0
    mn = min(multipliers) if multipliers else 0

    return {
        "message": f"{game} statistikasi:",
        "total_rounds": len(multipliers),
        "average_multiplier": round(avg, 2),
        "max_multiplier": mx,
        "min_multiplier": mn
    }
