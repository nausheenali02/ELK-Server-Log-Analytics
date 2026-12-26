
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Reproducible dataset
random.seed(42)

OUTPUT_DIR = Path("dataset")
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "server_logs.json"

# Sample server endpoints
endpoints = [
    "/",
    "/login",
    "/register",
    "/products",
    "/products/101",
    "/products/102",
    "/cart",
    "/checkout",
    "/api/users",
    "/api/orders",
    "/api/payments",
    "/dashboard",
    "/admin",
]

methods = ["GET", "POST", "PUT", "DELETE"]

status_codes = [200, 201, 301, 400, 401, 403, 404, 429, 500, 502, 503]

status_weights = [55, 8, 3, 5, 4, 2, 10, 2, 6, 2, 3]

ips = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12",
    "10.0.0.15",
    "10.0.0.20",
    "172.16.0.5",
    "203.0.113.10",
    "198.51.100.20",
    "203.0.113.25",
]

user_agents = [
    "Mozilla/5.0 Chrome",
    "Mozilla/5.0 Safari",
    "Mozilla/5.0 Firefox",
    "PostmanRuntime/7.32",
    "Python-Requests/2.31",
]

# Generate 5,000 records over the previous 7 days
total_records = 5000
end_time = datetime.now(timezone.utc)

with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    for i in range(total_records):

        timestamp = end_time - timedelta(
            seconds=random.randint(0, 7 * 24 * 60 * 60)
        )

        status = random.choices(
            status_codes,
            weights=status_weights,
            k=1
        )[0]

        response_time = round(
            random.uniform(20, 2500), 2
        )

        # Simulate slower requests for server errors
        if status >= 500:
            response_time = round(
                random.uniform(1000, 5000), 2
            )

        log = {
            "@timestamp": timestamp.isoformat(),
            "ip_address": random.choice(ips),
            "method": random.choice(methods),
            "endpoint": random.choice(endpoints),
            "status_code": status,
            "response_time_ms": response_time,
            "user_agent": random.choice(user_agents),
            "bytes_sent": random.randint(500, 50000),
            "environment": random.choice(
                ["production", "staging"]
            ),
            "request_id": f"REQ-{i + 1:05d}"
        }

        file.write(json.dumps(log) + "\n")

print(f"Successfully generated {total_records} server logs.")
print(f"Dataset location: {OUTPUT_FILE.resolve()}")
