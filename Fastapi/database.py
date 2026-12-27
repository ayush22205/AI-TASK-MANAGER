from sqlalchemy import  create_engine 
from sqlalchemy.orm import declarative_base , sessionmaker 
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.environ["DATABASE_URL"]

engine = create_engine(URL)

SessionLocal = sessionmaker(bind = engine)

Base= declarative_base()



def get_db():
    db =SessionLocal()
    try:
        yield db
    finally:
        db.close()



