import json
import os
import sys
import time
import urllib.error
import urllib.request

url = os.getenv("GATEWAY", "http://gateway:8000")

for _ in range(20):
    try:
        with urllib.request.urlopen(url + "/api/inventory", timeout=4) as response:
            data = json.load(response)
        if data["backend"] == sys.argv[1]:
            print(f"Verified {data['backend']} : {data['status']}")
            break
    except (urllib.error.URLError, TimeoutError):
        pass
    time.sleep(0.4)
else:
    raise SystemExit(f"Expected {sys.argv[1]} to serve inventory")