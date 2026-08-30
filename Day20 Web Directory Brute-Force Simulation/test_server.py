from flask import Flask, abort

app = Flask(__name__)


@app.route("/")
def home():
    return "Home page"


@app.route("/backup")
def backup():
    abort(403)

@app.route("/admin")
def admin():
    abort(403)


@app.route("/dashboard")
def dashboard():
    return "Dashboard"


if __name__ == "__main__":
    app.run(port=5000)