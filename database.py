from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sqlite3
from settings import Settings


engine = create_engine("sqlite:///database.db")

session = sessionmaker(engine)


settings = Settings()

def get_session():
    return session

