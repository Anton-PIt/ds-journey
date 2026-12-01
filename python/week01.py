# Задание 1
print("Антон")

# Задание 2
a = 5
b = "Hi"

print(a, b)
print(type(a), type(b))

# Задание 3
print("Введите число для возведения в квадрат:")
a = input()
print(int(a)**2)

# Задание 4
s = "Python для анализа данных"
print(len(s), s[0], s[-1], s.upper())
# Не знал функцию как превратить строку в верхний регистр

# Задание 5
l = [10, 20, 30, 40, 50]
print(sum(l), max(l), min(l), len(l))
l.append(60)
l.remove(20)
print(l)

# Задание 6
words = {"apple": 3, "banana": 5, "cherry": 2}
print(words["banana"])
print(words.keys())
print(words.values())
words["date"] = 4
print(words)
# Подсмотрел как добавлять новую пару ключ значение

# Задание 7
l = [1, 2, 3, 4, 5]
for i in l:
    print(i**2)

# Задание 8
def is_even(n):
    return n % 2 == 0
print(is_even(4), is_even(7))

# Задание 9
def bmi(weight, height):
    return round(weight / (height**2), 1)
print(bmi(80, 1.80))

# Задание 10
s = " Мой код "
print(s.strip())