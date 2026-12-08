def loadFile(path):
    ls = []
    try:
        with open(path, 'r') as f:
            for line in f:
                ls.append(line.strip())
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    return ls

def calc1(path):
    ls = loadFile(path)
    res = 0
    # TODO: Part 1
    return res

def calc2(path):
    ls = loadFile(path)
    res = 0
    # TODO: Part 2
    return res

if __name__ == "__main__":
    path1 = 'input20261210_Sample.txt'
    path2 = 'input20261210.txt'
    # Part 1:
    print(f"Part 1: {calc1(path2)}")
    # Part 2:
    print(f"Part 2: {calc2(path2)}")
