from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from app.models.base import Base
from app.config import TableNames


class Sample(Base):
    __tablename__ = TableNames.SAMPLES

    id = Column(Integer, primary_key=True)
    tweet_text = Column(String, nullable=False)
    label_tweet = Column(String, nullable=False)
    split = Column(String, nullable=False)

    ai_analysis = relationship("AIAnalysis", back_populates="sample")
    annotations = relationship("Annotation", back_populates="sample")
