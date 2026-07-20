from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify(
        {
            "message": "Project 49 REST API is running",
            "status": "success",
        }
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify(
        {
            "status": "healthy",
        }
    )


@app.route("/api/users", methods=["GET"])
def get_users():
    users = [
        {"id": 1, "name": "Vaisakh"},
        {"id": 2, "name": "DevOps Team"},
    ]

    return jsonify(users)


@app.route("/api/version", methods=["GET"])
def version():
    return jsonify(
        {
            "application": "project-49-api",
            "version": "1.0.0",
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
