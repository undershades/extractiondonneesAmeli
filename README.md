# Extraction de données de santé (Ameli)

Projet de BUT Informatique (SAÉ 2.04). Les données ouvertes de l'Assurance Maladie
sont collectées via l'API de [data.ameli.fr](https://data.ameli.fr), puis rangées dans une base MySQL
distante, à travers l'ORM SQLAlchemy.

## Ce que fait le projet

- **Exploration de l'API** : structure et volume de 7 jeux de données (démographie des professionnels,
  secteurs conventionnels, honoraires, prescriptions, patientèle…).
- **Collecte paginée** : récupération de tous les enregistrements d'un jeu, 100 par 100.
- **Tables de dimensions** : régions, départements, professions de santé, tranches d'âge, sexe,
  types d'exercice, secteurs conventionnels, types d'honoraires et de prescriptions.
- **Insertion idempotente** : chaque valeur n'est ajoutée que si elle n'existe pas déjà,
  donc un script peut être relancé sans créer de doublons.
- **Vérification** : comptage des lignes de chaque table, comparé aux volumes attendus.

## Organisation

```
SAE.204/
├── SAE204_tuto2/            # prise en main de SQLAlchemy
│   ├── connexion.py         # test de connexion à la base
│   ├── model.py             # modèles ORM d'exemple
│   ├── create_table_*.py    # création des tables, en SQL brut puis en ORM
│   ├── insert_table*_*.py   # insertions, SQL brut et ORM
│   └── select_table*_*.py   # requêtes, SQL brut et ORM
└── SAE204_tuto3/            # collecte des données Ameli
    ├── exploration_api.py   # aperçu des jeux de données
    ├── utils_api.py         # collecte paginée générique
    ├── models_dimensions.py # modèles des tables de dimensions
    ├── create_tables.py     # création des tables
    ├── collecte_dim_*.py    # remplissage des dimensions
    ├── verification.py      # contrôle du contenu de la base
    └── nettoyage_db.py      # suppression des tables de test du tuto 2
```

## Installation

Python 3 et une base MySQL accessible (le projet utilisait Alwaysdata).

```bash
pip install sqlalchemy pymysql python-dotenv requests
```

Créez un fichier `.env` dans le dossier du script lancé. Ne le publiez jamais :

```
DB_USER=...
DB_PASSWORD=...
DB_HOST=...
DB_NAME=...
```

## Lancer

```bash
cd SAE.204/SAE204_tuto3
python create_tables.py
python collecte_dim_geo_professions.py
python collecte_dim_activite.py
python collecte_dim_financier.py
python verification.py
```

## Stack

Python · requests · SQLAlchemy · PyMySQL · MySQL · python-dotenv

## Auteur

Sébastien Mardaus, BUT Informatique, IUT de Créteil-Vitry.
