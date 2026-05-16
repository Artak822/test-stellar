import os
import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route("/ping")
def ping():
    host = request.args.get("host")
    result = os.system(f"ping -c 1 {host}")
    return str(result)

@app.route("/convert")
def convert_file():
    filename = request.args.get("file")
    output = subprocess.Popen(
        f"convert {filename} output.png",
        shell=True,
        stdout=subprocess.PIPE
    )
    return output.stdout.read()

@app.route("/report")
def generate_report():
    name = request.args.get("name")
    os.system("python report.py --user " + name)
    return "done"
