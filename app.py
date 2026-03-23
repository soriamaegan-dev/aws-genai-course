from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)

@app.route("/")
def index():
    tasks = sorted(load_tasks(), key=lambda t: t["priority"])
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    tasks = load_tasks()
    name = request.form.get("name")
    priority = request.form.get("priority")
    if name and priority.isdigit() and 1 <= int(priority) <= 5:
        tasks.append({"name": name, "priority": int(priority)})
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/remove/<int:index>")
def remove_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.jinja_env.globals.update(enumerate=enumerate)
    app.run(debug=True)