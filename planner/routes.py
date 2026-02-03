from flask import Blueprint, jsonify
from flask_login import login_required
from planner.planner_logic import generate_study_plan

planner_bp = Blueprint("planner", __name__)

@planner_bp.route("/plan")
@login_required
def plan():
    return jsonify(generate_study_plan())
