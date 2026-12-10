import os, requests
t = os.environ.get("IG_TOKEN", "")
print("token presente:", bool(t), "prefixo:", t[:4])
for host in ["https://graph.instagram.com/v21.0", "https://graph.facebook.com/v21.0"]:
    r = requests.get(f"{host}/me", params={"fields": "id,username,user_id", "access_token": t}, timeout=30)
    print(host, "/me", r.status_code, r.text[:300])
    r = requests.get(f"{host}/me/media", params={"fields": "id,caption,comments_count,timestamp", "limit": 3, "access_token": t}, timeout=30)
    print(host, "/me/media", r.status_code, r.text[:600])
r = requests.get("https://graph.facebook.com/debug_token", params={"input_token": t, "access_token": t}, timeout=30)
print("debug", r.status_code, r.text[:800])
