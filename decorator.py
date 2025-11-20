def headers_parameters(input_headers):
    """Generate parameters for headers."""
    return [
        {
            'name': header_name,
            'in': 'header',
            'type': header_info.get('type', 'string'),
            'required': header_info.get('required', False),
            'description': header_info.get('description', '')
        }
        for header_name, header_info in input_headers.items()
    ]

def schema_parameters(schema, use_form_data=True, use_query_data=False):
    """Generate parameters based on the schema."""
    parameters = []
    properties = {}

    if schema is not None:
        for field_name, field in schema().fields.items():
            field_type = type(field).__name__.replace('Field', '').lower()

            if use_query_data:
                parameters.append({
                    'name': field_name,
                    'in': 'query',
                    'type': field_type,
                    'required': field.required
                })
            elif not use_form_data:
                properties[field_name] = {
                    'type': field_type,
                    'required': field.required
                }
            else:
                if field_type == 'raw' and field_name == 'file':
                    parameters.append({
                        'name': field_name,
                        'in': 'formData',
                        'type': 'file',
                        'required': False
                    })
                else:
                    parameters.append({
                        'name': field_name,
                        'in': 'formData',
                        'type': field_type,
                        'required': field.required
                    })

    return parameters, properties

def create_specs_from_schema(summary, tag, schema=None, use_form_data=False, use_query_data=False, headers=None):
    """Create API specifications from schema and headers."""
    parameters = []
    properties = {}

    if headers:
        parameters.extend(headers_parameters(headers))

    schema_params, schema_properties = schema_parameters(schema, use_form_data, use_query_data)
    parameters.extend(schema_params)
    properties.update(schema_properties)

    if properties:
        parameters.append({
            'in': 'body',
            'name': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': properties
            }
        })

    return {
        'summary': summary,
        'parameters': parameters,
        'tags': [tag],
        'responses': {
            '200': {
                'description': 'Request Successful'
            },
            '400': {
                'description': 'Bad Request'
            }
        }
    }



def create_specs_from_schema_user(schema,summary,tag,method,tokenrequired=False):
    parameters = {}
    auth_parameter = {
                'name': "Authorization",
                'in': 'header',
                'required': True,
                'schema' : {
                    'type': 'string',
                    'example' : 'Bearer XXXX'
                }
            }
    
    for field_name, field in schema().fields.items():
        field_type = type(field).__name__.replace('Field', '').lower()
        parameters[field_name] = {'type': field_type}

    if method.upper() == 'POST':

        query_parameters = []
        body_schema = {
            'type': 'object',
            'properties': {}
        }

        for field_name, field_info in parameters.items():
            body_schema['properties'][field_name] = {'type': field_info['type']}

        query_parameters.append({
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': body_schema
        })

    elif method.upper()=="PUT":
        query_parameters = []
        for field_name, field_info in parameters.items():
            query_parameters.append({
                'name': field_name,
                'in': 'formData',
                'required': False,
                'type': field_info['type']
            }),
        query_parameters.append(auth_parameter),
    else:
        query_parameters = []
        for field_name, field_info in parameters.items():
            query_parameters.append({
                'name': field_name,
                'in': 'query',
                'required': False,
                'type': field_info['type'],
            }),
        if tokenrequired:
            query_parameters.append(auth_parameter)
    specs_dict = {
        'summary': summary,
        'parameters': query_parameters,
        'tags': [tag],
        'responses': {
            '200': {
                'description': 'Request Successful'
            }
        },
        'route': 'apidocs',
    }
    

    return specs_dict