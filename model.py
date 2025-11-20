from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import func


db = SQLAlchemy()


class BaseClass(db.Model):
    __abstract__ = True
    created_at = db.Column(db.DateTime, default=func.now())  
    updated_at = db.Column(db.DateTime, default=func.now(), onupdate=func.now())


class Users(BaseClass):
    __tablename__ = 'users'  
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)  
    email = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)



class Tokens(db.Model):
    __tablename__ = 'tokens'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # Foreign key to Users
    token = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    expired_at = db.Column(db.DateTime, nullable=False)