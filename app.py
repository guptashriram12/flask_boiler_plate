from flask import Flask
from flask_restful import Api
from flasgger import Swagger
from flask_cors import CORS
from dotenv import load_dotenv
import os
from error_handler import ErrorHandlerMiddleware
from api import Onboarding
from model import db
#
app = Flask(__name__)
api = Api(app)

# DB_CONFIG = {
#     "host": os.getenv('HOST'),
#     "user": os.getenv('USER_NAME'),
#     "password": os.getenv('PASSWORD'),
#     "database": os.getenv('DBNAME')
# }


# app.config['SQLALCHEMY_DATABASE_URI'] = \
#     f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:3306/{DB_CONFIG['database']}"

import os
import urllib.parse

DB_CONFIG = {
    "host": os.getenv('HOST'),
    "user": os.getenv('USER_NAME'),
    "password": urllib.parse.quote_plus(os.getenv('PASSWORD')),  # encode special chars
    "database": os.getenv('DBNAME')
}

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
    f"@{DB_CONFIG['host']}:3306/{DB_CONFIG['database']}"
)



app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

errorHandle = ErrorHandlerMiddleware(app)


envs=os.environ


DEFAULT_ENDPOINT = 'localhost:5000'



DEFAULT_CONFIG = {
        "headers": [
        ],
        "specs": [
            {
                "endpoint": DEFAULT_ENDPOINT,
                "route": '/{}.json'.format(DEFAULT_ENDPOINT),
                "rule_filter": lambda rule: True,  
                "model_filter": lambda tag: True,  
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/swagger/",
        "title" :"My Project"
    }

Swagger(app,config=DEFAULT_CONFIG)

api.add_resource(Onboarding.Signup , '/sign_up')
api.add_resource(Onboarding.Login , '/login')
api.add_resource(Onboarding.Greet,'/greet')



if __name__ == '__main__':
    app.run(debug=True)


