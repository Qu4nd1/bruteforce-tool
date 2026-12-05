def read_passwords(path):
    with open(path) as my_file:
        for line in my_file:
            clean_line = line.strip()
            if clean_line:
                yield clean_line

if __name__ == "__main__":
    count = 0
    for password in read_passwords("wordlist/dictionnaries/rockyou.txt"):
        if count >= 10:
            break
        count += 1
        print(password)