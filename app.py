import os, sys
from flask import Flask, render_template_string, jsonify
from utility import send_prompt_to_model

app = Flask(__name__)
counter = 0

def read_file_to_string(path: str) -> str:
    with open(path, 'r') as f:
        return ''.join(f.readlines())

NG_LOGO = read_file_to_string("misc/image_string.txt")
HTML_TEMPLATE = read_file_to_string("page.html")

@app.route("/api/increment", methods=["POST"])
def increment():
    global counter
    counter += 1
    return jsonify({"count": counter})

@app.route("/api/status")
def api_status():
    return jsonify({"status": "online", "python_version": sys.version.split()[0], "environment": os.environ.get("ENVIRONMENT", "dev"), "count": counter})

@app.route("/")
def home():
    env = os.environ.get("ENVIRONMENT", "dev")
    env_label = "Production" if env == "prod" else "Development"
    return render_template_string(HTML_TEMPLATE, logo=NG_LOGO, env_label=env_label)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
