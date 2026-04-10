from flask import Flask, render_template, request

from password_checker import check_password_strength
from breach_checker import check_password_breach
from password_generator import generate_password
from entropy_calculator import calculate_entropy
from pattern_checker import detect_pattern

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    generated = None

    if request.method == "POST":

        if "generate" in request.form:

            generated = generate_password()

        else:

            password = request.form["password"]

            strength, feedback = check_password_strength(password)
            breached, count = check_password_breach(password)

            entropy = calculate_entropy(password)
            patterns = detect_pattern(password)

            result = {
                "strength": strength,
                "feedback": feedback,
                "breached": breached,
                "count": count,
                "entropy": entropy,
                "patterns": patterns
            }

    return render_template("index.html", result=result, generated=generated)


if __name__ == "__main__":
    app.run(debug=True)