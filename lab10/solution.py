import numpy as np

def make_table(rows, columns):
    return [[i * columns + j for j in range(columns)] for i in range(rows)]

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    m = np.array(matrix)
    return m[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    m = np.array(matrix).copy()
    m[row_start:row_stop, column_start:column_stop] = value
    return m.tolist()

def matrix_vector_product(matrix, vector):
    m = np.array(matrix)
    v = np.array(vector)
    return (m @ v).tolist()

def matrix_multiply(left, right):
    l = np.array(left)
    r = np.array(right)
    return (l @ r).tolist()

def transpose_matrix(matrix):
    m = np.array(matrix)
    return m.T.tolist()

def solve_system(matrix, vector):
    m = np.array(matrix)
    v = np.array(vector)
    x = np.linalg.solve(m, v)
    return [round(float(i), 6) for i in x]

def tensor_channel_mean(tensor):
    t = np.array(tensor)
    return t.mean(axis=-1).tolist()

def point_distance(first, second):
    f = np.array(first)
    s = np.array(second)
    return round(float(np.linalg.norm(f - s)), 6)