import os
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
DATA_FILE = Path(os.environ.get("DATA_DIR", "data")) / "visits.txt"


@app.get("/")
def index():
    return jsonify(message="Hello from DevOps project")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/visits")
def visits():
    count = int(DATA_FILE.read_text()) if DATA_FILE.exists() else 0
    count += 1
    DATA_FILE.write_text(str(count))
    return jsonify(visits=count)