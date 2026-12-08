def loadFile(path):
    ls = []
    try:
        with open(path, 'r') as f:
            for line in f:
                ls.append([item for item in line.strip().split(' ') if item])
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    except ValueError:
        print(f"Invalid input format in {path}")
        return []
    return ls

def loadFile2(path):
    ls = []
    try:
        with open(path, 'r') as f:
            for line in f:
                ls.append(line[:-1])
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    except ValueError:
        print(f"Invalid input format in {path}")
        return []
    return ls

def calc1(path):
    ls = loadFile(path)
    m, n = len(ls), len(ls[0])
    res = 0
    for j in range(n):
        func = ls[-1][j]
        init = int(ls[0][j])
        for i in range(1, m - 1):
            if func == '+':
                init += int(ls[i][j])
            else:
                init *= int(ls[i][j])
        res += init
    return res

def calc2(path):
    ls_raw = loadFile2(path)
    max_length = max(len(line) for line in ls_raw)
    for i in range(len(ls_raw)):
        ls_raw[i] = ls_raw[i].ljust(max_length, ' ')
    ls_funcs = [item for item in ls_raw.pop().split(' ') if item]
    m, n = len(ls_raw), len(ls_raw[0])
    queue = [[] for _ in range(m)]
    res = 0
    for j in range(n):
        cnt_blanks = 0
        for i in range(m):
            if ls_raw[i][j] == ' ':
                cnt_blanks += 1
            queue[i].append(ls_raw[i][j])
        if cnt_blanks == m or j == n - 1:
            if cnt_blanks == m:
                for i in range(m):
                    queue[i].pop()
            ls_vals = []
            for jj in range(len(queue[0])):
                val = []
                for ii in range(m):
                    val.append(queue[ii][jj])
                ls_vals.append(int(''.join(val)))
            func = ls_funcs.pop(0)
            init = ls_vals.pop(0)
            if func == '+':
                while ls_vals:
                    init += ls_vals.pop(0)
            else:
                while ls_vals:
                    init *= ls_vals.pop(0)
            res += init
            queue = [[] for _ in range(m)]
        else:
            continue
    return res

if __name__ == "__main__":
    path1 = 'input20251206_Sample.txt'
    path2 = 'input20251206.txt'
    # Part 1:
    print(f"Part 1: {calc1(path2)}")
    # Part 2:
    print(f"Part 2: {calc2(path2)}")

