import pickle
import yaml
from flask import Flask, request

app = Flask(__name__)

@app.route("/load", methods=["POST"])
def load_session():
    data = request.get_data()
    obj = pickle.loads(data)
    return str(obj)

@app.route("/config", methods=["POST"])
def load_config():
    raw = request.data.decode()
    config = yaml.load(raw)
    return str(config)

@app.route("/restore", methods=["POST"])
def restore_object():
    import base64
    encoded = request.json.get("state")
    raw = base64.b64decode(encoded)
    obj = pickle.loads(raw)
    return {"status": "restored", "type": type(obj).__name__}
