from flask import Blueprint, render_template

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("index.html")

# route 옆에 써주는건 URL 경로
@bp.route("/login")
def login():
    return render_template("login.html")


@bp.route("/register")
def register():
    return render_template("register.html")

@bp.route("/chat")
def chat():
    return render_template("chat.html")