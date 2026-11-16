import json
import os
import socket
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen


def main():
    host = os.environ.get("API_HOST", "api")
    port = int(os.environ.get("API_PORT", "8000"))
    path = sys.argv[1] if len(sys.argv) > 1 else "/"
    url = f"http://{host}:{port}{path}"

    try:
        address = socket.gethostbyname(host)
    except OSError as exc:
        print(f"Could not resolve {host}: {exc}")
        return 1

    print(f"{host} resolved to {address}")

    for attempt in range(1, 6):
        try:
            with urlopen(url, timeout=2) as response:
                payload = json.loads(response.read().decode("utf-8"))
                print(f"HTTP {response.status}")
                print(json.dumps(payload, indent=2))
                return 0
        except URLError as exc:
            print(f"Request attempt {attempt} failed: {exc.reason}")
            if attempt < 5:
                time.sleep(1)

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
