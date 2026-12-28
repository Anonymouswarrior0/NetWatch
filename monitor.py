import subprocess
import re

devices = {
    "MacBook Air": "127.0.0.1",
    "Google DNS": "8.8.8.8",
    "Cloudflare DNS": "1.1.1.1"
}

def check_devices():
    results = []

    for name, ip in devices.items():
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1000", ip],
            capture_output=True,
            text=True
        )

        status = "ONLINE" if result.returncode == 0 else "NO RESPONSE"

        match = re.search(r"time=([\d.]+)", result.stdout)
        latency = match.group(1) + " ms" if match else "N/A"

        results.append({
            "name": name,
            "ip": ip,
            "status": status,
            "latency": latency
        })

    return results