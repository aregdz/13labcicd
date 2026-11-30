"""Verify feature toggle behavior through an HTTP endpoint."""
import json
import os
import time
import urllib.request

base = os.environ.get("TARGET_URL", "http://127.0.0.1:18080")
expected = os.environ.get("EXPECTED_FLAG", "false").lower() == "true"
for i in range(45):
    req = urllib.request.Request(base + "/feature", headers={"Host": "lab13.local"})
    with urllib.request.urlopen(req, timeout=8) as response:
        payload = json.load(response)
    if payload["enabled"] is expected:
        print(f"FEATURE FLAG PASS: enabled={str(expected).lower()}")
        break
    time.sleep(2)
else:
    raise SystemExit(f"Feature flag did not become {expected}")
