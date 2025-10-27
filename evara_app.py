from flask import Flask, request, Response, send_from_directory
import requests
import os
import json

app = Flask(__name__)

OLLAMA_API = "http://localhost:11434/api/generate"

def stream_from_ollama(user_input):
    payload = {
        "model": "evara",   # apna Ollama model
        "prompt": user_input,
        "stream": True      # ✅ streaming ON
    }
    with requests.post(OLLAMA_API, json=payload, stream=True) as r:
        for line in r.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    # har chunk bhej frontend ko
                    yield f"data: {data['response']}\n\n"
                if data.get("done", False):
                    break

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    return Response(stream_from_ollama(user_message), mimetype="text/event-stream")

# Serve frontend
@app.route("/")
def serve_frontend():
    return send_from_directory(os.getcwd(), "sample.html")

@app.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory(os.getcwd(), filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)