from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
from model import Base

load_dotenv()
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
database = os.getenv("DB_NAME")

url = f"mysql+pymysql://{user}:{password}@{host}/{database}"
engine = create_engine(url)

Base.metadata.create_all(engine)
print("Tables créées (ou déjà existantes).")