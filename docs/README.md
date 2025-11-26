# Общее описание решение

## Circle

### Площадь

- Находим произведение радиуса на число Пи

### Периметр

- Находим удвоенное произведение числа Пи и радиуса

## Rectangle

### Площадь

- Находим произведение двух сторон прямоугольника

### Периметр

- Находим удвоенную сумму двух сторон

## Square

### Площадь

- Находим квадрат стороны

### Периметр

- Находим сторону умноженную на 4

## Triangle

### Площадь

- Находим произведение стороны и высоты деленной на два

### Периметр

- Находим сумму трех сторон

# Описание каждой функции с примерами вызова

## Circle

### Area

- Получаем: r (int), возваращем pi * r * r (float)

### Perimeter

- Получаем: r (int), возвращаем 2 * pi * r (float)

## Rectangle

### Area

- Получаем: a, b (int), возваращем a * b (int)

### Perimeter

- Получаем: a, b (int), возваращем a * 2 + b * 2 (int)

## Square

### Area

- Получаем: a (int), возваращем a * a (int)

### Perimeter

- Получаем: a (int), возваращем a * 4 (int)

## Triangle

### Area

- Получаем: a, h (int), возваращем a * h / 2 (float)

### Perimeter

- Получаем: a, b, c (int), возваращем a + b + c (int)

# История проекта с хешами коммитов

* a7cfd8e (HEAD -> new_features_505062) Added comments and wrote readme
* 45ee852 (origin/main, origin/HEAD, main) saving the changes
| * 86edb1c (origin/release) L-05: Update Docs. Add user agreement info
| * 438b89a L-05: Add user agreement
| * 6adb962 L-03: Docs added
| | * 3049431 (origin/feature) L-04: Add rectangle.py
| |/
|/|
| | * b5b0fae (origin/develop) L-04: Update docs for calculate.py
| | * d76db2a L-04: Add calculate.py
| | * 51c40eb L-04: Doc updated for triangle
| | * d080c78 L-04: Triangle added
| |/
|/|
* | d078c8d L-03: Docs added
|/
* 8ba9aeb L-03: Circle and square added

# Тесты
 - Находятся в файлах test_<shape>.py
 - Чтобы запустить тесты в терминале пишем "python -m unittest test_<shape>.py" 