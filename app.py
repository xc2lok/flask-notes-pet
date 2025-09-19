import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


TAGS = [
    "🎓 Навчання", "💼 Робота", "🏖 Відпочинок", "🏋️‍♂️ Спорт",
    "💡 Ідеї", "📚 Читання", "💰 Фінанси", "❤️ Особисте",
    "🍔 Їжа", "✈️ Подорожі"
]


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.String(500), nullable=False)
    tag = db.Column(db.String(50), nullable=True)
    priority = db.Column(db.Integer, nullable=False, default=2)
    bg_color = db.Column(db.String(20), nullable=True, default="#ffffff")

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    notes = Note.query.all()
    return render_template("index.html", notes=notes, tags=TAGS)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title")[:100]
    content = request.form.get("content")[:500]
    tag = request.form.get("tag")
    priority = int(request.form.get("priority", 2))
    bg_color = request.form.get("bg_color", "#ffffff")

    if title and content:
        note = Note(
            title=title,
            content=content,
            tag=tag,
            priority=priority,
            bg_color=bg_color
        )
        db.session.add(note)
        db.session.commit()
    return redirect(url_for("index"))

@app.route("/delete/<int:note_id>")
def delete(note_id):
    note = Note.query.get(note_id)
    if note:
        db.session.delete(note)
        db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
