from  flask_restful import Resource
from  flask import jsonify, request
from serialiser import DatabaseConnectionTrainingSchema,AddingDataSchema,GetDataSchema,RemoveDataSchema,GreetSchema
from decorator import create_specs_from_schema,create_specs_from_schema_user
from serialiser import SignupSchema,LoginSchema
from  flasgger import swag_from
import flask
import app
from logger.logger_file import logger
from validator import validate_api,headers
from model import Users,db
import jwt
from  helper import SECRET_KEY,AUTH_KEY
from datetime import datetime
from model import Users,Tokens,db
from helper import insert_token_into_db,token_required

def insert_into_database(username, password, email):
    try:
        password = jwt.encode({"password": password}, SECRET_KEY, algorithm="HS256")
        new_user = Users(username=username,email=email,password=password)
        db.session.add(new_user)
        db.session.commit()
    except Exception as e:
        print("insertion error->",str(e))




def check_user_exist(email, username):
    user_exists = Users.query.filter_by(username=username).first()
    if user_exists:
        raise ValueError(105)
    email_exist = Users.query.filter_by(email=email).first()
    if email_exist:
        raise ValueError(106)
    


class Signup(Resource):
    specs_dict=create_specs_from_schema(summary="Signing up a new user",schema=SignupSchema,tag="User")
    @swag_from(specs_dict)
    def post(self):
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        check_user_exist(email=email, username=username) 
        insert_into_database(email=email, username=username, password=password)
        return jsonify({"errorCode": 0, "errorMessage" : "Successfully Registered"})  


class Login(Resource):
    specs_dict = create_specs_from_schema(schema=LoginSchema, summary="Logging in the user", tag="User")
    @swag_from(specs_dict)
    def post(self):
        data = request.get_json()
        print("data",data)
        username=data.get("username")
        password=data.get("password")
        time = datetime.now()
        time = str(time)
        if not (username and password):
            raise ValueError(101)   
        current_user = Users.query.filter_by(username=username).first()
        password_token = jwt.encode({"password": password}, SECRET_KEY, algorithm="HS256")
        auth_token = jwt.encode({"username": username, "password": password}, AUTH_KEY, algorithm="HS256",)
        jwt.decode(auth_token,AUTH_KEY,algorithms="HS256")
        if not current_user:
            raise ValueError(108)
        if current_user.password!=password_token:
            raise ValueError(107)
        user_id = current_user.id
        insert_token_into_db(auth_token,user_id)
        return jsonify({"errorCode":0, "errorMessage": "Login successful!", "token":auth_token})
    



from flask import request, jsonify, g


class Greet(Resource):
    specs_dict=create_specs_from_schema_user(schema=GreetSchema,summary="greeting",tag="My Api",method="get",tokenrequired=True)
    @swag_from(specs_dict)
    @token_required
    def get(self):
        message=request.args.get("Message")
        print("message")
        user_id=g.user_id
        return  jsonify({"errorCode":0,"errorMessage":f"Hey {message} How are you","user_id":user_id})





