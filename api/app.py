from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()


from main import run_synapseroute

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "SynapseRoute Flask API is running 🚀"})

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()

    if not data or "query" not in data:
        return jsonify({"error": "Query is missing"}), 400

    query = data["query"]
    result = run_synapseroute(query)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
