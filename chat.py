import json
import os
import http.client

key = os.getenv("APIZ_API_KEY")
if not key:
    raise SystemExit("Thiếu APIZ_API_KEY")

body = {
    "model": os.getenv("APIZ_MODEL") or "gpt-6-luna",
    "messages": [{"role": "user", "content": "Giải thích HTTP 429 trong một câu."}],
}
conn = http.client.HTTPSConnection("api.apiz.vn", timeout=60)
try:
    conn.request("POST", "/v1/chat/completions", json.dumps(body), {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} — xem README")
    data = json.load(response)
    print(data["choices"][0]["message"]["content"])
    print("Token:", data.get("usage", {}))
finally:
    conn.close()
