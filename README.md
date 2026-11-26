# GestionCabinetMedical

Projet réalisé avec Django 5.2 LTS et Python 3.12.

## Applications

- `AccountApp` : User, Doctor, Patient, Specialty.
- `AppointmentApp` : Appointment.

## Installation sous Windows (PowerShell)

Depuis le dossier qui contient `manage.py` :

```powershell
# Créer l'environnement demandé par le sujet si ce n'est pas déjà fait
uv venv env --python 3.12

# Installer Django 5.2 dans cet environnement
uv pip install --python .\env\Scripts\python.exe "Django==5.2.*"

# Créer les migrations puis les appliquer
uv run --python .\env\Scripts\python.exe manage.py makemigrations AccountApp AppointmentApp
uv run --python .\env\Scripts\python.exe manage.py migrate

# Vérifier les migrations
uv run --python .\env\Scripts\python.exe manage.py showmigrations

# Créer un compte administrateur
uv run --python .\env\Scripts\python.exe manage.py createsuperuser

# Démarrer le serveur
uv run --python .\env\Scripts\python.exe manage.py runserver
```

Ouvrir ensuite :
- Site local : http://127.0.0.1:8000/
- Administration : http://127.0.0.1:8000/admin/

## Important

- `AUTH_USER_MODEL = "AccountApp.User"` est déjà configuré dans `settings.py`.
- Il faut conserver ce réglage avant la toute première migration.
- La base SQLite est créée sous `GestionCabinetMedical.sqlite3`.
- Les fichiers PDF des ordonnances sont enregistrés dans `media/prescriptions/`.
- `clean()` et les validateurs sont exécutés par les formulaires/admin ou par `full_clean()`, pas automatiquement par `save()`.

## Dépôt GitHub

Après avoir vérifié le projet :

```powershell
git init
git add .
git commit -m "Initialisation du projet Django GestionCabinetMedical"
git branch -M main
```

Créer un dépôt vide sur GitHub nommé `GestionCabinetMedical`, puis copier l'URL HTTPS du dépôt :

```powershell
git remote add origin https://github.com/VOTRE-NOM/GestionCabinetMedical.git
git push -u origin main
```

Remplacer `VOTRE-NOM` par votre identifiant GitHub.

## Captures demandées

1. Capturer `AccountApp/models.py` et `AppointmentApp/models.py` dans VS Code.
2. Ouvrir `GestionCabinetMedical.sqlite3` avec DB Browser for SQLite.
3. Faire une capture de l'onglet Database Structure montrant les tables et leurs colonnes.
4. Déposer le lien GitHub et les deux captures sur la plateforme du cours.
