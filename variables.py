from dotenv import load_dotenv
import os
load_dotenv()

envs=os.environ

QDRANT_URL=envs.get('QDRANT_URL')
OPENAI_API_KEY=envs.get('OPENAI_API_KEY')
OPENAI_MODEL=envs.get('OPENAI_MODEL')
GROQ_MODEL=envs.get('GROQ_MODEL')
OPENAI_EMBEDDING_MODEL=envs.get('OPENAI_EMBEDDING_MODEL')
HOST=envs.get('HOST1')
DBNAME=envs.get('DBNAME')
PASSWORD=envs.get('PASSWORD')
DBNAME1=envs.get('DBNAME1')
DBNAME2=envs.get('DBNAME2')
DBNAME3=envs.get('DBNAME3')
USER_NAME=envs.get('USER_NAME')
PORT=envs.get('PORT')
PRE_LINK=envs.get('PRE_LINK')
FLASK_ENV=envs.get('FLASK_ENV')
FLASK_APP=envs.get('FLASK_APP')
LLAMA3_URL=envs.get('LLAMA3_URL')
DATABASE_CLIENT_CODE="database"

DATABASE_CLIENT_PASSWORD="database"
BASE_URL=envs.get('BASE_URL')


DATABASE_CLIENT_CODE=envs.get('DATABASE_CLIENT_CODE')

DATABASE_CLIENT_PASSWORD=envs.get('DATABASE_CLIENT_PASSWORD')

MODEL_API = {
    "Model1": "gpt-4o-mini",
    "Model2": "groq/llama-3.3-70b-versatile"
}

