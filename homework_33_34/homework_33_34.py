# Завдання 1
# Маємо три кортежі цілих чисел. Знайдіть елементи, які є у всіх кортежах.
t1 = (1, 2, 3, 4)
t2 = (51, 14, 3, 12)
t3 = (21, 3, 41, 15)

result = set(t1) & set(t2) & set(t3)
print(result)
# Завдання 2
# # Маємо три кортежі цілих чисел. Знайдіть елементи, які унікальні для кожного списку.
a = (1, 2, 3, 4)
b = (2, 3, 4, 5)
c = (2, 3, 4, 6)
A = set(a)
B = set(b)
C = set(c)
only_in_a = A - B - C
only_in_b = B - C - A
only_in_c = C - A - B
print(f"only_in_a: {only_in_a}")
print(f"only_in_b: {only_in_b}")
print(f"only_in_c: {only_in_c}")
# Завдання 3
# Маємо три кортежі цілих чисел. Знайдіть елементи, які є в кожному з кортежів і знаходяться в кожному
# з них на тій самій позиції.
a = (1, 3, 3, 4)
b = (2, 3, 4, 5)
c = (2, 3, 4, 6)
def find_same_position(ls1, ls2, ls3):
    result = []
    for x, y, z in zip(ls1, ls2, ls3):
        if x == y == z:
            result.append(x)
    return result

print(find_same_position(a, b, c))
