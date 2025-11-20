from marshmallow import ValidationError 
from flask import jsonify,request
from dotenv import load_dotenv
import os
from functools import wraps
from datetime import datetime
import re
from datetime import datetime, timedelta
from model import Users,Tokens,db


load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
AUTH_KEY = os.getenv('AUTH_KEY')
DB_CONFIG = {
    "host": os.getenv('DB_HOST'),
    "user": os.getenv('DB_USER'),
    "password": os.getenv('DB_PASSWORD'),
    "database": os.getenv('DB_DATABASE')
}


def insert_token_into_db(token,user_id):
    created_at = datetime.now()
    expired_at = created_at + timedelta(hours=2)
    token_in_db = Tokens.query.filter_by(user_id=user_id).first()
    if not token_in_db:
        token = Tokens(
            token = token,
            user_id = user_id,
            created_at = created_at,
            expired_at = expired_at
        )
        db.session.add(token)
    else:    
        token_in_db.token = token
        token_in_db.created_at = created_at
        token_in_db.expired_at = expired_at
    db.session.commit()

from flask import request, g, jsonify



def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "Authorization" not in request.headers:
            raise ValueError(121)
        token = request.headers.get('Authorization').split(" ")[1]
        token_in_db = Tokens.query.filter_by(token = token).first()
        if not token_in_db:
            raise ValueError(123)
        expired_at = token_in_db.expired_at
        if datetime.now()>expired_at:
            raise ValueError(120)
        user_id = token_in_db.user_id
        user = Users.query.filter_by(id=user_id).first()

        g.user_id = token_in_db.user_id

        return f(*args,**kwargs)

    return decorated