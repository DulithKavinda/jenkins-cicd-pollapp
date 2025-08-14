from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store votes in memory
votes = {"yes": 0, "no": 0}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        choice = request.form.get("choice")
        if choice in votes:
            votes[choice] += 1
        return redirect(url_for("index"))
    return render_template("index.html", votes=votes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
