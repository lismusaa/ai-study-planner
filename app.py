from flask import Flask
from flask_login import LoginManager
from database.db import db
from models.user import User
from auth.routes import auth_bp
from planner.routes import planner_bp
from dashboard.routes import dashboard_bp
import config

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth_bp)
app.register_blueprint(planner_bp)
app.register_blueprint(dashboard_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
