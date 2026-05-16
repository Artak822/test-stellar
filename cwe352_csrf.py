from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/transfer", methods=["POST"])
def transfer_money():
    amount = request.form.get("amount")
    to_account = request.form.get("to")
    return jsonify({"transferred": amount, "to": to_account})

@app.route("/change-email", methods=["POST"])
def change_email():
    new_email = request.form.get("email")
    return jsonify({"email_updated": new_email})

@app.route("/delete-account", methods=["POST"])
def delete_account():
    user_id = request.form.get("user_id")
    return jsonify({"deleted": user_id})
