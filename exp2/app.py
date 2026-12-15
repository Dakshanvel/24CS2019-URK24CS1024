from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"id": 1, "name": "Arun Kumar", "course": "Computer Science", "grade": "A"},
    {"id": 2, "name": "Priya Nair", "course": "Data Science", "grade": "A+"},
    {"id": 3, "name": "Karthik Raja", "course": "Mechanical Engineering", "grade": "B"},
]
next_id = 4

@app.route("/", methods=["GET", "POST"])
def home():
    global next_id
    if request.method == "POST":
        students.append({
            "id": next_id,
            "name": request.form["name"],
            "course": request.form["course"],
            "grade": request.form["grade"]
        })
        next_id += 1
        return redirect(url_for("home"))

    return render_template("index.html", students=students, edit_student=None)

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit(student_id):
    for s in students:
        if s["id"] == student_id:
            if request.method == "POST":
                s["name"] = request.form["name"]
                s["course"] = request.form["course"]
                s["grade"] = request.form["grade"]
                return redirect(url_for("home"))
            return render_template("index.html", students=students, edit_student=s)
    return redirect(url_for("home"))

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            break
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
