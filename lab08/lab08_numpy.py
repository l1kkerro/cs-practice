import numpy as np

# ЗАДАНИЕ 1
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

# ЗАДАНИЕ 1
print(hours)
print(hours.shape)
print(hours.ndim)
print(hours.size)
print(hours.dtype)
print(hours[2])
print(hours[-1])
print(hours[::2])
print(hours[::-1])

# ЗАДАНИЕ 3
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print(temperatures.shape)
print(temperatures.ndim)
print(temperatures[1,2])
print(temperatures[0])
print(temperatures[-1])
print(temperatures[:2,1:])
print(temperatures[:2,1:3])

# ЗАДАНИЕ 4
matrix = np.arange(1,26).reshape(5,5)
print(matrix[:3])
print(matrix[:3].shape)
print(matrix[-2:])
print(matrix[-2:].shape)
print(matrix[1:4,2:5])
print(matrix[1:4,2:5].shape)
print(matrix[3:,3:])
print(matrix[3:,3:].shape)

# ЗАДАНИЕ 5
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1
print(changed_hours)
print(hours)
# .copy() используется для создания нового идентичного массива в памяти,
# так как при использовании changed_hours = hours обе переменные
# будут ссылаться на одну ячейку памяти и при изменение одной изменится и другая
changed_matrix = matrix.copy()
changed_matrix[1] = -1
changed_matrix[1:4,1:4] = 100
print(changed_matrix)
print(matrix)

# ЗАДАНИЕ 6
numbers = np.arange(12)
table = numbers.reshape(3,4)
transposed = table.T
print(numbers.shape)
print(table.shape)
print(transposed.shape)
# reshape(5, 3) вызывает ошибку, так как в numbers элементов меньше чем в матрице 5 на 3