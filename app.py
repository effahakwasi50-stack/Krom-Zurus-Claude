"""Small Flask server for the Krom Zurus web app.

Run locally:   python app.py   then open http://localhost:5000
In production: gunicorn app:app
"""
import os

from flask import Flask, send_from_directory

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

app = Flask(__name__, static_folder=PUBLIC, static_url_path="")


@app.get("/")
def home():
    return send_from_directory(PUBLIC, "index.html")


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5000)))
