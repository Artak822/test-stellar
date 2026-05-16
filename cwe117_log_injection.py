import logging
from flask import Flask, request

app = Flask(__name__)
logger = logging.getLogger(__name__)

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    logger.info("Login attempt for user: " + username)
    return "ok"

@app.route("/action")
def perform_action():
    action = request.args.get("action")
    user = request.args.get("user")
    logger.warning(f"User {user} performed action: {action}")
    return "done"

@app.route("/error")
def trigger_error():
    msg = request.args.get("message")
    logger.error("Error received: %s" % msg)
    return "logged"
