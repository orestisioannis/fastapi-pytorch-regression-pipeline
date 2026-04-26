from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://admin:pass@localhost:5432/fapdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        