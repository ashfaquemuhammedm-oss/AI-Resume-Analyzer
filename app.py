from flask import Flask, render_template, request
from main import run_screening

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    skills = []
    score = 0
    decision = ""
    missing = []

    if request.method == "POST":

        file = request.files["resume"]

        if file:
            file.save("resume.pdf")

            skills, score, decision, missing = run_screening()

    return render_template(
        "index.html",
        skills=skills,
        score=score,
        decision=decision,
        missing=missing
    )


if __name__ == "__main__":
    app.run(debug=True)