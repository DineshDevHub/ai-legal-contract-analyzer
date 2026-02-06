import json, datetime

def log_audit(data):
    with open("audit_log.json", "a") as f:
        entry = {
            "time": str(datetime.datetime.now()),
            "data": data
        }
        f.write(json.dumps(entry) + "\n")
