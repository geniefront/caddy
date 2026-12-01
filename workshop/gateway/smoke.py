import os
import urllib.error
import urllib.request

url = os.getenv("GATEWAY", "http://gateway:8080")

response = urllib.request.urlopen(url + "/handbook", timeout=4)
assert response.geturl().endswith("/manual/")
assert response.headers["X-Workshop-Route"] == "handbook"
assert b"Dispatch Handbook" in response.read()
assert b"Confirm the order ID" in urllib.request.urlopen(url + "/manual/dispatch.txt").read()

try:
    urllib.request.urlopen(url + "/absent", timeout=4)
except urllib.error.HTTPError as error:
    assert error.code == 404
else:
    raise AssertionError("Expected the fallback to return 404")

print("Redirect, handbook, relative asset and fallback verified.")