Задача N
Условие: ...
Мой запрос: SELECT ...
Проверка: прошла / не прошла

Таблица для задач ниже:
Схема БД состоит из четырех таблиц:
Product(maker, model, type)
PC(code, model, speed, ram, hd, cd, price)
Laptop(code, model, speed, ram, hd, price, screen)
Printer(code, model, color, type, price)
Таблица Product представляет производителя (maker), номер модели (model) и тип ('PC' - ПК, 'Laptop' - ПК-блокнот или 'Printer' - принтер). Предполагается, что номера моделей в таблице Product уникальны для всех производителей и типов продуктов. В таблице PC для каждого ПК, однозначно определяемого уникальным кодом – code, указаны модель – model (внешний ключ к таблице Product), скорость - speed (процессора в мегагерцах), объем памяти - ram (в мегабайтах), размер диска - hd (в гигабайтах), скорость считывающего устройства - cd (например, '4x') и цена - price (в долларах). Таблица Laptop аналогична таблице РС за исключением того, что вместо скорости CD содержит размер экрана -screen (в дюймах). В таблице Printer для каждой модели принтера указывается, является ли он цветным - color ('y', если цветной), тип принтера - type (лазерный – 'Laser', струйный – 'Jet' или матричный – 'Matrix') и цена - price.

Задача 1
Условие: Найдите номер модели, скорость и размер жесткого диска для всех ПК стоимостью менее 500 дол. Вывести: model, speed и hd
Мой запрос: 
SELECT model, speed, hd FROM PC
WHERE price < 500
Прверка: прошла

Задача 2
Условие: Найдите производителей принтеров. Вывести: maker
Мой запрос: 
select distinct maker from Product
where type = 'Printer'
Изначально не получилось выполнить задание так как забыл про distinct, вывелись дублирующиеся производители, distinct позволяет это избежать
Прверка: прошла

Задача 3
Условие: Найдите номер модели, объем памяти и размеры экранов ноутбуков, цена которых превышает 1000 дол.
Мой запрос: 
select model, ram, screen from laptop
where price > 1000
Прверка: прошла

Задача 4
Условие: Найдите все записи таблицы Printer для цветных принтеров.
Мой запрос: 
SELECT * FROM Printer
WHERE color = 'y'
Прверка: прошла

Задача 5
Условие: Найдите номер модели, скорость и размер жесткого диска ПК, имеющих 12x или 24x CD и цену менее 600 дол.
Мой запрос: 
SELECT model, speed, hd FROM PC
WHERE price < 600 AND (CD = '12x' OR CD = '24x')
выполнил правильно, но не с первого раза, забыл про приоритет выполнинения и изначально условие выборки выглядело так: WHERE price < 600 AND CD = '12x' OR CD = '24x', то есть сначала проверялось это условие: price < 600 AND CD = '12x', а потом CD = '24x' из-за этого выводился другой результат, но я быстро понял ошибку заглянув в справочник и вспомнив про приоритеты
Прверка: прошла

Задача 6
Условие: Для каждого производителя, выпускающего ноутбуки c объёмом жесткого диска не менее 10 Гбайт, найти скорости таких ноутбуков. Вывод: производитель, скорость.
Мой запрос: 
SELECT maker, speed FROM Product, Laptop
WHERE Laptop.model = Product.model AND hd >= 10
Ваш запрос вернул правильные данные на основной базе, но не прошел тест на проверочной базе.

В итоге получилось решить:
SELECT DISTINCT Product.maker, Laptop.speed
FROM Product, Laptop
WHERE Laptop.hd >= 10 AND Product.model = Laptop.model
Забыл про DISTINCT, были дубликаты производителей, у одного производителя могли быть много ноутбуков с размером диска >= 10
Прверка: Прошла

