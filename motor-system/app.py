from flask import Flask, request, render_template_string
import sqlite3
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fa">
<head>
<meta charset="UTF-8">
<title>ثبت شماره موتور</title>
<style>
body { font-family: sans-serif; background:#f2f2f2; }
.box { width:330px; margin:50px auto; background:#fff; padding:20px; border-radius:10px; }
input, button { width:100%; padding:10px; margin-top:10px; }
button { background:#222; color:white; border:none; }
</style>
</head>
<body>
<div class="box">
<h3>ثبت شماره موتور</h3>
<form method="post">
<input name="engine" placeholder="شماره موتور" required>
<input name="chassis" placeholder="شماره شاسی" required>
<button>ثبت</button>
</form>
<p>{{ msg }}</p>
<hr>
{% for r in records %}
<p>{{ r[0] }} | {{ r[1] }}</p>
{% endfor %}
</div>
</body>
</html>
"""

def db():
    return sqlite3.connect("motors.db")

@app.route("/", methods=["GET","POST"])
def index():
    con = db()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS motors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        engine TEXT UNIQUE,
        chassis TEXT UNIQUE,
        created TEXT
    )
    """)

    msg = ""
    if request.method == "POST":
        try:
            cur.execute(
                "INSERT INTO motors VALUES (NULL,?,?,?)",
                (request.form["engine"], request.form["chassis"], datetime.now())
            )
            con.commit()
            msg = "✅ ثبت شد"
        except:
            msg = "❌ شماره تکراری"

    cur.execute("SELECT engine, chassis FROM motors ORDER BY id DESC LIMIT 10")
    records = cur.fetchall()
    return render_template_string(HTML, records=records, msg=msg)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
