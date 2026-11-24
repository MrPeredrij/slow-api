from datetime import datetime, timezone
import time

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Static page (should be cached)</h1>"


@app.route("/api/time")
def dynamic_time():
    # Simulate slow server-side processing
    time.sleep(1)
    resp = jsonify(
        current_time=datetime.now(timezone.utc).isoformat(),
        data="Dynamic response with a 1 s delay",
    )
    resp.headers["Cache-Control"] = "no-store"
    return resp


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
