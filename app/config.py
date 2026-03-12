import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = os.getenv('SECRET_KEY')

    DB_HOST = os.getenv('DB_HOST')
    DB_NAME = os.getenv('DB_NAME')
    DB_USER = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_PORT = os.getenv('DB_PORT')

    DATABASE_CONFIG = {
        'host' : DB_HOST,
        'database' : DB_NAME,
        'user' : DB_USER,
        'password' : DB_PASSWORD,
        'port' : DB_PORT
    }
   
    # SECRET_KEY = os.getenv('SECRET_KEY')

    # SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')

    # SQLALCHEMY_TRACK_MODIFICATIONS = False