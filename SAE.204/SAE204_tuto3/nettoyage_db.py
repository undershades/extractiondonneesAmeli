from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
url = f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
url += f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
engine = create_engine(url)

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS formation"))
    conn.execute(text("DROP TABLE IF EXISTS departement"))
    conn.commit()
    print("Tables de test supprimées.")