Задача 7
Условие: Найдите номера моделей и цены всех имеющихся в продаже продуктов (любого типа) производителя B (латинская буква).
Мой запрос: 
Тут скажу честно, что не получилось, я сделал такой запрос:
SELECT Product.model, 
PC.price AS pc_price,
Laptop.price AS laptop_price,
Printer.price AS printer_price
FROM Product 
INNER JOIN PC ON Product.model = PC.model
INNER JOIN Laptop ON Product.model = Laptop.model
INNER JOIN Printer ON Product.model = Printer.model
WHERE Product.maker = 'B'
но он ничего не показал, да и вывод не правильный, нужно только два столбца, поэтому я пошел в интернет и понял что нужен UNION ALL, он склеивает выводы нескольких запросов, ну и в итоге у меня получилось это:
SELECT DISTINCT Product.model, PC.price
FROM Product 
INNER JOIN PC ON Product.model = PC.model
WHERE Product.maker = 'B'
UNION ALL
SELECT DISTINCT Product.model, Laptop.price
FROM Product 
INNER JOIN Laptop ON Product.model = Laptop.model
WHERE Product.maker = 'B'
UNION ALL
SELECT DISTINCT Product.model, Printer.price
FROM Product 
INNER JOIN Printer ON Product.model = Printer.model
WHERE Product.maker = 'B'

3 готовый вариант:
SELECT Product.model, PC.price
FROM Product 
INNER JOIN PC ON Product.model = PC.model
WHERE Product.maker = 'B'
UNION
SELECT Product.model, Laptop.price
FROM Product 
INNER JOIN Laptop ON Product.model = Laptop.model
WHERE Product.maker = 'B'
UNION 
SELECT Product.model, Printer.price
FROM Product 
INNER JOIN Printer ON Product.model = Printer.model
WHERE Product.maker = 'B'
Я понял, что делал много лишних действий, UNION ALL - склеивает результаты запросов как есть, а DISTINCT убирает дубликаты, синтаксически это не верно и не красиво, так как можно написать просто UNION, который сам убирает дубликаты
Прверка: прошла

Задача 8
Условие: Найдите производителя, выпускающего ПК, но не ноутбуки.
Мой запрос: 
Тут тоже пришлось заходить в справочник, так как знаний не хватало, но я быстро разобрался и получился такой запрос:
SELECT maker
FROM (
SELECT maker FROM Product
WHERE type = 'PC'
EXCEPT
SELECT maker FROM Product
WHERE type = 'Laptop'
) X

Правильный вариант:
SELECT maker FROM Product
WHERE type = 'PC'
EXCEPT
SELECT maker FROM Product
WHERE type = 'Laptop'
Тут нету лишней вложености, и этот и прошлый запрос возвращают одно и тоже
Прверка: прошла

Задача 9
Условие: Найдите производителей ПК с процессором не менее 450 Мгц. Вывести: Maker
Мой запрос: 
Тут хорошо, можно сказать сделал быстро, но забыл про DISTINCT в начале, было много дубликатов
SELECT DISTINCT maker 
FROM (
SELECT Product.maker, PC.speed
FROM Product INNER JOIN PC ON Product.model = PC.model
WHERE PC.speed >= 450
) X
Прверка: прошла

Задача 10
Условие: Найдите модели принтеров, имеющих самую высокую цену. Вывести: model, price
Мой запрос: 
Тут я сделал такой запрос: SELECT model, MAX(price) FROM Printer вылезла ошибка, полез в интернет, бд не понимает, какое максимальное значение нужно записать рядом с model.
Ну и оказывается нужен под запрос: 
SELECT model, price FROM Printer
WHERE price = (SELECT MAX(price) FROM Printer)
Вывод: нужно писать подзапрос или групировать, если этого не сделать и записать как я SELECT model, MAX(price) FROM Printer, это будет ошибка, така как моделей будет много, а price один
Прверка: прошла

Задача 11
Условие: Найдите среднюю скорость ПК.
Мой запрос: 
SELECT AVG(speed) from PC
Тут проблем не было, единственно забыл, как синтаксически пишется агрегатная функция среднего значения
Прверка: прошла

Задача 12
Условие: Найдите среднюю скорость ПК.
Мой запрос: 
SELECT AVG(speed) from Laptop
WHERE price > 1000
Тут без проблем был выполнен запрос
Прверка: прошла

Задача 13
Условие: Найдите среднюю скорость ПК, выпущенных производителем A.
Мой запрос: 
SELECT AVG(speed) 
FROM PC INNER JOIN Product ON (Product.model = PC.model)
WHERE Product.maker = 'A'
Тут тоже особо проблем не было, только чуть синтаксис подзабыл, как писать конструкцию соединения таблиц, но потом на ходу вспомнил, никуда не поглядывая
Прверка: прошла

