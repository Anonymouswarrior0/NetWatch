import os
import re
import socket
import subprocess
import time
import shutil


def check_devices():
    results = []

    cloud_mode = (
        os.environ.get("NETWATCH_MODE") == "cloud"
        or shutil.which("ping") is None
    )

    if cloud_mode:
        targets = [
            ("Cloud Server", "127.0.0.1",
             int(os.environ.get("PORT", "10000"))),
            ("Google TCP 443", "8.8.8.8", 443),
            ("Cloudflare TCP 443", "1.1.1.1", 443)
        ]

        for name, ip, port in targets:
            try:
                start = time.perf_counter()

                with socket.create_connection(
                    (ip, port), timeout=2
                ):
                    elapsed = (
                        time.perf_counter() - start
                    ) * 1000

                status = "ONLINE"
                latency = f"{elapsed:.3f} ms"

            except OSError:
                status = "NO RESPONSE"
                latency = "N/A"

            results.append({
                "name": name,
                "ip": ip,
                "status": status,
                "latency": latency
            })

    else:
        devices = {
            "MacBook Air": "127.0.0.1",
            "Google DNS": "8.8.8.8",
            "Cloudflare DNS": "1.1.1.1"
        }

        for name, ip in devices.items():
            status = "NO RESPONSE"
            latency = "N/A"

            try:
                result = subprocess.run(
                    ["ping", "-c", "1", ip],
                    capture_output=True,
                    text=True,
                    timeout=3
                )

                if result.returncode == 0:
                    status = "ONLINE"

                    match = re.search(
                        r"time=([\d.]+)",
                        result.stdout
                    )

                    if match:
                        latency = match.group(1) + " ms"

            except (OSError, subprocess.TimeoutExpired):
                pass

            results.append({
                "name": name,
                "ip": ip,
                "status": status,
                "latency": latency
            })

    return results