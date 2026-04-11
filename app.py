from flask import Flask, render_template, request, redirect, session
from functools import wraps

from database import create_tables
from auth import register_user, login_user
from history import save_password, check_password_reuse
from logger import log_activity, get_logs

from password_checker import check_password_strength
from breach_checker import check_password_breach
from entropy_calculator import calculate_entropy
from pattern_checker import detect_pattern
from password_generator import generate_password

app = Flask(__name__)
app.secret_key = "secret123"

create_tables()

# 🔐 LOGIN DECORATOR
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return redirect("/login")
        return f(*args, **kwargs)
    return wrapper


# 🏠 HOME ROUTE
@app.route("/", methods=["GET", "POST"])
@login_required
def index():

    result = None
    generated = None
    reuse_warning = None

    if request.method == "POST":

        if "generate" in request.form:
            generated = generate_password()

        else:
            password = request.form["password"]
            username = session["user"]

            strength, feedback = check_password_strength(password)
            breached, count = check_password_breach(password)
            entropy = calculate_entropy(password)
            patterns = detect_pattern(password)

            if check_password_reuse(username, password):
                reuse_warning = "Password already used!"

            save_password(username, password)
            log_activity(username, strength, breached)

            result = {
                "strength": strength,
                "feedback": feedback,
                "breached": breached,
                "count": count,
                "entropy": entropy,
                "patterns": patterns
            }

    return render_template("index.html", result=result, generated=generated, reuse_warning=reuse_warning)


# 🔑 LOGIN ROUTE
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if login_user(username, password):
            session["user"] = username
            return redirect("/")
    
    return render_template("login.html")


# 📝 REGISTER ROUTE
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        register_user(username, password)
        return redirect("/login")

    return render_template("register.html")


# 📊 LOGS ROUTE (PROTECTED)
@app.route("/logs")
@login_required
def logs():

    data = get_logs()
    return render_template("logs.html", logs=data)


# 🚪 LOGOUT ROUTE (NEW)
@app.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect("/login")



if __name__ == "__main__":
    app.run(debug=True)