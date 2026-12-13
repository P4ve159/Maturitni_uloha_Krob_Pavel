from flask import Flask, render_template, request, redirect, url_for, session
from db import login_user, register_user, get_user_stats, get_top_scores

app = Flask(__name__, static_folder=".", static_url_path="")
app.secret_key = "zmen-na-nejaky-nahodny-tajny-klic"


@app.route("/")
@app.route("/home.html")
def home():
    user_id = session.get("user_id")
    username = session.get("username")
    stats = get_user_stats(user_id) if user_id else []
    return render_template("home.html", username=username, stats=stats)


@app.route("/login.html", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        ok, res = login_user(username, password)
        if ok:
            session["user_id"] = res
            session["username"] = username
            return redirect(url_for("home"))
        error = str(res)
    return render_template("login.html", error=error)


@app.route("/register.html", methods=["GET", "POST"])
def register():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        ok, res = register_user(username, password)
        if ok:
            session["user_id"] = res
            session["username"] = username
            return redirect(url_for("home"))
        error = str(res)
    return render_template("register.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/info.html")
def info():
    return render_template("info.html", username=session.get("username"))


@app.route("/about.html")
def about():
    return render_template("about.html", username=session.get("username"))


@app.route("/highscore.html")
def highscore():
    top_scores = get_top_scores(limit=10)
    return render_template(
        "highscore.html",
        username=session.get("username"),
        scores=top_scores,
    )

if __name__ == "__main__":
    app.run(debug=True)