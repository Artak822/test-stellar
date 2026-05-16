from flask import Flask, request, redirect

app = Flask(__name__)

@app.route("/login")
def login():
    next_url = request.args.get("next")
    return redirect(next_url)

@app.route("/logout")
def logout():
    return_to = request.args.get("return_to")
    return redirect(return_to)

@app.route("/go")
def go():
    url = request.args.get("url")
    return redirect(url, code=302)
