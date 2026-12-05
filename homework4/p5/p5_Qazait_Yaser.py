import os
import re
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),
    DATABASE=Path(__file__).with_name("comments.sqlite3"),
)


def connect_db():
    db = sqlite3.connect(app.config["DATABASE"])
    db.row_factory = sqlite3.Row
    with db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                author TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                comment TEXT NOT NULL,
                hashtags TEXT NOT NULL
            )
        """)
    return db


def hashtags(value):
    return [tag.lstrip("#") for tag in re.split(r"[\s,]+", value) if tag.lstrip("#")]


def all_comments():
    with closing(connect_db()) as db:
        return db.execute("SELECT * FROM comments ORDER BY id DESC").fetchall()


@app.route("/", methods=["GET", "POST"])
def index():
    name = session.get("name", "")
    comment = ""
    tags = ""
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        comment = request.form.get("comment", "").strip()
        tags = request.form.get("hashtags", "").strip()
        if name and comment:
            timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
            formatted_tags = " ".join(f"#{tag}" for tag in hashtags(tags))
            with closing(connect_db()) as db, db:
                db.execute(
                    "INSERT INTO comments (author, timestamp, comment, hashtags) VALUES (?, ?, ?, ?)",
                    (name, timestamp, comment, formatted_tags),
                )
            session["name"] = name
            return redirect(url_for("index"))
        error = "Enter your name and a comment."

    return render_template(
        "index.html", name=name, comment=comment, tags=tags, error=error,
        comments=all_comments(), filters={},
    ), 400 if error else 200


@app.get("/search")
def search():
    filters = {
        field: request.args.get(field, "").strip()
        for field in ("author", "words", "hashtags")
    }
    author = filters["author"].casefold()
    words = set(re.findall(r"\w+", filters["words"].casefold()))
    tags = set(hashtags(filters["hashtags"].casefold()))
    matches = [
        row for row in all_comments()
        if author in row["author"].casefold()
        and words.issubset(re.findall(r"\w+", row["comment"].casefold()))
        and tags.issubset(hashtags(row["hashtags"].casefold()))
    ]
    return render_template("search.html", comments=matches, filters=filters)


if __name__ == "__main__":
    app.run()
