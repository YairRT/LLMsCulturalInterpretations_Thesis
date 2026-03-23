from sqlalchemy import Column, Integer, ForeignKey, Boolean, DateTime, String
from sqlalchemy.orm import relationship
from app.models.base import Base
from datetime import datetime
from app.config import TableNames


class Annotation(Base):
    __tablename__ = TableNames.ANNOTATIONS

    id = Column(Integer, primary_key=True)
    sample_id = Column(Integer, ForeignKey(TableNames.SAMPLES + ".id"), nullable=False)
    ai_analysis_id = Column(Integer, ForeignKey(TableNames.AI_ANALYSIS + ".id"), nullable=False)
    annotation_label = Column(String, nullable=False)
    ai_label = Column(String, nullable=False)
    is_disagreement = Column(Boolean, nullable=False)
    is_useful = Column(Boolean, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    version = Column(String, nullable=False)

    sample = relationship("Sample", back_populates="annotations")
    ai_analysis = relationship("AIAnalysis", back_populates="annotations")
