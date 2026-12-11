import sqlite3
from settings import Settings

settings = Settings()

def connect_database():
    con = sqlite3.connect(settings.name_database)
    con.row_factory = sqlite3.Row
    return con

