from datetime import datetime
from flask import Blueprint, request, Response
from .route_utilities import validate_model, create_model, send_slack_message
from app.models.task import Task
from ..db import db

tasks_bp = Blueprint("tasks", __name__, url_prefix="/tasks")

@tasks_bp.get("/<task_id>")
def get_task(task_id):
    task = validate_model(Task, task_id)
    return task.to_dict()

@tasks_bp.post("")
def create_task():
    task_data = request.get_json()
    new_task = create_model(Task, task_data)
    return new_task

@tasks_bp.put("/<task_id>")
def update_task(task_id):
    task = validate_model(Task, task_id)
    task_data = request.get_json()
    task.title = task_data["title"]
    task.description = task_data["description"]
    db.session.commit()
    return Response(status=204, mimetype="application/json")

@tasks_bp.delete("/<task_id>")
def delete_task(task_id):
    task = validate_model(Task, task_id)
    db.session.delete(task)
    db.session.commit()
    return Response(status=204, mimetype="application/json")

@tasks_bp.get("")
def get_all_tasks():
    sort_order = request.args.get("sort")
    db_query = db.select(Task)
    if sort_order == "asc":
        db_query = db_query.order_by(Task.title)
    elif sort_order == "desc":
        db_query = db_query.order_by(Task.title.desc())
    all_tasks = db.session.scalars(db_query)
    tasks_response = []
    for task in all_tasks:
        tasks_response.append(task.to_dict())
    return tasks_response

@tasks_bp.patch("/<task_id>/mark_complete")
def mark_task_completed(task_id):
    task = validate_model(Task, task_id)
    task.completed_at = datetime.now()
    db.session.commit()
    return task.to_dict(), 204

@tasks_bp.patch("/<task_id>/mark_incomplete")
def mark_task_incomplete(task_id):
    task = validate_model(Task, task_id)
    task.completed_at = None
    db.session.commit()
    send_slack_message(task)
    return task.to_dict(), 204