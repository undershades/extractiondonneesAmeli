from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from model import Departement, Formation

load_dotenv()
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
database = os.getenv("DB_NAME")

url = f"mysql+pymysql://{user}:{password}@{host}/{database}"
engine = create_engine(url)
Session = sessionmaker(bind=engine)
session = Session()

# Formations dont le nom commence par 'BUT'
print("=== Formations BUT ===")
buts = session.query(Formation).filter(Formation.nom.like("BUT%")).all()
for f in buts:
    print(f)

# Formations du département INFO
print("\n=== Formations INFO ===")
dep_info = session.query(Departement).filter(Departement.code == "INFO").first()
for f in dep_info.formations:
    print(f)

# Nombre de formations par département
print("\n=== Nombre de formations par département ===")
resultats = session.query(Departement.nom, func.count(Formation.id)) \
    .join(Formation) \
    .group_by(Departement.nom).all()
for nom, nb in resultats:
    print(f"{nom} : {nb} formation(s)")

session.close()