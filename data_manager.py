import json
# FILE_NAME = "data.json"

def load_data():
    try:
        with open("data.json", "r") as f:
            age_data = json.load(f)
        return age_data
    except (FileNotFoundError, json.JSONDecodeError): ## prevent file to crash if the file is empty or broken
        # age_data = []
        return []


def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)


def reset_data():
    return []

# when the code was combined, then we used this code
# age_data.clear()
#     print("Data has been reset successfully")
#     with open("data.json", "w") as f:
#         json.dump(age_data, f, indent = 4)