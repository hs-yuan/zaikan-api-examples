import os
import sys
import json
import requests

API = os.environ.get("ZAIKAN_API_URL", "https://api.zaikan.design/v1")
KEY = os.environ.get("ZAIKAN_API_KEY", "")

headers = {"Content-Type": "application/json"}
if KEY:
    headers["Authorization"] = f"Bearer {KEY}"

# Request an upfront credit estimate for a video task (no credits spent)
payload = {
    "model_id": "video/v02",
    "resolution": "720p",
    "duration_sec": 4,
    "aspect_ratio": "16:9",
}

res = requests.post(f"{API}/models/estimate", headers=headers, json=payload, timeout=30)
if not res.ok:
    print(res.status_code, res.text, file=sys.stderr)
    sys.exit(1)

print(json.dumps(res.json(), indent=2, ensure_ascii=False))
