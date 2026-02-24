import json
from app_jwt import app, db, User

def setup_module(module):
    db.drop_all()
    db.create_all()

client = app.test_client()

def test_register_and_login():
    r = client.post('/register', json={'username': 'test', 'password': '123'})
    assert r.status_code == 201

    r = client.post('/login', json={'username': 'test', 'password': '123'})
    assert r.status_code == 200
    token = r.get_json()['token']
    assert token
