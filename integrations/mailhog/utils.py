import httpx
import os

MAILHOG_API = os.getenv("MAILHOG_API", "http://localhost:8025/api")

def list_messages():
    r = httpx.get(f"{MAILHOG_API}/v2/messages", timeout=5.0)
    r.raise_for_status()
    return r.json()

def find_message_by_subject(subject: str):
    data = list_messages()
    for item in data.get("items", []):
        if item.get("Content", {}).get("Headers", {}).get("Subject", [""])[0] == subject:
            return item
    return None
