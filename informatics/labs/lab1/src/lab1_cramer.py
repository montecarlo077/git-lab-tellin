"""Лабораторная 1: решение СЛАУ 3x3 методом Крамера."""

def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def solve(a, b):
    d = det3(a)
    if abs(d) < 1e-12:
        raise ValueError("Система вырождена: определитель равен нулю")
    roots = []
    for col in range(3):
        m = [row[:] for row in a]
        for r in range(3):
            m[r][col] = b[r]
        roots.append(det3(m) / d)
    return roots


def check(a, x):
    return [sum(a[i][j] * x[j] for j in range(3)) for i in range(3)]


if __name__ == "__main__":
    A = [[2, 1, -1],
         [1, 3, 2],
         [1, 1, 1]]
    B = [3, 12, 5]
    x = solve(A, B)
    print("Корни системы:", [round(v, 4) for v in x])
    print("Проверка A*x:", [round(v, 4) for v in check(A, x)])
    print("Ожидалось:  ", B)
