import json
import os
from datetime import datetime

LOG_FILE = "app.log"

def write_log(action, message, status="INFO"):
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "status": status,
        "message": message
    }

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as file:
            json.dump([log_entry], file, indent=4)
    else:
        with open(LOG_FILE, "r") as file:
            content = file.read().strip()
            logs = json.loads(content) if content else []

        logs.append(log_entry)

        with open(LOG_FILE, "w") as file:
            json.dump(logs, file, indent=4)
