from flask import Flask, render_template, request, jsonify
from password_checker import evaluate, is_common, pwned_api_check

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    pwd = request.form.get("password", "")
    result = evaluate(pwd)
    common = is_common(pwd)
    pwned_count = pwned_api_check(pwd)
    return jsonify({
        "result": result,
        "is_common": common,
        "pwned_count": pwned_count
    })

if __name__ == "__main__":
    app.run(debug=True)