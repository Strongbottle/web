from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session
from sqlalchemy import create_engine

Base = declarative_base()
engine = create_engine("postgresql+psycopg2://sharrite@localhost:5432/sharrite")
Session = scoped_session(sessionmaker(bind=engine))
