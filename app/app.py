from flask import Flask, jsonify, request
import requests
import os

app = Flask(__name__)

URLS = os.getenv("TARGET_URLS", "https://google.com,https://github.com,https://example.com").split(",")

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/check")
def check_urls():
    results = []
    for url in URLS:
        try:
            r = requests.get(url.strip(), timeout=5)
            results.append({"url": url.strip(), "status": "up", "code": r.status_code})
        except Exception as e:
            results.append({"url": url.strip(), "status": "down", "error": str(e)})
    return jsonify(results), 200

@app.route("/check/<path:url>")
def check_single(url):
    try:
        r = requests.get(f"https://{url}", timeout=5)
        return jsonify({"url": url, "status": "up", "code": r.status_code}), 200
    except Exception as e:
        return jsonify({"url": url, "status": "down", "error": str(e)}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
