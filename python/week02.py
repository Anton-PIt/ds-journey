# Задание 1
def age_verification(age):
    if age > 0 and age < 18:
        return "ребенок"
    elif age >= 18 and age < 65:
        return "взрослый"
    else:
        return "пенсионер"
    
l = [10, 30, 70]

for i in l:
    print(age_verification(i))

print()

# Задание 2
# Я добавил исключение для отрицательного балла и балла балла больше 100, без него выводилось бы два сообщения, либо "плохо", либо "отлично"
def classify_score(score):
    if score > 100 or score < 0:
        return "оценка не может быть отрицательной и выше 100 баллов"
    elif score > 90:
        return "отлично"
    elif score > 75 and score <= 90:
        return "хорошо"
    elif score > 50 and score <= 75:
            return "удовлетворительно"
    else:
        return "плохо"

l = [95, 80, 60, 30, -1, 150]

for i in l:
    print(classify_score(i))

print()

# Задание 3
nums = [3, 8, 1, 15, 4, 21, 7]
print([i**2 for i in nums if i % 2 == 0])
print(["четное" if i % 2 == 0 else "нечетное" for i in nums])
# Тут пришлось подсматривать, так как я не знал как в одну строку писать цикл с условиями

print()

# Задание 4
prices = {"яблоки": 80, "бананы": 60, "груши": 120, "сливы": 95}
print({k: v for k, v in prices.items() if v > 70})

print()

# Задание 5
try:
    int("abc")
except: 
    print("В Int можно преобразовать только строку с числовыми символами")
finally:
    print("Готово")

print()

# Задание 6
def safe_divide(a, b):
    if b == 0:
        print("делить на ноль нельзя")
        return None
    return a / b

print(safe_divide(10, 2))
print(safe_divide(10, 0))    

print()

# Задание 7
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 30}
print(d1 | d2)
# Подсмотрел как слаживать словари, при одинаковых значениях побеждает значение из правого словаря

print()

# Задание 8
l = ["a", "b", "a", "c", "b", "a"]
letters = {}

for i in l:
    if i in letters:
        letters[i] += 1
    else:
        letters[i] = 1
print(letters)


print()

# Задание 9
people = [{"name": "Анна", "age": 25}, {"name": "Борис", "age": 19}, {"name": "Вера", "age": 31}]
print(sorted(people, key = lambda x: x["age"]))
print(sorted(people, key = lambda x: x["age"], reverse = True))
# Пришлось изучать как работает функция sorted, так как я не знал как и какие параметры в нее передавать, ну и узнал как передать "age" по ключю

print()

# Задание 10
with open("ds-journey\python\data.txt", mode = "r", encoding = "utf-8") as file:
    content = file.read()
    print(content)
    print(len(content))
# Тут тоже пришлось идти в интернет и смотреть как работать с текстовыми файлами, как я понял, with нужен для работы с внтренним контекстом файла
