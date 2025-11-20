from functools import wraps
from flask import request, jsonify
from flasgger import swag_from

def dynamic_swagger_doc(schema):
    """
    Automatically generate Swagger documentation based on Marshmallow schema
    """
    def decorator(f):
        @wraps(f)
        @swag_from({
            'parameters': [
                {
                    'name': field_name,
                    'in': 'formData',
                    'required': field_obj.required,
                    'schema': {
                        'type': field_obj.__class__.__name__.lower()
                    }
                } for field_name, field_obj in schema().fields.items()
            ],
            'responses': {
                200: {
                    'description': 'Successful Response',
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'message': {'type': 'string', 'example': 'Success'}
                        }
                    }
                },
                400: {
                    'description': 'Validation Error',
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'errors': {'type': 'string'}
                        }
                    }
                }
            }
        })
        def wrapper(*args, **kwargs):
            json_data = request.get_json()
            errors = schema().validate(json_data)
            if errors:
                return jsonify(errors), 400
            return f(*args, **kwargs)
        return wrapper
    return decorator
