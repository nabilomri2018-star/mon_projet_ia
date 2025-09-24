FROM python:3.9

WORKDIR /app

# Copier uniquement requirements d'abord pour profiter du cache Docker
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier le reste du code
COPY . .

# Port exposé (documentation)
EXPOSE 5000

# Commande de démarrage
CMD ["python", "app.py"]
