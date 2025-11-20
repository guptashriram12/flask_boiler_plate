import traceback
from flask import jsonify, request
from logger.logger_file import logger

class ErrorHandlerMiddleware:
    def __init__(self, app):
        self.app = app
        self.register_error_handler()

    def register_error_handler(self):
        self.app.register_error_handler(Exception, self.process_exception)

    def process_exception(self, exception):
        logger.info("\n".join(traceback.format_tb(exception.__traceback__)))
        error_message = str(exception)
        err_msg = ''
        error_code = 1

        try:
            err_msg, error_code = eval(error_message)
        except Exception:
            error_code = error_message
            if not str(error_code).isdigit():
                err_msg = error_code

        if str(error_code).isdigit():
            if int(error_code) == 1:
                err_msg = "Oops, something went wrong!"
            else:
                err_msg = err_msg or self.get_error_msg(error_code)
            response = jsonify({"errorCode": int(error_code), "errorMessage": err_msg})
        else:
            response = jsonify({"errorCode": 1, "errorMessage": "Oops, something went wrong!"})

        if hasattr(request, 'logObj'):
            code = 11000
            if str(error_code).isdigit():
                code = int(error_code)
            tb_list = traceback.format_tb(exception.__traceback__)
            request.logObj.print_log(str(tb_list), "error")
            request.logObj.print_log(f"{code} - {err_msg}", "error")

        return response





    def get_error_msg(self, error_code):
        error_messages = {
                    101: "Please provide valid input, one or more fields are empty",
                    102 : "Oops ! Something went wrong",
                    103 : "Failed to connect to database",
                    104: "Please provide email address in valid format",
                    105: "Username is taken, please choose a new username to register",
                    106 : "User with this email id already exist",
                    107: "Invalid credentials",
                    108 :"No such user exists"
                }
        
        return error_messages.get(int(error_code), "Unknown Error")