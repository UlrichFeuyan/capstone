
# Corporate OS - Backend API

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)

API backend pour la gestion des tables de capitalisation (Cap Table) avec authentification JWT et génération de certificats PDF.

## Fonctionnalités

- ✅ Authentification JWT sécurisée
- ✅ Gestion des actionnaires
- ✅ Émission d'actions
- ✅ Génération de certificats PDF
- ✅ Audit trail des opérations
- ✅ Rôles utilisateur (Admin/Shareholder)

## Structure du Projet


```
capstone/
├── capstone-backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── crud.py
│   │   ├── security.py
│   │   ├── dependencies.py
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── shareholders.py
│   │   │   ├── issuances.py
│   │   │   └── audit.py
│   │   └── utils/
│   │       ├── pdf_generator.py
│   │       └── audit_log.py
│   ├── migrations/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
├── .env.example
├── docker-compose.yml
└── README.md

```

## Installation

### Prérequis

- Python 3.11+
- PostgreSQL 15+
- Docker (optionnel)

### Configuration

1. Copier le fichier d'environnement :
```bash
cp .env.example .env
```

2. Modifier les variables dans `.env` :
```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost/corporate_os
SECRET_KEY=votre_cle_secrete
```

### Avec Docker (optionnel)

```bash
docker-compose up --build
```

### Sans Docker

1. Créer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate.bat  # Windows
```

2. Installer les dépendances :
```bash
pip install -r backend/requirements.txt
```

3. Appliquer les migrations :
```bash
alembic upgrade head
```

4. Démarrer le serveur :
```bash
uvicorn backend.app.main:app --reload
```

## API Endpoints

### Authentification

| Méthode | Endpoint       | Description          |
|---------|----------------|----------------------|
| POST    | `/api/token`   | Obtenir un token JWT |

Exemple de requête :
```bash
curl -X POST "http://localhost:8000/api/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin@test.com&password=adminpass"
```

### Actionnaires

| Méthode | Endpoint              | Description                     |
|---------|-----------------------|---------------------------------|
| GET     | `/api/shareholders`   | Lister tous les actionnaires    |
| POST    | `/api/shareholders`   | Créer un nouvel actionnaire     |

### Émissions d'actions

| Méthode | Endpoint                     | Description                          |
|---------|------------------------------|--------------------------------------|
| POST    | `/api/issuances`             | Émettre de nouvelles actions         |
| GET     | `/api/issuances/<id>/certificate` | Télécharger le certificat PDF    |

## Documentation Interactive

Accédez à la documentation Swagger UI :
```
http://localhost:8000/docs
```

Ou la documentation Redoc :
```
http://localhost:8000/redoc
```

## Utilisateurs de Test

- **Admin**:
  - Email: `admin@test.com`
  - Password: `adminpass`

- **Actionnaire**:
  - Email: `shareholder@test.com`
  - Password: `shareholderpass`

## Problème d'Authentification

Si vous rencontrez l'erreur `422 Unprocessable Entity` lors du login, assurez-vous que :

1. Le `grant_type` est bien `password`
2. Le format des données est `x-www-form-urlencoded`
3. Les champs obligatoires sont fournis

Exemple de requête valide :
```bash
curl -X POST "http://localhost:8000/api/token" \
     -d "grant_type=password&username=admin@test.com&password=adminpass"
```

## Développement

### Lancer les tests

```bash
pytest backend/tests -v
```

### Générer une nouvelle migration

```bash
alembic revision --autogenerate -m "description_des_changements"
alembic upgrade head
```

## Licence

MIT License - Copyright (c) 2025
```

Ce README fournit :
1. Une vue d'ensemble du projet
2. Des instructions d'installation détaillées
3. La documentation des endpoints API
4. La solution au problème d'authentification 422
5. Les informations pour les contributeurs

Vous pouvez le personnaliser selon vos besoins spécifiques.