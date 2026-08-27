import os  
from dotenv import load_dotenv
  
basedir = os.path.abspath(os.path.dirname(__file__))  
load_dotenv(os.path.join(basedir, '.env'))
  
class Config(object):  
    DATABASE_URL = os.environ.get("DATABASE_URL")

    if DATABASE_URL:
        # Neon supplies a PostgreSQL URL, often with sslmode=require.
        SQLALCHEMY_DATABASE_URI = DATABASE_URL.replace(
            "postgres://", "postgresql+psycopg2://", 1
        ).replace("postgresql://", "postgresql+psycopg2://", 1)
    else:
        HOST = str(os.environ.get("DB_HOST", ""))
        DATABASE = str(os.environ.get("DB_DATABASE", ""))
        USERNAME = str(os.environ.get("DB_USERNAME", ""))
        PASSWORD = str(os.environ.get("DB_PASSWORD", ""))
        SQLALCHEMY_DATABASE_URI = (
            "mysql+pymysql://"
            + USERNAME
            + ":"
            + PASSWORD
            + "@"
            + HOST
            + "/"
            + DATABASE
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False  
    SQLALCHEMY_RECORD_QUERIES = True  
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}
