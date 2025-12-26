from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "UP"}, 200

@app.route("/courses")
def courses():
    return jsonify([
        {"id": 1, "name": "DevOps Bootcamp"},
        {"id": 2, "name": "AWS Cloud Engineer"},
        {"id": 3, "name": "SRE Foundations"}
    ])

@app.route("/enroll", methods=["POST"])
def enroll():
    data = request.json
    return {
        "message": f"Enrollment successful for {data.get('name')}",
        "course": data.get("course")
    }, 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

