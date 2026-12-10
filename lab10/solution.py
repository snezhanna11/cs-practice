"""NumPy matrices, tensors, and linear algebra helpers."""

import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    table = np.arange(rows * columns).reshape(rows, columns)
    return table.tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.asarray(matrix, dtype=float)
    v = np.asarray(vector, dtype=float)
    return (a @ v).tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    a = np.asarray(left, dtype=float)
    b = np.asarray(right, dtype=float)
    return (a @ b).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.asarray(matrix, dtype=float)
    return arr.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.asarray(matrix, dtype=float)
    b = np.asarray(vector, dtype=float)
    x = np.linalg.solve(a, b)
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    p1 = np.asarray(first, dtype=float)
    p2 = np.asarray(second, dtype=float)
    dist = float(np.linalg.norm(p1 - p2))
    return round(dist, 6)