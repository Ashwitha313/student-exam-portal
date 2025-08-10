from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity
from models import create_user, get_user, get_random_questions
from utils import generate_token, verify_password
from flask_cors import CORS

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'super-secret'
CORS(app)
jwt = JWTManager(app)

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    try:
        create_user(data['username'], data['password'])
        return jsonify({"msg": "User registered"})
    except:
        return jsonify({"msg": "User already exists or error occurred"}), 400

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = get_user(data['username'])
    if user and verify_password(data['password'], user['password']):
        token = generate_token(user['id'])
        return jsonify(access_token=token)
    return jsonify({"msg": "Invalid credentials"}), 401

@app.route('/questions', methods=['GET'])
@jwt_required()
def questions():
    return jsonify(get_random_questions())

@app.route('/submit', methods=['POST'])
@jwt_required()
def submit():
    data = request.json
    answers = data.get('answers', {})
    correct = 0
    questions = get_random_questions()
    for q in questions:
        if str(q['id']) in answers and answers[str(q['id'])] == q['correct_option']:
            correct += 1
    return jsonify(score=correct)

if __name__ == '__main__':
    app.run(debug=True)
