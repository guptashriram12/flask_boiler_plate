
from  flask import jsonify, request
from variables import DATABASE_CLIENT_CODE,DATABASE_CLIENT_PASSWORD
headers = {
    'clientCode': {
        'type': 'string',
        'required': True,
        'default':"XXXX"
    },
    'clientPwd': {
        'type': 'string',
        'required': True,
        'default':"XXXX"
    }
}





def validate_api(func):
    def wrapper(*args, **kwargs):
        client_code = request.headers.get("clientCode")
        client_token = request.headers.get("clientPwd")
        
        if client_code != DATABASE_CLIENT_CODE or client_token != DATABASE_CLIENT_PASSWORD:
            raise ValueError(11019)
        return func(*args, **kwargs)

    return wrapper