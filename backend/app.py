from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allows frontend to connect

# in-memory storage (temporary database)
tasks = []

# -------------------------
# Home route
# -------------------------
@app.route("/")
def home():
    return "Task Manager Backend is Running 🚀"


# -------------------------
# Get all tasks
# -------------------------
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


# -------------------------
# Add a new task
# -------------------------
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    task = {
        "id": len(tasks) + 1,
        "title": data.get("title"),
        "completed": False
    }

    tasks.append(task)
    return jsonify(task), 201


# -------------------------
# Update task (mark complete)
# -------------------------
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


# -------------------------
# Delete task
# -------------------------
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]

    return jsonify({"message": "Task deleted"})


# -------------------------
# Run server
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
    