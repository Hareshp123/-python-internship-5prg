
from flask import Flask, render_template_string, abort
from pathlib import Path
import runpy
import io
import contextlib

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Python Internship</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #101827;
            color: white;
            text-align: center;
        }
        header {
            padding: 35px 15px;
            background: #243b60;
        }
        h1 { color: #66d9ef; }
        .container {
            max-width: 750px;
            margin: 35px auto;
            padding: 20px;
        }
        .card {
            background: #1e293b;
            padding: 22px;
            margin: 15px 0;
            border-radius: 14px;
        }
        a {
            display: inline-block;
            background: #0ea5e9;
            color: white;
            padding: 12px 22px;
            border-radius: 8px;
            text-decoration: none;
            margin-top: 10px;
        }
        pre {
            background: #080e19;
            padding: 20px;
            border-radius: 10px;
            text-align: left;
            white-space: pre-wrap;
            overflow-wrap: anywhere;
            color: #a7f3d0;
        }
    </style>
</head>
<body>
    <header>
        <h1>Python Internship</h1>
        <p>My Five Python Programs</p>
    </header>
    <div class="container">
        {{ content|safe }}
    </div>
</body>
</html>
"""


@app.route("/")
def home():
    content = "<h2>Welcome to My Python Internship</h2>"

    for i in range(1, 6):
        content += f"""
        <div class="card">
            <h2>Program {i}</h2>
            <a href="/program/{i}">View Program {i}</a>
        </div>
        """

    return render_template_string(HTML, content=content)


@app.route("/program/<int:number>")
def program(number):
    if number not in range(1, 6):
        abort(404)

    file_path = BASE_DIR / f"prg{number}.py"

    if not file_path.exists():
        return f"prg{number}.py file not found!", 404

    output = io.StringIO()

    try:
        with contextlib.redirect_stdout(output):
            runpy.run_path(str(file_path), run_name="__main__")

        result = output.getvalue()

    except Exception as error:
        result = f"Program Error: {error}"

    content = f"""
        <div class="card">
            <h2>Program {number} Output</h2>
            <pre>{result}</pre>
            <a href="/">Back to Home</a>
        </div>
    """

    return render_template_string(HTML, content=content)


if __name__ == "__main__":
    app.run()
