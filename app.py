from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict")
def predict():
    return "<h2>Cyberbullying Detection Demo Coming Soon!</h2>"

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        # Here you could save to DB, send email, or just print for now
        print(f"Message from {name} ({email}): {message}")
        return "<h3>Thanks for contacting us! We'll get back to you soon.</h3>"
    return render_template("contact.html", title="Contact")


if __name__ == "__main__":
    app.run(debug=True)
