from flask import Blueprint,request, jsonify
from app.models import User
from app.extensions import db, jwt_blacklist
from app.utils.jwt_utils import generate_jwt
from flask_jwt_extended import jwt_required, get_jwt_identity,get_jwt
from app.schemas.user_schema import UserSignUpSchema, UserLoginSchema
from pydantic import ValidationError

auth_bp = Blueprint('auth', __name__)


## signup 

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    try:
        user_data = UserSignUpSchema(**data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    
    ## Check if user already exists
    existing_user = User.query.filter_by(email=user_data.email).first()
    if existing_user:
        return jsonify({"error": "User already exists"}), 400
    
    ## Create new user
    new_user = User(
        username = user_data.username,
        email = user_data.email
    )
    new_user.set_password(user_data.password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User created successfully"}), 201

## login route
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    try:
        login_data = UserLoginSchema(**data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    
    user = User.query.filter_by(email = login_data.email).first()
    if not user or not user.check_password(login_data.password):
        return jsonify({"error": "Invalid email or password"}), 401
    
    token = generate_jwt(identity=str(user.id))
    return jsonify({"access_token": token}), 200

## logout route
@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    jti = get_jwt()["jti"]
    jwt_blacklist.add(jti)
    current_user_id = get_jwt_identity()
    return jsonify({"message": f"User {current_user_id} logged out successfully"}), 200
