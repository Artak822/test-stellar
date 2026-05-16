from flask import Flask, request, send_file

app = Flask(__name__)
BASE_DIR = "/var/app/files"

@app.route("/download")
def download():
    filename = request.args.get("file")
    path = BASE_DIR + "/" + filename
    with open(path, "rb") as f:
        return f.read()

@app.route("/preview")
def preview():
    doc = request.args.get("doc")
    full_path = f"/uploads/{doc}"
    return send_file(full_path)

@app.route("/template")
def render_template_file():
    tpl = request.args.get("name")
    with open(f"templates/{tpl}.html") as f:
        return f.read()
