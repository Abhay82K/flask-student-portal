from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/students")
def students():

    students = [
        {"name": "Abhay", "course": "Python"},
        {"name": "Rahul", "course": "Java"},
        {"name": "Aman", "course": "C++"}
    ]

    return render_template("students.html", students=students)


@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":
        username = request.form["username"]
        return f"<h2>Thank You {username}!</h2>"

    return render_template("contact.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("error.html"), 404


if __name__ == "__main__":
    app.run(debug=True)