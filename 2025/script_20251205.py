def loadFile(path):
    ls_ranges = []
    ls_ings = []
    try:
        flag = 0
        with open(path, 'r') as f:
            for line in f:
                if line == '\n':
                    flag = 1
                    continue
                if flag == 0:
                    ls_ranges.append(list(map(int, line.strip().split('-'))))
                else:
                    ls_ings.append(int(line.strip()))
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    except ValueError:
        print(f"Invalid input format in {path}")
        return []
    return ls_ranges, ls_ings

def bs(ls, val):
    def bs_(l, r):
        if val < ls[l][0] or val > ls[r][1]:
            return 0
        if r - l == 1:
            return not (ls[l][1] < val < ls[r][0])
        if l == r:
            return 1
        mid = (l + r) // 2
        if ls[mid][0] <= val <= ls[mid][1]:
            return 1
        elif val < ls[mid][0]:
            return bs_(l, mid - 1)
        else:
            return bs_(mid + 1, r)
    return bs_(0, len(ls) - 1)

def calc(path):
    ls_ranges, ls_ings = loadFile(path)
    ls_ranges = sorted(ls_ranges, key=lambda x: [x[0], x[-1]])
    newls = []
    res1 = 0
    res2 = 0
    for l, r in ls_ranges:
        if not newls:
            newls.append([l, r])
        else:
            if l <= newls[-1][1] + 1:
                newls[-1][1] = max(newls[-1][1], r)
            else:
                newls.append([l, r])
    for l, r in newls:
        res2 += r - l + 1
    for ing in ls_ings:
        if bs(newls, ing):
            res1 += 1
    return res1, res2

if __name__ == "__main__":
    path1 = 'input20251205_Sample.txt'
    path2 = 'input20251205.txt'
    # print(loadFile(path1))
    # Part 1:
    res1, res2 = calc(path2)
    print(f"Part 1: {res1}")
    # Part 2:
    print(f"Part 2: {res2}")
