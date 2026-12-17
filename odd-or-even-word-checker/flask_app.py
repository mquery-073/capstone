#Creates the Flask app and defines one route per page. The home route reads the submitted word, rejects it if it is empty or longer than 14 characters, and otherwise decides odd or even using len(word) % 2. Results are stored in a Python list.
from flask import Flask, render_template, request

app = Flask(__name__)

MAX_LENGTH = 14
history = []  # a plain Python list keeps past results (no database)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        word = request.form.get("word", "").strip()
        if not word:
            error = "Please enter a word."
        elif len(word) > MAX_LENGTH:
            error = f"'{word}' has {len(word)} characters. Use {MAX_LENGTH} or fewer."
        else:
            kind = "even" if len(word) % 2 == 0 else "odd"
            result = {"word": word, "length": len(word), "kind": kind}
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
