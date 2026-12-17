from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        study_hours = float(request.form["study_hours"])
        attendance = float(request.form["attendance"])
        previous_marks = float(request.form["previous_marks"])

        score = (
            study_hours * 5
            + attendance * 0.3
            + previous_marks * 0.5
        )

        if score >= 75:
            performance = "High"
        elif score >= 50:
            performance = "Medium"
        else:
            performance = "Low"

        return render_template("result.html", prediction=performance)

    return render_template("predict.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
