import base64, json, os, urllib.request

account_id = os.environ["CF_ACCOUNT_ID"].strip()
token = os.environ["CF_API_TOKEN"].strip()
prompt = "golden honey jar in ancient Egyptian tomb, warm torch light, photorealistic, cinematic"
url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
req = urllib.request.Request(url, data=json.dumps({"prompt": prompt, "steps": 8}).encode(),
    headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=120) as r:
    data = json.load(r)
img = data["result"]["image"]
with open("fact.jpg", "wb") as f:
    f.write(base64.b64decode(img))
print("fact.jpg saved", os.path.getsize("fact.jpg"), "bytes")
