import os

from dotenv import load_dotenv

load_dotenv()  # read .env into environment variables


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    DEBUG = os.getenv("FLASK_DEBUG") == "1"