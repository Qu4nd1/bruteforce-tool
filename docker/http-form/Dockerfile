# image de base légère avec Python
FROM python:3-alpine     
# dossier de travail dans le conteneur
WORKDIR /app
# copie d'abord les dépendances...
COPY requirements.txt .
# ...et on les installe
RUN pip install --no-cache-dir -r requirements.txt
ARG TEST_USER=admin
ARG TEST_PASSWORD=password
ENV TEST_USER=${TEST_USER}
ENV TEST_PASSWORD=${TEST_PASSWORD}
# puis on copie le code de l'app
COPY app.py .
# documente le port que l'app écoute
EXPOSE 5000
# commande lancée au démarrage du conteneur
CMD ["python", "app.py"]