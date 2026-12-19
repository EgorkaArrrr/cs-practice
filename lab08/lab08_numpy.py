import numpy as np

# Задание 1
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
# Задание 2
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы 2-5:", hours[2:6])
print("Каждый второй:", hours[::2])
print("В обратном порядке:", hours[::-1])
# Задание 3
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:", temperatures[:2, 1:])
print("Центральный фрагмент 2x2:", temperatures[0:2, 1:3])
# Задание 4
matrix = np.arange(1, 26).reshape(5, 5)

print("Первые три строки:")
print(matrix[:3])
print("shape:", matrix[:3].shape)

print("Последние две строки:")
print(matrix[-2:])
print("shape:", matrix[-2:].shape)

print("Первые два столбца:")
print(matrix[:, :2])
print("shape:", matrix[:, :2].shape)

print("Фрагмент строки 1-3, столбцы 2-4:")
print(matrix[1:4, 2:5])
print("shape:", matrix[1:4, 2:5].shape)

print("Угловой блок 2x2 правый нижний:")
print(matrix[3:, 3:])
print("shape:", matrix[3:, 3:].shape)
# Задание 5 — примеры из задания
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1, 1] = 9

# .copy() нужна, чтобы создать независимую копию.
# Без copy() изменения в changed_hours изменят и исходный hours,
# потому что срез — это ссылка на те же данные в памяти.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[0::2] = -1

print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("changed_matrix:")
print(changed_matrix)
print("исходная matrix:")
print(matrix)
# Задание 6
numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T

print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)

# reshape(3, 4) работает, потому что 3 * 4 = 12,
# а в numbers ровно 12 элементов.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15,
# а элементов только 12 — не хватает.