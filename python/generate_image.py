import os
import sys
import time
import requests

API = os.environ.get("ZAIKAN_API_URL", "https://api.zaikan.design/v1")
KEY = os.environ.get("ZAIKAN_API_KEY", "")

if not KEY:
    print("Set ZAIKAN_API_KEY first (recommend im_test_... from https://zaikan.design/agent).", file=sys.stderr)
    sys.exit(1)

HEADERS = {"Authorization": f"Bearer {KEY}"}

# 1. Create image generation task
create = requests.post(
    f"{API}/tasks/create",
    headers=HEADERS,
    json={
        "modelId": "image/i07",
        "params": {
            "prompt": "Minimalist ceramic coffee mug on a pale oak table, soft window light, clean composition",
            "aspectRatio": "1:1",
            "quality": "2k",
        },
    },
    timeout=30,
)
create.raise_for_status()
task_id = create.json()["data"]["task"]["id"]
print(f"Created task: {task_id}")

# 2. Poll until terminal status
while True:
    res = requests.get(f"{API}/tasks/{task_id}", headers=HEADERS, timeout=30)
    res.raise_for_status()
    data = res.json()["data"]
    status = data["task"]["status"]
    print(f"Status: {status}")
    if status in ("succeeded", "failed", "refunded"):
        print("Result:", data.get("asset"))
        break
    time.sleep(2)
