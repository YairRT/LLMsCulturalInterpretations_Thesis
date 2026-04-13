from sqlalchemy import Column, Integer, ForeignKey, String, Float
from sqlalchemy.orm import relationship
from app.models.base import Base
from app.config import TableNames


class AIAnalysis(Base):
    __tablename__ = TableNames.AI_ANALYSIS

    id = Column(Integer, primary_key=True)
    sample_id = Column(Integer, ForeignKey(TableNames.SAMPLES + ".id"), nullable=False)
    summary = Column(String, nullable=False)
    linguistic_cues = Column(String, nullable=False)
    emotional_signals = Column(String, nullable=False)
    ambiguity_note = Column(String, nullable=True)
    suggested_label = Column(String, nullable=False)
    confidence_score = Column(Float, nullable=False)
    confidence_explanation = Column(String, nullable=True)
    raw_response = Column(String, nullable=False)
    model_name = Column(String, nullable=False)
    version = Column(String, nullable=False)
    
    sample = relationship("Sample", back_populates="ai_analysis")
    annotations = relationship("Annotation", back_populates="ai_analysis")


