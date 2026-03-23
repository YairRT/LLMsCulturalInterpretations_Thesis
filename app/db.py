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


if __name__ == "__main__":
    init_db()