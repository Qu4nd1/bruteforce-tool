from cli.parser import parser 
from core.engine import find_password
from pathlib import Path

# legal mentions
print("\n\n======================================================================================")
print("This tool is intended for authorized security testing and educational purposes only.\n" \
"Only use it against systems you own or have explicit written permission to test.\n" \
"Unauthorized access to computer systems is illegal and is your sole responsibility.")
print("======================================================================================\n\n")

# appel du parser d'argument
args = parser()
# check du protocole utilisé pour l'assignation du port
if args.port is None:
    if args.protocol == "http" or args.protocol == "http_form":
        args.port = 80
    elif args.protocol == "ftp":
        args.port = 21
    else :
        args.port = 22
path = args.wordlist
try:
    # appel de la fonction de tentative de mot de passe 
    password = find_password(args.host, args.port, args.login, path, args.protocol)
    if (password is not None):
        print (f"The password was found, it is : '{password}'")  
    # (password == None) -> mot de passe pas trouvé
    else:
        print (f"The {args.wordlist} doesn't contain the correct password !")
# fichier de mot de passe non-trouvé
except FileNotFoundError:
    print(f"The file named : {Path(path).name} was not found at the file path : {path} !")
# hôte injoignable, connexion refusée, etc ...
except OSError:
    print("Target is unreachable: please check that the host, port, and container are running!")
# interruption du programme par un CTRL + C de l'utilisateur
except KeyboardInterrupt:
    print("\nProgram was stopped by the user !")
