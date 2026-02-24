import logging
from datetime import timedelta
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['JWT_SECRET_KEY'] = 'super-secret-jwt'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)

db = SQLAlchemy(app)
jwt = JWTManager(app)

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='user')

    def verify_password(self, password):
        return check_password_hash(self.password, password)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    user = User.query.filter_by(username=data['username']).first()
    if user:
        return jsonify({'message': 'User exists'}), 400
    new_user = User(
        username=data['username'],
        password=generate_password_hash(data['password']),
        role=data.get('role', 'user')
    )
    db.session.add(new_user)
    db.session.commit()
    logger.info(f"User registered: {data['username']}")
    return jsonify({'message': 'Registered'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data['username']).first()
    if user and user.verify_password(data['password']):
        token = create_access_token(identity={'username': user.username, 'role': user.role})
        logger.info(f"User logged in: {user.username}")
        return jsonify({'token': token})
    return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    identity = get_jwt_identity()
    return jsonify(identity)

@app.route('/admin', methods=['GET'])
@jwt_required()
def admin():
    identity = get_jwt_identity()
    if identity['role'] != 'admin':
        return jsonify({'message': 'Forbidden'}), 403
    return jsonify({'message': 'Welcome admin'})

if __name__ == '__main__':
    app.run(debug=True)
