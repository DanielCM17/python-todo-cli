import json, os

BASE_DIR = os.path.join(os.path.expanduser("~"), ".todo_cli")

# create directory if it doesn't exist
os.makedirs(BASE_DIR, exist_ok=True)

STATE_FILE = os.path.join(BASE_DIR, "state.json")

def load_state():
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def save_state(tasks):
    with open(STATE_FILE, "w") as f:
        json.dump(tasks, f, indent=4)