Новая таблица:
Рассматривается БД кораблей, участвовавших во второй мировой войне. Имеются следующие отношения:
Classes (class, type, country, numGuns, bore, displacement)
Ships (name, class, launched)
Battles (name, date)
Outcomes (ship, battle, result)
Корабли в «классах» построены по одному и тому же проекту, и классу присваивается либо имя первого корабля, построенного по данному проекту, либо названию класса дается имя проекта, которое не совпадает ни с одним из кораблей в БД. Корабль, давший название классу, называется головным.
Отношение Classes содержит имя класса, тип (bb для боевого (линейного) корабля или bc для боевого крейсера), страну, в которой построен корабль, число главных орудий, калибр орудий (диаметр ствола орудия в дюймах) и водоизмещение ( вес в тоннах). В отношении Ships записаны название корабля, имя его класса и год спуска на воду. В отношение Battles включены название и дата битвы, в которой участвовали корабли, а в отношении Outcomes – результат участия данного корабля в битве (потоплен-sunk, поврежден - damaged или невредим - OK).
Замечания. 1) В отношение Outcomes могут входить корабли, отсутствующие в отношении Ships. 2) Потопленный корабль в последующих битвах участия не принимает.

Задача 14
Условие: Найдите класс, имя и страну для кораблей из таблицы Ships, имеющих не менее 10 орудий.
Мой запрос: 
SELECT Ships.class, name, country 
FROM Ships INNER JOIN Classes ON (Ships.class = Classes.class)
WHERE numGuns >= 10
Проблем не было
Прверка: прошла

Тут задача снова с компами(дальше я не буду писать что за таблицы, определяй по контексту, а то файл слишком раздутый будет)
Задача 15
Условие: Найдите размеры жестких дисков, совпадающих у двух и более PC. Вывести: HD
Мой запрос: 
SELECT hd FROM PC
GROUP BY hd
HAVING COUNT(model) >= 2
вроде проблем не составило, прочитал справку и решил
Прверка: прошла

Задача 16
Условие: Найдите пары моделей PC, имеющих одинаковые скорость и RAM. В результате каждая пара указывается только один раз, т.е. (i,j), но не (j,i), Порядок вывода: модель с большим номером, модель с меньшим номером, скорость и RAM.
Мой запрос: 
SELECT DISTINCT A.model AS model_1, B.model AS model_2, A.speed, A.ram 
FROM PC AS A, PC AS B
WHERE A.model > B.model
AND A.speed = B.speed
AND A.ram = B.ram
тут уже посложение, пришлось читать и справку, и лезть в интернет, но вроде разобрался, моя проблема была в том, что я не знал, что можно давать одной таблице 2 разнцых псевдонима, теперь знаю
Прверка: прошла

Задача 17
Условие: Найдите модели ноутбуков, скорость которых меньше скорости каждого из ПК.
Вывести: type, model, speed
Мой запрос: 
SELECT DISTINCT type, Laptop.model, Laptop.speed
FROM Product, Laptop
WHERE Product.model = Laptop.model AND Laptop.speed < ALL(SELECT speed FROM PC)
Тут задача вызвала трудности, я запустался с ANY и ALL, изначально делала не то, я с помощью двух INNER JOIN пытался связать две таблицы с Prodct одновременно, это и PC, и Laptop, что подразумевают что и та, и та модель должны совпадать одновременно из-за этого у меня выводило пустое значения, в итоге пришлось лезть в интернет и смотреть решение
Прверка: прошла

Задача 18
Условие: Найдите производителей самых дешевых цветных принтеров. Вывести: maker, price
Мой запрос: 
SELECT DISTINCT maker, price
FROM Product 
INNER JOIN Printer ON (Product.model = Printer.model)
WHERE Printer.color = 'y' 
AND price = (
SELECT MIN(price) 
FROM Printer
WHERE Printer.color = 'y' 
)
тоже трудненькая задачка, тоже пришлось лезть в интернет, проблема была в том, что я в подзапросе не фильтровал по цветным фильтрам и из-за этого искалось минимальное число вообще из всех принтеров 
Прверка: прошла

Задача 19
Условие: Для каждого производителя, имеющего модели в таблице Laptop, найдите средний размер экрана выпускаемых им ноутбуков.
Вывести: maker, средний размер экрана.
Мой запрос: 
SELECT maker, AVG(screen) 
FROM Product
INNER JOIN Laptop ON (Product.model = Laptop.model)
GROUP BY maker
проблем не было, запыл только напистаь агрегатную функцию в AVG(screen) из-за этого бд не знала, какое значение подставить из несколько найденных 
Прверка: прошла

