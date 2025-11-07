from flask import make_response, abort
import requests
from ..db import db
import os

def validate_model(cls, model_id):
    try:
        model_id = int(model_id)

    except:
        response = {'message': f'{cls.__name__} {model_id} invalid'}
        abort(make_response(response, 400))

    query = db.select(cls).where(cls.id == model_id)
    model = db.session.scalar(query)

    if not model:
        response = {'message': f'{cls.__name__} {model_id} not found'}
        abort(make_response(response, 404))

    return model

def create_model(cls, model_data):
    try:
        new_model = cls.from_dict(model_data)

    except KeyError:
        response = {'details': f'Invalid data'}
        abort(make_response(response, 400))

    db.session.add(new_model)
    db.session.commit()

    return new_model.to_dict(), 201

def send_slack_message(task):
    headers = {"Authorization": os.environ.get("SLACK_OAUTH_TOKEN")}
    task_messgae = {"channel":"new_channel", "text": f'Someone just completed the task {task.title}'}
    requests.post("https://slack.com/api/chat.postMessage", headers=headers, json=task_messgae)
   

