from marshmallow import Schema, fields

from marshmallow import Schema, fields, validate

class DatabaseConnectionTrainingSchema(Schema):
    file = fields.Raw(required=False)  

    client_name = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Client name is required"})
    db_name = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Database name is required."})
    host = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Host is required."})
    user_name = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "User name is required."})
    password = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Password is required."})


class SqlExecutionSchema(Schema):
    sql_query = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Sql query is required"})
    client_name=fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "Client name is required"})
 


class CsvFileSchema(Schema):
    df = fields.Str(required=True, validate=validate.Length(min=1), error_messages={"required": "datafrane is required"})
 


class AddingDataSchema(Schema):
    question=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"question is required."})
    client_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"client name is required"})
    sql=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"sql query which need to added in vectorDB"})
    ddl=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"ddl query which need to added in vectorDB"})
    documentation=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"document which need to added in vectorDB"})





class GetDataSchema(Schema):
    client_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"client name is required"})




class RemoveDataSchema(Schema):
    id=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"id is required"})
    client_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"client_name  is required."})



class SqlQueryGenerateSchema(Schema):
    client_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"client_name  is required"})
    question=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"question is required"})
    model_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"Model name is required"})


class DeleteClientSchema(Schema):
    id=fields.Int(required=True,validate=validate.Length(min=1),error_messages={"required":"id is required"})

class QuestionAnswerSchema(Schema):
    client_name=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"client_name  is required"})
    question=fields.Str(required=False,validate=validate.Length(min=1),error_messages={"required":"question is required"})

class StoreDatabaseDataSchema(Schema):
    database=fields.Str(required=True,validate=validate.Length(min=1),error_messages={"required":"client_name is required"})


class SignupSchema(Schema):
    username = fields.Str(required=True, validate=validate.Length(min=1,max=20))
    email = fields.Email(required=True, validate=validate.Length(min=1))
    password = fields.Str(required=True, validate=validate.Length(min=6))

class LoginSchema(Schema):
    username = fields.Str(required=True, validate=validate.Length(min=1))
    password = fields.Str(required=True, validate=validate.Length(min=6))


class ChangeSchema(Schema):
    oldpassword = fields.Str(required=True, validate=validate.Length(min=6))
    newpassword = fields.Str(required=True, validate=validate.Length(min=6))


class GreetSchema(Schema):
    Message=fields.Str(required=True, validate=validate.Length(min=1))
    