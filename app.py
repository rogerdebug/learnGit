import os
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import bcrypt
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, UserMixin, current_user, login_required, login_user, logout_user
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from wtforms import PasswordField, StringField
from wtforms.validators import Length, Regexp, ValidationError


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), salt)
    return pw_hash.decode("utf-8")


def _verify_password(password: str, pw_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), pw_hash.encode("utf-8"))
    except Exception:
        return False


def _get_db_path(app: Flask) -> Path:
    # Put DB under instance/ so it won't be committed.
    instance_path = Path(app.instance_path)
    instance_path.mkdir(parents=True, exist_ok=True)
    return instance_path / "app.db"


def _connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def init_db(app: Flask) -> None:
    db_path = _get_db_path(app)
    with _connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


@dataclass
class User(UserMixin):
    id: int
    username: str


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")
    app.config["WTF_CSRF_TIME_LIMIT"] = None
    CSRFProtect(app)

    login_manager = LoginManager()
    login_manager.login_view = "login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id: str):
        try:
            uid = int(user_id)
        except ValueError:
            return None

        db_path = _get_db_path(app)
        with _connect(db_path) as conn:
            row = conn.execute("SELECT id, username FROM users WHERE id = ?", (uid,)).fetchone()
            if not row:
                return None
            return User(id=row["id"], username=row["username"])

    @app.before_request
    def _ensure_db():
        init_db(app)

    class RegisterForm(FlaskForm):
        username = StringField(
            "用户名",
            validators=[
                Length(min=3, max=32, message="用户名长度需为 3-32"),
                Regexp(r"^[a-zA-Z0-9_]+$", message="用户名只能包含字母/数字/下划线"),
            ],
        )
        password = PasswordField("密码", validators=[Length(min=8, max=128, message="密码长度需为 8-128")])

        def validate_username(self, field):
            db_path = _get_db_path(app)
            with _connect(db_path) as conn:
                exists = conn.execute("SELECT 1 FROM users WHERE username = ?", (field.data,)).fetchone()
                if exists:
                    raise ValidationError("用户名已存在")

    class LoginForm(FlaskForm):
        username = StringField("用户名", validators=[Length(min=3, max=32)])
        password = PasswordField("密码", validators=[Length(min=1, max=128)])

    @app.get("/")
    def index():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))
        return redirect(url_for("login"))

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))

        form = RegisterForm()
        if form.validate_on_submit():
            db_path = _get_db_path(app)
            pw_hash = _hash_password(form.password.data)
            with _connect(db_path) as conn:
                conn.execute(
                    "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                    (form.username.data, pw_hash, _utc_now_iso()),
                )
                conn.commit()
            flash("注册成功，请登录。", "success")
            return redirect(url_for("login"))
        return render_template("register.html", form=form)

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))

        form = LoginForm()
        if form.validate_on_submit():
            db_path = _get_db_path(app)
            with _connect(db_path) as conn:
                row = conn.execute(
                    "SELECT id, username, password_hash FROM users WHERE username = ?",
                    (form.username.data,),
                ).fetchone()

            if not row or not _verify_password(form.password.data, row["password_hash"]):
                flash("用户名或密码错误。", "error")
                return render_template("login.html", form=form), 401

            user = User(id=row["id"], username=row["username"])
            login_user(user)
            return redirect(url_for("dashboard"))

        return render_template("login.html", form=form)

    @app.post("/logout")
    @login_required
    def logout():
        logout_user()
        flash("已退出登录。", "success")
        return redirect(url_for("login"))

    @app.get("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html")

    @app.cli.command("init-db")
    def init_db_command():
        """Initialize the database."""
        init_db(app)
        print("Initialized the database.")

    return app


app = create_app()

