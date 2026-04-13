from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import Config
from app.models.base import Base
from app.models.sample import Sample
from app.models.annotation import Annotation
from app.models.ai_analysis import AIAnalysis



engine = create_engine(Config.DATABASE_URL)

def init_db():
    Base.metadata.create_all(engine)

def get_session():
    Session = sessionmaker(bind=engine)
    return Session()

def add_to_db(session, instances):
    session.add_all(instances)
    session.commit()

def erasse_table(session, table):
    session.query(table).delete()
    session.commit()

if __name__ == "__main__":
    init_db()


# How to run this file:
# python -m app.db