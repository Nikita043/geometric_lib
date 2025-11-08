# Geometric_lib
> Геометрия — язык природы. Мы учимся читать его в изгибах рек и симметрии снежинок, измеряя мир математической поэзией линий и форм.
> 
<p align="center">
  <img src="https://avatars.mds.yandex.net/i?id=c99d4984035a237f4d1d0b1adf2c1e167b078845-4012376-images-thumbs&n=13" width="500">
</p>

---
## Краткое описание библиотеки geometric_lib
geometric_lib — это учебная Python-библиотека, предоставляющая функции для вычисления площадей и периметров основных геометрических фигур (круг, треугольник, квадрат, прямоугольник).
> Подробнее  в [GEOMETRIC_LIB.md](GEOMETRIC_LIB.md)
---
## Функции
1. **circle.py**\
Содержит две функции:
- area (возвращает площадь).
  ```python
  import math
  def area(r):
      return math.pi * r * r
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(r):
      return 2 * math.pi * r
  ```
---
2. **square.py**\
Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a):
      return a * a
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a):
      return 4 * a
  ```
---
3. **triangle.py**\
Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a, h): 
      return a * h / 2 
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a, b, c):
      return a + b + c 
  ```
---
4. **rectangle.py**\
Содержит две функции:
- area (возвращает площадь).
  ```python
  def area(a, b): 
      return a * b 
  ```
- perimeter (возвращает периметр).
  ```python
  def perimeter(a, b): 
      return 2*(a + b) 
  ```
> Подробнее  в [FUNCTION.md](FUNCTION.md)
---
## Unit tests
Unit тесты - это автоматические проверки отдельных функций (юнитов) кода.

1. Цели и задачи тестирования<br>
    Цель: <br>
    - Проверить корректность вычисления площади и периметра геометрических фигур.<br>

    Задачи:<br>
    - Убедиться, что функции возвращают правильные результаты для различных входных данных
    - Проверить обработку граничных случаев (нулевые значения)
    - Обеспечить 100% покрытие кода тестами

2. Описание тестируемого продукта<br>
Тестируется библиотека для вычисления площади и периметра четырех геометрических фигур:<br>
    - Квадрат
    - Прямоугольник
    - Треугольник
    - Круг

    Каждая фигура имеет две функции: area() и perimeter().

> Подробнее  в [UnitTest.py](UnitTest.py)
---
## История коммитов:
```
* commit 6435192d40e632cda17a2d00f0c2240ee8e6ec35 (HEAD -> documintation, origin/documintation)
| Author: Nikita <nikita@DESKTOP-71ABP37.localdomain>
| Date:   Wed Oct 8 19:09:51 2025 +0300
| 
|     a new branch was created and comments were added to the functions
```
```
* commit 81728354997ca255b814203c00c31d22b2f270ea (HEAD -> documintation, origin/documintation)
| Author: Nikita <nikita@DESKTOP-71ABP37.localdomain>
| Date:   Thu Oct 9 01:29:32 2025 +0300
| 
|     Markdown files have been added
```
```
commit 8fab4b58622b259afecc71308c5a9bc1737e35d9 (HEAD -> main)
Author: Nikita <nikita@DESKTOP-71ABP37.localdomain>
Date:   Sat Nov 8 15:41:34 2025 +0300

    UnitTest
```

> Подробнее  в [COMMITS.md](COMMITS.md)
