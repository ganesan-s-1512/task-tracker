from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = []

@app.route("/")
def home():
    return "Task Tracker API is running"

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    task = {"id": len(tasks) + 1, "title": request.json["title"]}
    tasks.append(task)
    return jsonify(task), 201

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)