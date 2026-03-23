from pathlib import Path

class TableNames:
    SAMPLES = 'samples'
    AI_ANALYSIS = 'ai_analysis'
    ANNOTATIONS = 'annotations'

class Paths:
    BASE_DIR = Path(__file__).parents[1]
    DATA_DIR = BASE_DIR / 'data'


class Config:
    DATABASE_URL = 'sqlite:///' + str(Paths.BASE_DIR / 'app.db')
