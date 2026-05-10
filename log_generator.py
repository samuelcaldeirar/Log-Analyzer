import time
import random
from datetime import datetime

EVENTS = [
    {"type": "INFO", "message": "Acesso autorizado!", "weight": 70},
    {"type": "WARNING", "message": "Tentativa de acesso suspeita.", "weight": 15},
    {"type": "ERROR", "message": "Falha na autenticação.", "weight": 25},
    {"type": "INFO", "message": "Usuário desconectado.", "weight": 50},
    {"type": "CRITICAL", "message": "Ataque de Força Bruta detectado!", "weight": 5},
    {"type": "CRITICAL", "message": "Vulnerabilidade de SQL Injection.", "weight": 5}
]

def generate_ip():
    return f"{random.randint(10, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"

def generate_log_entry():
    with open("system.log", "a") as log_file:
        while True:
            event = random.choices(EVENTS, weights=[e["weight"] for e in EVENTS]) [0]
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ip_adress = generate_ip()

            log_line = f"[{timestamp}] [{event['type']}] [IP: {ip_adress}] - {event['message']}\n"
            log_file.write(log_line)
            log_file.flush()

            print(f"Log gerado: {log_line.strip()}")
            time.sleep(random.uniform(0.5, 1.5))

if __name__ == "__main__":
    print("Iniciando gerador de logs...")
    generate_log_entry()