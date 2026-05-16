import requests
from flask import Flask, request

app = Flask(__name__)

@app.route("/fetch")
def fetch_url():
    url = request.args.get("url")
    response = requests.get(url)
    return response.text

@app.route("/webhook")
def webhook_proxy():
    target = request.json.get("callback_url")
    data = request.json.get("payload")
    resp = requests.post(target, json=data)
    return resp.text

@app.route("/avatar")
def load_avatar():
    image_url = request.args.get("source")
    import urllib.request
    content = urllib.request.urlopen(image_url).read()
    return content
