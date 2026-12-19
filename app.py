from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/echo")
def echo():
    data = request.get_json(force=True, silent=True) or {}
    return jsonify(data)


if __name__ == "__main__":
    app.run()
