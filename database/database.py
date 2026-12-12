from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from settings import Settings


engine = create_engine("sqlite:///database.db")

session = sessionmaker(engine)



def get_session():
    return session
