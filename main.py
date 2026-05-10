import json
import re
import os
from collections import Counter, deque


LOG_FILE = "system.log"
OUTPUT_FILE = "dashboard_data.json"


pattern = re.compile(r"\[(.*?)\] \[(.*?)\] \[IP: (.*?)\] - (.*)")

def log_analyzer():
    
    if not os.path.exists(LOG_FILE):
        print("Arquivo não encontrado.")
        return
    
    stats = {
        "total_events": 0,
        "critical_alerts": 0,
        "recent_alerts": [],
        "threat_level": "Low",
        "ip_activity": []
    }

    ips = Counter()

    recent_alerts = deque(maxlen=5)

    with open(LOG_FILE, "r") as log_file:
        for line in log_file:
            stats["total_events"] +=1

            match = pattern.search(line)
            if match:
                timestamp, level, ip, message = match.groups()
                ips[ip] += 1

                if level == "CRITICAL":
                    stats["critical_alerts"] += 1
                    recent_alerts.append({
                        "time": timestamp,
                        "ip": ip, 
                        "message": message
                    })


    top_ips = ips.most_common(3)
    stats["ip_activity"] = [{"ip": ip, "count": count} for ip, count in top_ips]
    stats["recent_alerts"] = list(recent_alerts)

    if stats["critical_alerts"] > 20:
        stats["threat_level"] = "HIGH"
    elif stats["critical_alerts"] > 10:
        stats["threat_level"] = "MEDIUM"

    with open(OUTPUT_FILE, "w") as json_file:
        json.dump(stats, json_file, indent=4)
    print(f"Dashboard atualizado: {OUTPUT_FILE}")

if __name__ == "__main__":
    log_analyzer()