Задача 20
Условие: Найдите производителей, выпускающих по меньшей мере три различных модели ПК. Вывести: Maker, число моделей ПК.
Мой запрос: 
SELECT maker, COUNT(model)
FROM Product
WHERE type = 'PC' 
GROUP BY maker
HAVING COUNT(model) >= 3
Особо проблем не возникло, единтвенно, что было, я лишнюю операцию делал - связывал таблицу PC с Product, что не надо делать, так как вся необходимая информация есть в Product
Прверка: прошла

Задача 21
Условие: Найдите максимальную цену ПК, выпускаемых каждым производителем, у которого есть модели в таблице PC.
Вывести: maker, максимальная цена.
Мой запрос: 
SELECT maker, MAX(price)
FROM Product 
INNER JOIN PC ON (Product.model = PC.model)
GROUP BY maker
без проблем
Прверка: прошла

Задача 22
Условие: Для каждого значения скорости ПК, превышающего 600 МГц, определите среднюю цену ПК с такой же скоростью. Вывести: speed, средняя цена.
Мой запрос: 
SELECT speed, AVG(price)
FROM PC
WHERE speed > 600
GROUP BY speed
без проблем, единственно был вопрос, как лучше задать условие, через WHERE или HAVING, но через WHERE лучше оптимизаци, и сказали, что HAVING лучше использовать вместе с функциями агрегаторами
Прверка: прошла

Задача 23
Условие: Найдите производителей, которые производили бы как ПК
со скоростью не менее 750 МГц, так и ноутбуки со скоростью не менее 750 МГц.
Вывести: Maker
Запрос:
SELECT maker 
FROM Product
INNER JOIN PC ON (Product.model = PC.model)
WHERE PC.speed >= 750
INTERSECT
SELECT maker 
FROM Product
INNER JOIN Laptop ON (Product.model = Laptop.model)
WHERE Laptop.speed >= 750
Тут я пошел смотреть в интернет, так как я я совсем забыл про то, как работают UNION, INTERSECT, EXCEPT
Прверка: прошла

Задача 24
Условие: Перечислите номера моделей любых типов, имеющих самую высокую цену по всей имеющейся в базе данных продукции.
Запрос:
WITH Prices 
AS (
SELECT model, price FROM PC
UNION ALL 
SELECT model, price FROM Laptop
UNION ALL 
SELECT model, price FROM Printer
)
SELECT DISTINCT model 
FROM Prices
WHERE price = (SELECT MAX(price) FROM Prices)
Тут прришлось лезть в интернет, потому что не понятно было что за одноразовые временные таблицы, ну вроде как разобрался 
Прверка: прошла

Задача 25
Условие: Найдите производителей принтеров, которые производят ПК с наименьшим объемом RAM и с самым быстрым процессором среди всех ПК, имеющих наименьший объем RAM. Вывести: Maker
Запрос:
SELECT maker 
FROM Product
WHERE type = 'Printer'
INTERSECT
SELECT maker 
FROM Product
INNER JOIN PC ON Product.model = PC.model
WHERE PC.ram = (SELECT MIN(ram) FROM PC)
AND PC.speed = (
SELECT MAX(speed) FROM PC
WHERE ram = (SELECT MIN(ram) FROM PC)
)
Эта ужасная для меня была задача, я не смог ее решить, сто раз запутался в этих подзапросах, вроде разобрался как решается, но все равно, пока эта самая сложная задача
Прверка: прошла

Задача 26
Условие: Найдите среднюю цену ПК и ноутбуков, выпущенных производителем A (латинская буква). Вывести: одна общая средняя цена.
Запрос:
WITH Prices
AS (
SELECT maker, price FROM Product
INNER JOIN PC ON Product.model = PC.model
UNION ALL
SELECT maker, price FROM Product
INNER JOIN Laptop ON Product.model = Laptop.model
)
SELECT AVG(price) FROM Prices
WHERE maker = 'A'
тут проблем не было
Прверка: прошла

