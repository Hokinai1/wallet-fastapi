
# 💳 MON WALLET

## 1. Présentation du projet

Mon Wallet est une application de gestion de portefeuille électronique développée avec Python et FastAPI.

Elle permet aux utilisateurs de créer un compte personnel, d'ouvrir des comptes financiers, d'effectuer des dépôts et des retraits, de consulter leur solde et de suivre l'historique de leurs transactions.

L'application utilise une base de données SQLite pour assurer la persistance des informations.

## 2. Objectifs du projet

- Mettre en pratique la programmation orientée objet avec Python.
- Développer une API REST avec FastAPI.
- Mettre en place un système d'authentification sécurisé.
- Gérer les comptes et les transactions financières.
- Manipuler une base de données SQLite.
- Permettre l'exportation de l'historique des transactions.

## 3. Fonctionnalités principales

### Gestion des utilisateurs
- Inscription.
- Connexion.
- Authentification avec JWT.
- Protection des données personnelles.

### Gestion des comptes
- Création d'un compte épargne.
- Création d'un compte courant.
- Consultation des comptes.
- Consultation des soldes.

### Gestion des transactions
- Effectuer un dépôt.
- Effectuer un retrait.
- Vérifier la disponibilité du solde.
- Consulter l'historique des transactions.
- Exporter l'historique au format CSV.

## 4. Technologies utilisées

- Python
- FastAPI
- SQLite
- Pydantic
- SQL
- HTML
- CSS
- JavaScript
- JWT
- Uvicorn
- Pytest

## 5. Architecture du projet

```text
wallet-project/
│
├── auth/
├── data/
├── dependencies/
├── models/
├── repositories/
├── routers/
├── services/
├── templates/
├── tests/
│
├── .env
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
└── wallet.db
```

## 6. Installation du projet

### Prérequis

- Python 3.10 ou version supérieure.
- Visual Studio Code (facultatif).
- Git (facultatif).

### Cloner le projet

```bash
git clone URL_DU_DEPOT
```

### Accéder au dossier

```bash
cd wallet-project
```

### Créer un environnement virtuel

```bash
python -m venv .venv
```

### Activer l'environnement virtuel sous Windows

```powershell
.venv\Scripts\Activate.ps1
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

## 7. Configuration

Créer un fichier `.env` à la racine du projet.

Y définir les variables nécessaires à l'application, notamment la clé secrète utilisée pour l'authentification JWT et les paramètres des services externes.

Ne jamais publier les clés secrètes ou les mots de passe dans le dépôt Git.

## 8. Lancement de l'application

Depuis le dossier principal du projet, exécuter :

```bash
python -m uvicorn main:app --reload
```

L'application sera accessible à l'adresse :

http://127.0.0.1:8000

## 9. Documentation de l'API

FastAPI fournit une documentation interactive accessible à l'adresse :

http://127.0.0.1:8000/docs

Elle permet de consulter et de tester les différentes routes de l'API.

## 10. Tests

Pour exécuter les tests automatisés :

```bash
pytest
```

## 11. Exportation des transactions

L'application permet aux utilisateurs authentifiés de télécharger leur historique de transactions au format CSV.

Le fichier peut être ouvert et exploité avec Microsoft Excel ou un autre tableur.

## 12. Auteur

Projet réalisé dans le cadre d'un projet de développement Python et FastAPI.
