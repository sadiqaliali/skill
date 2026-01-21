from sqlmodel import create_engine, Session
from config.settings import settings

engine = create_engine(settings.database_url, echo=True)

def get_db():
    with Session(engine) as session:
        yield session
