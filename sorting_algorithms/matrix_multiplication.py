def multiply_matrices(a, b):
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("Մատրիցների չափերը չեն համապատասխանում։")

    cols = len(b[0])
    result = [[0] * cols for row in a]
    for i in range(len(a)):
        for j in range(cols):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result


a = [[1, 2, 3], [4, 5, 6]]
b = [[1, 2], [0, 1], [2, 0]]
print(multiply_matrices(a, b))
