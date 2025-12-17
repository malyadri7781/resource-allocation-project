from flask import Flask, render_template, request, redirect, url_for, session
from auth import login
from employee import Employee
from project import Project
from analyzer import SkillGapAnalyzer

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- HOME / LOGIN (Modified to handle session errors) ----------------

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    rows = None

    if request.method == "POST": # Handles Login POST
        try:
            role = login(request.form["username"], request.form["password"])
            session["role"] = role
            return redirect(url_for("home"))
        except Exception as e:
            # Login errors are set here
            error = str(e)

    # Check for errors passed from other action routes (HR/Manager actions)
    if 'error' in session:
        error = session.pop('error') # Retrieve and immediately clear the error
        
    return render_template("index.html", error=error, rows=rows)


# ---------------- HR ACTIONS (Modified for robust error handling) ----------------

@app.route("/add_employee", methods=["POST"])
def add_employee():
    try:
        Employee.add_employee(
            int(request.form["emp_id"]),
            request.form["name"],
            request.form["role"],
            int(request.form["experience"])
        )
    except Exception as e:
        session['error'] = str(e)
        
    return redirect(url_for("home"))

@app.route("/add_skills", methods=["POST"])
def add_skills():
    try:
        emp_id = int(request.form["emp_id"])
        skills = request.form["skills"].split(",")
        
        # Robustness check for skill format (skill:level)
        skill_list = []
        for s in skills:
            if ":" not in s:
                raise ValueError(f"Skill '{s}' is not in the required 'skill:level' format.")
            name, level = s.split(":")
            skill_list.append((name.strip(), int(level.strip())))
            
        Employee.add_multiple_skills(emp_id, skill_list)
        
    except Exception as e:
        session['error'] = str(e)
        
    return redirect(url_for("home"))

# ---------------- MANAGER ACTIONS (Modified for robust error handling) ----------------

@app.route("/add_project", methods=["POST"])
def add_project():
    try:
        Project.add_project(
            int(request.form["pid"]),
            request.form["pname"],
            int(request.form["priority"])
        )
    except Exception as e:
        session['error'] = str(e)
        
    return redirect(url_for("home"))

@app.route("/add_project_skills", methods=["POST"])
def add_project_skills():
    try:
        Project.add_required_skill(
            int(request.form["rid"]),
            int(request.form["pid"]),
            request.form["skill"],
            int(request.form["level"])
        )
    except Exception as e:
        session['error'] = str(e)
        
    return redirect(url_for("home"))

@app.route("/skill_gap/<int:pid>")
def skill_gap(pid):
    try:
        rows = SkillGapAnalyzer.analyze(pid)
        return render_template("index.html", rows=rows)
    except Exception as e:
        session['error'] = str(e)
        return redirect(url_for("home"))

@app.route("/allocate/<int:pid>")
def allocate(pid):
    try:
        rows = SkillGapAnalyzer.allocate_best_employees(pid)
        return render_template("index.html", rows=rows)
    except Exception as e:
        session['error'] = str(e)
        return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.pop('role', None)
    return redirect(url_for('home'))