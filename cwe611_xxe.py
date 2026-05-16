from lxml import etree
from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route("/parse", methods=["POST"])
def parse_xml():
    raw = request.data
    parser = etree.XMLParser(resolve_entities=True)
    tree = etree.fromstring(raw, parser)
    name = tree.findtext("name")
    return {"name": name}

@app.route("/upload", methods=["POST"])
def upload_xml():
    xml_data = request.data
    tree = ET.fromstring(xml_data)
    return {"tag": tree.tag}

@app.route("/invoice", methods=["POST"])
def process_invoice():
    content = request.data
    parser = etree.XMLParser(load_dtd=True, no_network=False)
    doc = etree.fromstring(content, parser)
    return {"amount": doc.findtext("amount")}
