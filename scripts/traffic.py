"""Sample Nginx ingress traffic; record counts, not guaranteed percentages."""
import collections
import json
import os
import urllib.request

base = os.environ.get("TARGET_URL", "http://127.0.0.1:18080")
requests = int(os.environ.get("SAMPLES", "200"))
counts = collections.Counter()
for n in range(requests):
    req = urllib.request.Request(base + "/", headers={"Host": "lab13.local", "Connection": "close"})
    with urllib.request.urlopen(req, timeout=6) as result:
        body = json.load(result)
    counts[body["version"]] += 1
    assert body["version"] in ("stable", "canary")
print(f"TRAFFIC: stable={counts['stable']} canary={counts['canary']} total={requests}")
weight = os.environ.get('CONFIGURED_WEIGHT', '15')
print(f"CANARY SHARE: {counts['canary'] / requests * 100:.1f}% (configured weight is {weight}%)")
assert counts["stable"] > 0
assert counts["canary"] > 0
