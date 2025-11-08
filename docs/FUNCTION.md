# Функции
Формулы, используемые в функциях:
- Площадь.

| Геометрическая фигура | Формула    |
|:---------------------:|:----------:|
|квадрат                |  S = a²    |
|      круг             |    S = πR² |
|     треугольник       | S = ah / 2 |
| прямоугольник         | S = ab     |

- Периметр.

| Геометрическая фигура | Формула    |
|:---------------------:|:----------:|
|   квадрат             | P = 4a     |
|      круг             |   P = 2πR  |
|     треугольник       | P = a+b+c  |
| прямоугольник         | S = 2(a+b) |

---

1. **circle.py**

Содержит две функции:
- area (возвращает площадь).
  ```python
  import math
  def area(r):
      return math.pi * r * r
  ```
  Пример работы:
  ```python
  >> print(area(10))
  >> 100 * π 
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(r):
      return 2 * math.pi * r
  ```
    Пример работы:
  ```python
  >> print(perimeter(100))
  >> 200 * π 
  ```

---
2. **square.py**

Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a):
      return a * a
  ```
    Пример работы:
  ```python
  >> print(area(10))
  >> 100
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a):
      return 4 * a
  ```
    Пример работы:
  ```python
  >> print(perimeter(10))
  >> 40
  ```

---
3. **triangle.py**

Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a, h): 
    return a * h / 2 
  ```
  Пример работы:
  ```python
  >> print(area(5,2))
  >> 5
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a, b, c): 
    return a + b + c 
  ```
    Пример работы:
  ```python
  >> print(perimeter(5,2,3))
  >> 10
  ```

---
4. **rectangle.py**

Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a, b): 
      return a * b 
  ```
    Пример работы:
  ```python
  >> print(area(5,2))
  >> 10
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a, b): 
      return 2*(a + b) 
  ```
    Пример работы:
  ```python
  >> print(perimeter(5,5))
  >> 20
  ```
> Подробнее в .py файлах.
