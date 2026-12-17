# bruteforce-tool

Outil de bruteforce en ligne de commande, développé en Python dans le cadre du projet B4 (ETML, P_App 183). Il teste des couples identifiant / mot de passe contre des services **HTTP** (Basic Auth et formulaire de login), **SSH** et **FTP**, à partir d'un dictionnaire de mots de passe.

## ⚠️ Avertissement légal

This tool is intended for authorized security testing and educational purposes only. Only use it against systems you own or have explicit written permission to test. Unauthorized access to computer systems is illegal and is your sole responsibility.

## Fonctionnalités

- 4 modes d'attaque : HTTP Basic Auth (`http`), HTTP formulaire (`http_form`), SSH (`ssh`), FTP (`ftp`)
- Architecture modulaire : un moteur générique (`core/`) dispatche vers le bon module de protocole (`protocoles/`)
- Affichage de la progression pendant le parcours du dictionnaire
- Gestion propre des erreurs (cible injoignable, dictionnaire manquant, interruption Ctrl+C)
- Cibles de test Docker fournies pour s'exercer en local, sans rien casser

## Prérequis

- Python 3.x et pip
- Docker (pour lancer les cibles de test)
- Dépendances Python : `requests`, `paramiko` (installées via `requirements.txt`)

## Installation

```
git clone <url-du-repo>
cd bruteforce-tool
pip install -r requirements.txt
```

## Cibles de test (Docker)

Chaque cible embarque un compte volontairement faible : **admin / password**.

| Cible       | Build                                                  | Run                                          | Port | Compte           |
|-------------|--------------------------------------------------------|----------------------------------------------|------|------------------|
| HTTP Basic  | `docker build -t bruteforce-target docker/http-basic/` | `docker run -d -p 8080:80 bruteforce-target` | 8080 | admin / password |
| HTTP form   | `docker build -t http-form docker/http-form/`          | `docker run -d -p 8081:5000 http-form`       | 8081 | admin / password |
| SSH         | `docker build -t ssh-target docker/ssh/`               | `docker run -d -p 2222:22 ssh-target`        | 2222 | admin / password |
| FTP         | `docker build -t ftp-target docker/ftp/`               | `docker run -d -p 2121:21 ftp-target`        | 2121 | admin / password |

Vérifier que la cible tourne : `docker ps`.

## Utilisation

```
python main.py --host <hôte> -l <login> -w <chemin_wordlist> -P <protocole> [-p <port>]
```

| Argument            | Description                                                        |
|---------------------|-------------------------------------------------------------------|
| `--host`            | Hôte de la cible (ex. `127.0.0.1`) — requis                        |
| `-l`, `--login`     | Nom d'utilisateur à tester (ex. `admin`) — requis                 |
| `-w`, `--wordlist`  | Chemin vers le fichier de mots de passe (relatif ou absolu) — requis |
| `-P`, `--protocol`  | `http`, `http_form`, `ssh` ou `ftp` (défaut : `http`)             |
| `-p`, `--port`      | Port de la cible (défaut selon le protocole : http 80, ssh 22, ftp 21) |

### Exemples

```
# HTTP Basic Auth
python main.py --host 127.0.0.1 -l admin -w wordlist/dictionnaries/rockyou.txt -P http -p 8080

# HTTP formulaire
python main.py --host 127.0.0.1 -l admin -w wordlist/dictionnaries/rockyou.txt -P http_form -p 8081

# SSH
python main.py --host 127.0.0.1 -l admin -w wordlist/dictionnaries/rockyou.txt -P ssh -p 2222

# FTP
python main.py --host 127.0.0.1 -l admin -w wordlist/dictionnaries/rockyou.txt -P ftp -p 2121
```

## Dictionnaires

L'argument `-w` accepte **n'importe quel chemin** de fichier de mots de passe. Pour s'entraîner, on peut utiliser **rockyou.txt** :

- via [SecLists](https://github.com/danielmiessler/SecLists) (`Passwords/Leaked-Databases/rockyou.txt.tar.gz`)
- ou, sur Kali Linux : `/usr/share/wordlists/rockyou.txt`

## Structure du projet

```
main.py            # point d'entrée (CLI, gestion des erreurs)
cli/               # parsing des arguments
core/              # moteur générique + dispatch des protocoles
protocoles/        # un module par protocole (http, http_form, ssh, ftp)
wordlist/          # lecture des dictionnaires + dictionnaires
docker/            # cibles de test (http-form, ssh, ftp)
```
