def read(path):
    ls = []
    try:
        with open(path, 'r') as f:
            for line in f:
                ls.append(line.strip().split(": "))
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    except ValueError:
        print(f"Invalid input format in {path}")
        return []
    return ls

def calc1(path):
    ls = read(path)
    res = 0
    dic = {}
    for key, vals in ls:
        dic[key] = vals.split(" ")
    dic_res = {}
    def countPath(node):
        if node == 'out':
            return 1
        if node in dic_res:
            return dic_res[node]
        res = 0
        for newkey in dic[node]:
            res += countPath(newkey)
        dic_res[node] = res
        return res
    res = countPath('svr')
    return res

def calc2(path):
    ls = read(path)
    res = 0
    dic = {}
    for key, vals in ls:
        dic[key] = vals.split(" ")
    dic_res = {}
    def countPath(node):
        if node == 'out':
            return [1, 0, 0, 0]
        if node in dic_res:
            return dic_res[node]
        val0 = 0
        valfft = 0
        valdac = 0
        valboth = 0
        for newkey in dic[node]:
            nval0, nvalfft, nvaldac, nval_both = countPath(newkey)
            val0 += nval0
            valfft += nvalfft
            valdac += nvaldac
            valboth += nval_both
        if node == 'fft':
            valfft += val0
            val0 = 0
            valboth += valdac
            valdac = 0
        if node == 'dac':
            valdac += val0
            val0 = 0
            valboth += valfft
            valfft = 0
        res = [val0, valfft, valdac, valboth]
        dic_res[node] = res
        return res
    res = countPath('svr')
    return res

if __name__ == "__main__":
    path1 = 'input20251211_Sample.txt'
    path2 = 'input20251211_Sample2.txt'
    path = 'input20251211.txt'
    # Part 1:
    print(f"Part 1: {calc1(path)}")
    print(f"Part 2: {calc2(path)}")
