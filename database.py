from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# Database URL (Here we are using SQLite, stored locally as test.db)
URL_DB = "sqlite:///./test.db"

# Create a database engine (responsible for DB connection)
# 'check_same_thread=False' allows SQLite to be accessed from different threads (needed in FastAPI)
Engine = create_engine(url=URL_DB, connect_args={'check_same_thread': False})

# Create a session factory,u don’t talk to the DB directly; the session handles the DB connection for you.
# autoflush=False -> changes are not automatically pushed to DB until commit
# autocommit=False -> we control transactions manually
SessionLocal  = sessionmaker(bind=Engine, autoflush=False, autocommit=False)

# Base class for ORM models
# All our DB models (tables) will inherit from this Base
Base = declarative_base()
