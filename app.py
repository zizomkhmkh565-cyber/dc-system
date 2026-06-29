from flask import Flask, render_template, request

app = Flask(__name__)

tasks_list = [
    {"id": "DC-001", "unit": "P374", "department": "نقاش", "issue": "أعمال نقاشة"},
    {"id": "DC-002", "unit": "P374", "department": "تكييف", "issue": "فحص عطل تكييف"}
]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username'].strip()
    password = request.form['password'].strip()

    if username == "admin" and password == "1234":
        return render_template(
            "dashboard.html",
            open_tasks=15,
            high_priority=5,
            dlp_cases=2,
            completed=0
        )
    else:
        return "Login Failed"

@app.route('/tasks')
def tasks():
    return render_template("task.html", tasks=tasks_list)

@app.route('/add_task', methods=['POST'])
def add_task():
    task_id = request.form['task_id']
    unit = request.form['unit']
    department = request.form['department']
    issue = request.form['issue']

    new_task = {
        "id": task_id,
        "unit": unit,
        "department": department,
        "issue": issue
    }

    tasks_list.append(new_task)

    return render_template("task.html", tasks=tasks_list)
@app.route('/inspection')
def inspection():
    return render_template("inspection.html")


@app.route('/save_inspection', methods=['POST'])
def save_inspection():
    task_id = request.form['task_id']
    unit = request.form['unit']
    technician = request.form['technician']
    issue = request.form['issue']
    diagnosis = request.form['diagnosis']
    materials = request.form['materials']
    status = request.form['status']

    return f"""
    Inspection Saved Successfully!

    Task ID: {task_id}
    Unit: {unit}
    Technician: {technician}
    Issue: {issue}
    Diagnosis: {diagnosis}
    Materials: {materials}
    Status: {status}
    """
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)