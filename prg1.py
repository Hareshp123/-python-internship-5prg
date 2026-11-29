
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    # print welcome to my internship program-1

    print("Hello Haresh")
    print("welcome to my internship program-1")

    name = "Haresh"
    message = "Welcome to my Internship Program-1"

    return render_template(
        "index.html",
        name=name,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)
