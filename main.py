from cli.parser import parser 
from core.engine import find_password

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
# appel de la fonction de tentative de mot de passe 
# (password == None) -> mot de passe pas trouvé
url = (f"{args.protocol}://{args.host}:{args.port}")
path = (f"wordlist/dictionnaries/{args.wordlist}")
# print(url, args.login, path)
password = find_password(args.host, args.port, args.login, path, args.protocol)
print (f"The password was found, it is : '{password}'")