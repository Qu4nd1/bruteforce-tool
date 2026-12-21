def read_passwords(path):
    with open(path, encoding="latin-1") as my_file:
        for line in my_file:
            clean_line = line.strip()
            if clean_line:
                yield clean_line

def count_passwords(path):
    with open(path, encoding="latin-1") as my_file:
        total_passwords = sum(1 for _ in my_file)
    return total_passwords
if __name__ == "__main__":
    count = 0
    for password in read_passwords("wordlist/dictionnaries/rockyou.txt"):
        if count >= 10:
            break
        count += 1
        print(password)