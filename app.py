"""Ung dung Flask toi gian, chi de repo trong giong mot du an that.

Code nay khong co chu dich khai thac lo hong nao; cac CVE nam o phien ban
thu vien trong requirements.txt.
"""
import yaml
from flask import Flask, jsonify

app = Flask(__name__)

CONFIG = yaml.safe_load(
    """
service: vulnpilot-test
owner: security-team
"""
)


@app.route("/")
def index():
    return jsonify(status="ok", service=CONFIG["service"])


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
