# Commandes des cibles Docker — BruteForceTool

Aide-mémoire des commandes pour builder, lancer et attaquer les 4 cibles de test.

> **Identifiant commun à toutes les cibles** : `admin` / `password`
> Les identifiants sont centralisés dans `docker/credentials.env` et injectés au build via `docker/build-all.sh`.

---

## Build de toutes les cibles (en une commande)

```bash
chmod +x docker/build-all.sh
./docker/build-all.sh
```

Le script build les 4 images en passant `TEST_USER` / `TEST_PASSWORD` depuis `docker/credentials.env`.
Pour changer les identifiants partout : modifier `docker/credentials.env` puis relancer le script.

---

## 1. HTTP Basic Auth (nginx)

| | |
|---|---|
| Image | `bruteforce-target` |
| Dossier | `docker/http-basic/` |
| Port | `8080` → `80` |
| Compte | `admin` / `password` |

**Build (seule)**
```bash
docker build -t bruteforce-target docker/http-basic/
```

**Lancement**
```bash
docker run -d -p 8080:80 bruteforce-target
```

**Attaque**
```bash
python main.py --host localhost -l admin -w wordlist/dictionnaries/rockyou.txt -P http -p 8080
```

---

## 2. HTTP Form Login (Flask)

| | |
|---|---|
| Image | `http-form` |
| Dossier | `docker/http-form/` |
| Port | `8081` → `5000` |
| Compte | `admin` / `password` |

**Build (seule)**
```bash
docker build -t http-form docker/http-form/
```

**Lancement**
```bash
docker run -d -p 8081:5000 http-form
```

**Attaque**
```bash
python main.py --host localhost -l admin -w wordlist/dictionnaries/rockyou.txt -P http_form -p 8081
```

---

## 3. SSH (OpenSSH)

| | |
|---|---|
| Image | `ssh-target` |
| Dossier | `docker/ssh/` |
| Port | `2222` → `22` |
| Compte | `admin` / `password` |

**Build (seule)**
```bash
docker build -t ssh-target docker/ssh/
```

**Lancement**
```bash
docker run -d -p 2222:22 ssh-target
```

**Attaque**
```bash
python main.py --host localhost -l admin -w wordlist/dictionnaries/rockyou.txt -P ssh -p 2222
```

---

## 4. FTP (vsftpd)

| | |
|---|---|
| Image | `ftp-target` |
| Dossier | `docker/ftp/` |
| Port | `2121` → `21` |
| Compte | `admin` / `password` |

**Build (seule)**
```bash
docker build -t ftp-target docker/ftp/
```

**Lancement**
```bash
docker run -d -p 2121:21 ftp-target
```

**Attaque**
```bash
python main.py --host localhost -l admin -w wordlist/dictionnaries/rockyou.txt -P ftp -p 2121
```

---

## Commandes utiles

```bash
docker ps                 # conteneurs en cours
docker ps -a              # tous les conteneurs (y compris arrêtés)
docker logs <id|nom>      # logs d'un conteneur
docker stop <id|nom>      # arrêter un conteneur
docker rm <id|nom>        # supprimer un conteneur arrêté
```
