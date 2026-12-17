#Creates the Flask app and defines one route per page. The home route reads the two options, flips a virtual coin with random.choice, and tells the user which option to pick: heads for option 1, tails for option 2. Results are stored in a Python list.
import random
from flask import Flask, render_template, request

app = Flask(__name__)

history = []  # a plain Python list keeps past decisions (no database)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        option1 = request.form.get("option1", "").strip()
        option2 = request.form.get("option2", "").strip()
        if not option1 or not option2:
            error = "Please enter both options."
        elif option1.lower() == option2.lower():
            error = "Please enter two different options."
        else:
            flip = random.choice(["heads", "tails"])
            # heads picks option 1, tails picks option 2
            choice = option1 if flip == "heads" else option2
            result = {
                "option1": option1,
                "option2": option2,
                "flip": flip,
                "choice": choice,
            }
            history.append(result)
    return render_template("index.html", result=result, error=error)


@app.route("/history")
def show_history():
    return render_template("history.html", history=history)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
