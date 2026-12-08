def read(path):
    ls_shapes = []
    ls_areas = []
    try:
        flag = 0
        with open(path, 'r') as f:
            for line in f:
                line = line.strip()
                if flag == 0:
                    if 'x' in line.split(' ')[0]:
                        flag = 1
                    else:
                        if len(line) == 2:
                            ls_shapes.append([])
                        elif len(line) == 0:
                            continue
                        else:
                            ls_shapes[-1].append(line)
                if flag == 1:
                    tmp_ls = line.split(' ')
                    w, d = tmp_ls[0][:-1].split('x')
                    ls_areas.append([[int(w), int(d)], list(map(int, tmp_ls[1:]))])
    except FileNotFoundError:
        print(f"File not found: {path}")
        return [], []
    except ValueError:
        print(f"Invalid input format in {path}")
        return [], []
    return ls_shapes, ls_areas

def calc1(path):
    res = 0
    ls_shapes, ls_areas = read(path)
    ls_shape_area = []
    for shape in ls_shapes:
        area = 0
        for row in shape:
            area += row.count('#')
        ls_shape_area.append(area)
    for [w, d], ls in ls_areas:
        if (w // 3) * (d // 3) >= sum(ls):
            res += 1
        else:
            print(w * d, sum([ls_shape_area[i] * ls[i] for i in range(len(ls))]))
    return res

if __name__ == "__main__":
    path_sample = 'input20251212_Sample.txt'
    path_full = 'input20251212.txt'
    print(calc1(path_full))