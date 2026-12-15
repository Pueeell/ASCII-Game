import json
import math
import os


def get_name_data(name):
    unique_chars = sorted(
        list(set(char.upper() for char in name if char.isalpha()))
    )
    m_values = [ord(char) - ord("A") + 1 for char in unique_chars]
    digit_values = [(m - 1) % 10 for m in m_values]

    return {
        "name": name,
        "unique_chars": unique_chars,
        "m_values": m_values,
        "digit_values": digit_values,
        "sum_digits": sum(digit_values),
        "count": len(digit_values),
    }


def calculate_compatibility(people_data):
    if not people_data:
        return 0.0
    product_of_sums = 1
    product_of_counts = 1
    for p in people_data:
        product_of_sums *= p["sum_digits"]
        product_of_counts *= p["count"]
    if product_of_counts == 0:
        return 0.0
    raw_value = product_of_sums / product_of_counts
    n_people = len(people_data)
    max_possible_raw = 9**n_people
    ratio = raw_value / max_possible_raw
    stretched_score = math.sqrt(ratio) * 100.0
    return min(100.0, max(0.0, round(stretched_score, 2)))


def load_history(
    folder_name="more/synergy/data",
    filename="compatibility_history.json",
):
    filepath = os.path.join(folder_name, filename)
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def save_history(
    history,
    folder_name="more/synergy/data",
    filename="compatibility_history.json",
):
    os.makedirs(folder_name, exist_ok=True)
    filepath = os.path.join(folder_name, filename)
    with open(filepath, "w") as f:
        json.dump(history, f, indent=4)


def save_result(
    people_data,
    score,
    folder_name="more/synergy/data",
    filename="compatibility_history.json",
):
    record = {
        "names": [p["name"] for p in people_data],
        "compatibility_score": score,
        "breakdown": people_data,
    }
    history = load_history(folder_name, filename)
    history.append(record)
    save_history(history, folder_name, filename)