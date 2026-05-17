# {{ loop.index0 }} - номер задачи
# margin - отступ

from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)

try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
except:
    tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task")
        
        if task:
            tasks.append({"title": task, "done": False})
            
            save_tasks()
            
    return render_template("index.html", tasks=tasks)

@app.route("/delete/<int:index>")
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
        save_tasks()
        
    return redirect("/")

@app.route("/done/<int:index>")
def done(index):
    if index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks()

    return redirect("/")

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

app.run(debug=True)