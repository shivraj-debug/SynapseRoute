import json
import os
from datetime import datetime

LOG_FILE = "logs/query_logs.json"


def log_query(query: str, route: str, answer: str):
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "query": query,
        "route": route,
        "answer": answer
    }

    # If file doesn't exist, create it with empty list
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([], f)

    # Load existing logs
    with open(LOG_FILE, "r") as f:
        try:
            logs = json.load(f)
        except json.JSONDecodeError:
            logs = []

    # Append new log
    logs.append(log_entry)

    # Save back
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)
