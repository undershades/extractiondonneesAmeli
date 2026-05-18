from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os, requests
from models_dimensions import TypeHonoraire, TypePrescription

load_dotenv()
url = f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
url += f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
engine = create_engine(url)
session = sessionmaker(bind=engine)()

BASE = "https://data.ameli.fr/api/explore/v2.1/catalog/datasets"

print("=== Collecte types d'honoraires et prescriptions ===")

HONORAIRES = [
    ("Honoraires sans dépassement", None, None),
    ("Dépassements", None, None),
    ("Taux de dépassement", "Secteur 2", None),
    ("Taux de dépassement", "Secteur 2 non OPTAM", None),
    ("Taux de dépassement", "Secteur 2 OPTAM", None),
]
for n1, n2, n3 in HONORAIRES:
    if not session.query(TypeHonoraire).filter_by(niveau_1=n1, niveau_2=n2, niveau_3=n3).first():
        session.add(TypeHonoraire(niveau_1=n1, niveau_2=n2, niveau_3=n3))
session.commit()
print(f" Types d'honoraires : {session.query(TypeHonoraire).count()}")

resp = requests.get(
    f"{BASE}/prescriptions/records",
    params={"select": "libelle_poste_prescription", "group_by": "libelle_poste_prescription", "limit": 100}
)
for rec in resp.json()["results"]:
    libelle = rec.get("libelle_poste_prescription")
    if libelle and not session.query(TypePrescription).filter_by(libelle=libelle).first():
        session.add(TypePrescription(libelle=libelle))
session.commit()
print(f" Types de prescriptions : {session.query(TypePrescription).count()}")

session.close()
print("=== Terminé ===")