Задача 27
Условие: Найдите средний размер диска ПК каждого из тех производителей, которые выпускают и принтеры. Вывести: maker, средний размер HD.
Запрос:
SELECT maker, AVG(hd) 
FROM Product
INNER JOIN PC ON Product.model = PC.model
WHERE maker IN (
SELECT maker 
FROM Product
WHERE type = 'Printer'
)
GROUP BY maker
тут было сложно, запутался опять, пришлось лезть в интернет
Прверка: прошла

Задача 28
Условие: Используя таблицу Product, определить количество производителей, выпускающих по одной модели.
Запрос:
SELECT COUNT(*) AS qty
FROM (
SELECT maker 
FROM Product
GROUP BY maker
HAVING COUNT(model) = 1 
) AS X
запутался, полез в интернет, но вроде во всем разобрался, узнал что сначала выполняется внутрений запрос, а потом уже внешний
Прверка: прошла

Задача 29
Фирма имеет несколько пунктов приема вторсырья. Каждый пункт получает деньги для их выдачи сдатчикам вторсырья. Сведения о получении денег на пунктах приема записываются в таблицу:
Income_o(point, date, inc)
Первичным ключом является (point, date). При этом в столбец date записывается только дата (без времени), т.е. прием денег (inc) на каждом пункте производится не чаще одного раза в день. Сведения о выдаче денег сдатчикам вторсырья записываются в таблицу:
Outcome_o(point, date, out)
В этой таблице также первичный ключ (point, date) гарантирует отчетность каждого пункта о выданных деньгах (out) не чаще одного раза в день.
В случае, когда приход и расход денег может фиксироваться несколько раз в день, используется другая схема с таблицами, имеющими первичный ключ code:
Income(code, point, date, inc)
Outcome(code, point, date, out)
Здесь также значения столбца date не содержат времени.
Условие: В предположении, что приход и расход денег на каждом пункте приема фиксируется не чаще одного раза в день [т.е. первичный ключ (пункт, дата)], написать запрос с выходными данными (пункт, дата, приход, расход). Использовать таблицы Income_o и Outcome_o.
Запрос:
SELECT COALESCE(Income_o.point, Outcome_o.point) AS point, 
COALESCE(Income_o.date, Outcome_o.date) AS date,
Income_o.inc, 
Outcome_o.out
FROM Income_o
FULL JOIN Outcome_o ON (
Income_o.point = Outcome_o.point
AND Income_o.date = Outcome_o.date
)
Проблем особо не возникло, единственно, что было, я использовал FULL JOIN без COALESCE из-за этого где не было приемки денег был null, но потом заглянул в интернет, и узнал как и что
Прверка: прошла

Задача 30
Условие: В предположении, что приход и расход денег на каждом пункте приема фиксируется произвольное число раз (первичным ключом в таблицах является столбец code), требуется получить таблицу, в которой каждому пункту за каждую дату выполнения операций будет соответствовать одна строка.
Вывод: point, date, суммарный расход пункта за день (out), суммарный приход пункта за день (inc). Отсутствующие значения считать неопределенными (NULL).
Запрос:
SELECT COALESCE(Income.point, Outcome.point) AS point,
COALESCE(Income.date, Outcome.date) AS date,
SUM(Income.inc),
SUM(Outcome.out)
FROM Income
FULL JOIN Outcome ON (Income.code = Outcome.code)
GROUP BY code
Ошибка, полез в интернет, оказалось, что по коду связывать нельзя, это просто номера, которые могут отличаться, так что-то про FULL JOIN - почему-то строки перемножаются
WITH Inc_Sum AS (
SELECT point, date, SUM(inc) AS inc
FROM Income
GROUP BY point, date 
),
Out_Sum AS (
SELECT point, date, SUM(out) AS out
FROM Outcome
GROUP BY point, date 
)
SELECT COALESCE(Inc_Sum.point, Out_Sum.point) AS point,
COALESCE(Inc_Sum.date, Out_Sum.date) AS date,
Out_Sum.out,
Inc_Sum.inc
FROM Inc_Sum
FULL JOIN Out_Sum ON (
Inc_Sum.point = Out_Sum.point
AND Inc_Sum.date = Out_Sum.date
)
итоговый вариант, очень сложная задача, ну теперь знаю что если использовать FULL JOIN с SUM нескольких столбцов, то надо для каждого столбца сумму считать отдельно, иначе посчитаная сумма будет неправильной
Прверка: прошла