import json
import os
from pathlib import Path
from fastapi import FastAPI

app = FastAPI(title="Lab 13 Canary and Feature Toggles")
FLAGS_FILE = Path(os.getenv("FLAGS_FILE", "/config/flags.json"))


def is_new_feature_enabled():
    try:
        flags = json.loads(FLAGS_FILE.read_text(encoding="utf-8"))
        return bool(flags.get("new_feature", False))
    except (OSError, ValueError, TypeError):
        return False


@app.get("/")
def home():
    return {
        "message": "Lab 13 Canary Deployment",
        "version": os.getenv("APP_VERSION", "stable"),
        "new_feature": is_new_feature_enabled(),
    }


@app.get("/health")
def health():
    return {"status": "ok", "version": os.getenv("APP_VERSION", "stable")}


@app.get("/feature")
def feature():
    enabled = is_new_feature_enabled()
    return {
        "enabled": enabled,
        "message": "Новая функция доступна" if enabled else "Новая функция выключена",
    }
