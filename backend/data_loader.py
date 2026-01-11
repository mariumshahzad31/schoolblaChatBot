import json
import os


def load_data():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    data_path = os.path.join(base_dir, "data.json")
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)
