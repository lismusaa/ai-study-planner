from flask import Flask, render_template, redirect
from auth.routes import auth_bp
from dashboard.routes import dashboard_bp
from planner.routes import planner_bp
from database.db import db
from models.user import User
from flask_login import current_user

app = Flask(__name__)
app.config.from_object("config")

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(planner_bp)

@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect("/dashboard")
    return render_template("home.html")
