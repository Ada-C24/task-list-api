from flask import Blueprint, request, Response
from .route_utilities import validate_model, create_model, send_slack_message
from app.models.goal import Goal
from app.models.task import Task
from ..db import db

goals_bp = Blueprint("goals", __name__, url_prefix="/goals")

@goals_bp.get("")
def get_all_goals():
    db_query = db.select(Goal)
    all_goals = db.session.scalars(db_query)
    goals_response = []
    for goal in all_goals:
        goals_response.append(goal.to_dict())
    return goals_response

@goals_bp.get("/<goal_id>")
def get_goal(goal_id):
    goal = validate_model(Goal, goal_id)
    return goal.to_dict()

@goals_bp.post("")
def create_goal():
    goal_data = request.get_json()
    new_goal = create_model(Goal, goal_data)
    return new_goal

@goals_bp.delete("/<goal_id>")
def delete_goal(goal_id):
    goal = validate_model(Goal, goal_id)
    db.session.delete(goal)
    db.session.commit()
    return Response(status=204, mimetype="application/json")

@goals_bp.put("/<goal_id>")
def update_goal(goal_id):
    goal = validate_model(Goal, goal_id)
    goal_data = request.get_json()
    goal.title = goal_data["title"]
    db.session.commit()
    return Response(status=204, mimetype="application/json")

@goals_bp.get("/<goal_id>/tasks")
def get_tasks_for_goal(goal_id):
    goal = validate_model(Goal, goal_id)
    response = goal.to_dict()
    response["tasks"] = [task.to_dict() for task in goal.tasks]
    return response

@goals_bp.post("/<goal_id>/tasks")
def associate_task_ids_to_goal(goal_id):
    goal = validate_model(Goal, goal_id)
    request_body = request.get_json()

    goal.tasks = []

    for id in request_body["task_ids"]:
        task = validate_model(Task, id)
        task.goal_id = goal.id

    db.session.commit()

    response = {
        "id": goal.id,
        "task_ids": [task.id for task in goal.tasks]
    }
    return response