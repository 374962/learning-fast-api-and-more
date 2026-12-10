import sqlite3
from settings import Settings

settings = Settings()

def connect_database():
    return sqlite3.connect(settings.name_database)

