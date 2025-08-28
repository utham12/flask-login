from flask import Flask, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "secret"

users = {}

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username in users:
            return "User already exists!"
        users[username] = password
        return "Registered successfully! Go to /login"
    return "Registration Page"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return "Invalid login!"
    return "Login Page"

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return f"Hello {session['user']}"
    return redirect(url_for("login"))
