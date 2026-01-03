from flask import Flask, jsonify, request

app = Flask(__name__)

# Fake database
tasks = [
    {"id": 1, "title": "Learn Python", "completed": False},
    {"id": 2, "title": "Build Flask API", "completed": False}
]

# ---------------- GET ALL TASKS ----------------
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


# ---------------- GET SINGLE TASK ----------------
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return jsonify(task)
    return jsonify({"error": "Task not found"}), 404



# ---------------- CREATE TASK ----------------
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    new_task = {
        "id": tasks[-1]["id"] + 1 if tasks else 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(new_task)
    return jsonify(new_task), 201

# ---------------- UPDATE TASK ----------------
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = data.get("title", task["title"])
            task["completed"] = data.get("completed", task["completed"])
            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


# ---------------- DELETE TASK ----------------
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return jsonify({"message": "Task deleted"})
    return jsonify({"error": "Task not found"}), 404


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)
