from flask import Flask, render_template
import data

app = Flask(__name__)  # створюємо веб-додаток


@app.route("/")  # URL "/"
def index():
    return render_template("index.html", data='home')  # що повернути користувачу

@app.route("/about-us")
def about_us():
    return render_template("/about-us.html")

@app.route("/contact")
def contact():
    return render_template("/contact.html")

app.run(debug=True)  # запускаємо локальний сервер
