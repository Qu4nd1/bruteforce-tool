
def test(path):
    t = open(path, "r")
    for line in t:
        yield line

