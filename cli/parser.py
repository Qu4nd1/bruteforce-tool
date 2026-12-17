import argparse



def parser():
    parser = argparse.ArgumentParser(description="Brute-force authentication tool for HTTP, SSH and FTP targets — authorized pentesting only.")
    
    parser.add_argument("--host", required=True, type=str, help="service host to attack")

    parser.add_argument("-l", "--login", required=True, type=str, help="username, ex: admin")

    parser.add_argument("-w", "--wordlist", required=True, type=str, help="path to the password wordlist file (relative or absolute)")

    parser.add_argument("-P", "--protocol", type=str, default="http", choices=["http", "http_form", "ssh", "ftp"], help="service (http, ssh or ftp)")

    parser.add_argument("-p", "--port", type=int, help="service port")

    args = parser.parse_args()

    # print(f"Target : {args.host}, Login : {args.login}, Wordlist : {args.wordlist}, Protocol : {args.protocol}, Port : {args.port}")

    return args

if __name__ == "__main__":
    parser()
