# Лабораторная работа №5. Специальные методы и операторы

import math
from decimal import Decimal


def title(text):
    """Крупный заголовок задания."""
    print("\n" + "=" * 60)
    print(text.center(60))
    print("=" * 60)


def section(text):
    """Подзаголовок внутри задания."""
    print(f"\n--- {text} ---")


# ============================================================
# ЗАДАНИЕ 1. Дробь (Fraction)
# ============================================================
class Fraction:
    def __init__(self, num, den=1):
        if den == 0:
            raise ValueError("Знаменатель не может быть равен 0")
        if den < 0:                      # знак храним в числителе
            num, den = -num, -den
        g = math.gcd(num, den)           # автоматическое сокращение
        self.num = num // g
        self.den = den // g

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self.num * other.den + other.num * self.den,
                        self.den * other.den)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self.num * other.den - other.num * self.den,
                        self.den * other.den)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self.num * other.num, self.den * other.den)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        if other.num == 0:
            raise ZeroDivisionError("Деление на нулевую дробь")
        return Fraction(self.num * other.den, self.den * other.num)

    def __neg__(self):
        return Fraction(-self.num, self.den)

    def __abs__(self):
        return Fraction(abs(self.num), self.den)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self.num == other.num and self.den == other.den

    def __hash__(self):
        return hash((self.num, self.den))

    def __lt__(self, other):
        return self.num * other.den < other.num * self.den

    def __gt__(self, other):
        return self.num * other.den > other.num * self.den

    def __le__(self, other):
        return self.num * other.den <= other.num * self.den

    def __ge__(self, other):
        return self.num * other.den >= other.num * self.den

    def __str__(self):
        return f"{self.num}/{self.den}"

    def __repr__(self):
        return f"Fraction({self.num}, {self.den})"

    def __float__(self):
        return self.num / self.den

    def __int__(self):
        return int(self.num / self.den)


def task1():
    title("ЗАДАНИЕ 1. Дробь (Fraction)")
    a = Fraction(1, 3)
    b = Fraction(1, 6)

    section("Арифметика")
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}")
    print(f"a / b = {a / b}")
    print(f"-a = {-a}")
    print(f"abs(-a) = {abs(-a)}")

    section("Сравнение")
    print(f"a == b: {a == b}")
    print(f"a < b: {a < b}")
    print(f"a > b: {a > b}")
    print(f"a <= b: {a <= b}")
    print(f"a >= b: {a >= b}")

    section("Преобразования")
    print(f"Сокращение 4/8 = {Fraction(4, 8)}")
    print(f"Знак 3/-4 = {Fraction(3, -4)}")
    print(f"float(a) = {float(a):.4f}")
    print(f"int(7/2) = {int(Fraction(7, 2))}")
    print(f"repr(a) = {repr(a)}")

    section("Цепочка вычислений")
    result = (a + b) * Fraction(4, 5) - Fraction(1, 10)
    print(f"(1/3 + 1/6) * 4/5 - 1/10 = {result}")

    section("Проверка ошибки")
    try:
        Fraction(1, 0)
    except ValueError as e:
        print(f"Ошибка: {e}")


# ============================================================
# ЗАДАНИЕ 2. Вектор в 3D (Vector3D)
# ============================================================
class Vector3D:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

    def __add__(self, other):
        if not isinstance(other, Vector3D):
            return NotImplemented
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        if not isinstance(other, Vector3D):
            return NotImplemented
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, number):           # умножение на число
        if not isinstance(number, (int, float)):
            return NotImplemented
        return Vector3D(self.x * number, self.y * number, self.z * number)

    def __neg__(self):
        return Vector3D(-self.x, -self.y, -self.z)

    def __abs__(self):
        return self.length()

    def __eq__(self, other):
        if not isinstance(other, Vector3D):
            return NotImplemented
        return (self.x, self.y, self.z) == (other.x, other.y, other.z)

    __hash__ = None

    def __str__(self):
        return f"({self.x:g}, {self.y:g}, {self.z:g})"

    def __repr__(self):
        return f"Vector3D({self.x}, {self.y}, {self.z})"

    def __len__(self):                   # размерность
        return 3

    def length(self):
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Vector3D(self.y * other.z - self.z * other.y,
                        self.z * other.x - self.x * other.z,
                        self.x * other.y - self.y * other.x)

    def normalize(self):
        n = self.length()
        if n == 0:
            raise ValueError("Нулевой вектор нельзя нормализовать")
        return Vector3D(self.x / n, self.y / n, self.z / n)

    def angle_between(self, other):
        d = self.length() * other.length()
        if d == 0:
            raise ValueError("Угол с нулевым вектором не определён")
        cos = max(-1.0, min(1.0, self.dot(other) / d))
        return math.degrees(math.acos(cos))


def task2():
    title("ЗАДАНИЕ 2. Вектор в 3D (Vector3D)")
    a = Vector3D(1, 2, 3)
    b = Vector3D(4, 5, 6)

    section("Операторы")
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * 2 = {a * 2}")
    print(f"-a = {-a}")
    print(f"abs(a) = {abs(a):.3f}")
    print(f"a == b: {a == b}")
    print(f"len(a) = {len(a)}")
    print(f"repr(a) = {repr(a)}")

    section("Методы")
    print(f"Длина a = {a.length():.3f}")
    print(f"Скалярное произведение = {a.dot(b)}")
    print(f"Векторное произведение = {a.cross(b)}")
    print(f"Единичный вектор = {a.normalize()}")
    print(f"Угол между a и b = {a.angle_between(b):.2f}°")

    section("Проверка ортогональности")
    i, j = Vector3D(1, 0, 0), Vector3D(0, 1, 0)
    for v1, v2 in [(i, j), (a, b)]:
        answer = "ортогональны" if math.isclose(v1.dot(v2), 0, abs_tol=1e-9) else "не ортогональны"
        print(f"{v1} и {v2}: {answer}")


# ============================================================
# ЗАДАНИЕ 3. Многочлен (Polynomial)
# ============================================================
class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = list(coeffs) or [0]   # индекс = степень
        self._trim()

    def _trim(self):
        """Убирает нулевые старшие коэффициенты."""
        while len(self.coeffs) > 1 and self.coeffs[-1] == 0:
            self.coeffs.pop()

    def __add__(self, other):
        n = max(len(self), len(other))
        return Polynomial([self[i] + other[i] for i in range(n)])

    def __sub__(self, other):
        n = max(len(self), len(other))
        return Polynomial([self[i] - other[i] for i in range(n)])

    def __mul__(self, other):
        result = [0] * (len(self) + len(other) - 1)
        for i in range(len(self)):
            for j in range(len(other)):
                result[i + j] += self[i] * other[j]
        return Polynomial(result)

    def __neg__(self):
        return Polynomial([-c for c in self.coeffs])

    def __len__(self):
        return len(self.coeffs)             # степень + 1

    def __getitem__(self, i):
        if i < 0:
            raise IndexError("Степень не может быть отрицательной")
        return self.coeffs[i] if i < len(self.coeffs) else 0

    def __setitem__(self, i, value):
        if i < 0:
            raise IndexError("Степень не может быть отрицательной")
        while i >= len(self.coeffs):
            self.coeffs.append(0)
        self.coeffs[i] = value
        self._trim()

    def __call__(self, x):                  # значение в точке
        return sum(c * x ** i for i, c in enumerate(self.coeffs))

    def __eq__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self.coeffs == other.coeffs

    __hash__ = None

    def __str__(self):
        text = ""
        for i in range(self.degree(), -1, -1):
            c = self.coeffs[i]
            if c == 0:
                continue
            number = "" if abs(c) == 1 and i > 0 else f"{abs(c):g}"
            power = "" if i == 0 else "x" if i == 1 else f"x^{i}"
            if text:
                text += " - " if c < 0 else " + "
            elif c < 0:
                text += "-"
            text += number + power
        return text or "0"

    def __repr__(self):
        return f"Polynomial({self.coeffs})"

    def degree(self):
        return len(self.coeffs) - 1

    def derivative(self):
        return Polynomial([i * self.coeffs[i] for i in range(1, len(self))])


def task3():
    title("ЗАДАНИЕ 3. Многочлен (Polynomial)")
    p = Polynomial([-1, 2, 3])
    q = Polynomial([1, 1])

    section("Операторы")
    print(f"p = {p}")
    print(f"q = {q}")
    print(f"p + q = {p + q}")
    print(f"p - q = {p - q}")
    print(f"p * q = {p * q}")
    print(f"-p = {-p}")
    print(f"len(p) = {len(p)}")
    print(f"p[2] = {p[2]}")
    print(f"p(2) = {p(2)}")
    print(f"p == q: {p == q}")
    print(f"repr(p) = {repr(p)}")
    q[2] = 5
    print(f"После q[2] = 5: q = {q}")

    section("Методы")
    print(f"Степень p = {p.degree()}")
    print(f"Производная p = {p.derivative()}")

    section("Теорема Виета")
    f = Polynomial([6, -5, 1])
    a, b, c = f[2], f[1], f[0]
    d = b ** 2 - 4 * a * c
    x1 = (-b + math.sqrt(d)) / (2 * a)
    x2 = (-b - math.sqrt(d)) / (2 * a)
    print(f"Уравнение: {f} = 0")
    print(f"Корни: x1 = {x1:g}, x2 = {x2:g}")
    print(f"x1 + x2 = {x1 + x2:g}, -b/a = {-b / a:g}")
    print(f"x1 * x2 = {x1 * x2:g}, c/a = {c / a:g}")


# ============================================================
# ЗАДАНИЕ 4. Набор точек (Point, PointSet)
# ============================================================
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):
        return f"({self.x:g}, {self.y:g})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    __hash__ = None

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __abs__(self):                      # расстояние от начала координат
        return math.hypot(self.x, self.y)

    def distance_to(self, other):
        return abs(self - other)


class PointSet:
    def __init__(self, points=()):
        self.points = list(points)

    def __len__(self):
        return len(self.points)

    def __getitem__(self, i):
        return self.points[i]

    def __setitem__(self, i, point):
        self.points[i] = point

    def __contains__(self, point):
        return point in self.points

    def __add__(self, other):               # объединение без повторов
        result = PointSet(self.points)
        for p in other:
            if p not in result:
                result.points.append(p)
        return result

    def __iter__(self):
        return iter(self.points)

    def __str__(self):
        return "{" + ", ".join(str(p) for p in self.points) + "}"

    def _check_empty(self):
        if not self.points:
            raise ValueError("Набор точек пуст")

    def centroid(self):
        self._check_empty()
        return Point(sum(p.x for p in self) / len(self),
                     sum(p.y for p in self) / len(self))

    def nearest_to(self, point):
        self._check_empty()
        return min(self.points, key=lambda p: p.distance_to(point))

    def bounding_box(self):
        self._check_empty()
        xs = [p.x for p in self]
        ys = [p.y for p in self]
        return Point(min(xs), min(ys)), Point(max(xs), max(ys))


def task4():
    title("ЗАДАНИЕ 4. Набор точек (PointSet)")
    p1, p2 = Point(1, 2), Point(4, 6)

    section("Точки")
    print(f"p1 = {p1}, p2 = {p2}")
    print(f"p1 + p2 = {p1 + p2}")
    print(f"p2 - p1 = {p2 - p1}")
    print(f"abs(p1) = {abs(p1):.3f}")
    print(f"p1 == p2: {p1 == p2}")
    print(f"Расстояние p1-p2 = {p1.distance_to(p2):g}")
    print(f"repr(p1) = {repr(p1)}")

    section("Наборы точек")
    a = PointSet([p1, p2, Point(0, 0)])
    b = PointSet([Point(4, 6), Point(-2, 3)])
    print(f"A = {a}")
    print(f"B = {b}")
    print(f"A + B = {a + b}")
    print(f"len(A) = {len(a)}")
    print(f"A[0] = {a[0]}")
    print(f"Point(1, 2) in A: {Point(1, 2) in a}")
    a[2] = Point(2, 1)
    print(f"После A[2] = (2, 1): {a}")
    print("Обход в цикле:")
    for p in a:
        print(f"  {p}")

    section("Методы")
    low, high = a.bounding_box()
    print(f"Центр масс = {a.centroid()}")
    print(f"Ближайшая к (5, 5) = {a.nearest_to(Point(5, 5))}")
    print(f"Прямоугольник: от {low} до {high}")


# ============================================================
# ЗАДАНИЕ 5. Время (Time)
# ============================================================
class Time:
    def __init__(self, hours=0, minutes=0, seconds=0):
        total = hours * 3600 + minutes * 60 + seconds
        if total < 0:
            raise ValueError("Время не может быть отрицательным")
        # нормализация: 60 с -> 1 мин, 60 мин -> 1 ч
        self.hours, rest = divmod(total, 3600)
        self.minutes, self.seconds = divmod(rest, 60)

    @classmethod
    def from_seconds(cls, s):
        return cls(seconds=s)

    def __add__(self, other):
        return Time.from_seconds(int(self) + int(other))

    def __sub__(self, other):
        diff = int(self) - int(other)
        if diff < 0:
            raise ValueError("Результат вычитания отрицательный")
        return Time.from_seconds(diff)

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return int(self) == int(other)

    def __hash__(self):
        return hash(int(self))

    def __lt__(self, other):
        return int(self) < int(other)

    def __le__(self, other):
        return int(self) <= int(other)

    def __gt__(self, other):
        return int(self) > int(other)

    def __ge__(self, other):
        return int(self) >= int(other)

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self):
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"

    def __int__(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds

    def __bool__(self):
        return int(self) != 0

    def to_minutes(self):
        return int(self) / 60


def task5():
    title("ЗАДАНИЕ 5. Время (Time)")
    a = Time(1, 20, 0)
    b = Time(0, 45, 90)

    section("Операторы")
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a == b: {a == b}")
    print(f"a < b: {a < b},  a <= b: {a <= b}")
    print(f"a > b: {a > b},  a >= b: {a >= b}")
    print(f"int(a) = {int(a)} секунд")
    print(f"bool(Time()) = {bool(Time())}")
    print(f"from_seconds(3725) = {Time.from_seconds(3725)}")
    print(f"a в минутах = {a.to_minutes():g}")
    print(f"repr(a) = {repr(a)}")

    section("Расписание занятий")
    start = Time(8, 0)
    lesson = Time(minutes=80)
    pause = Time(minutes=10)
    for number, name in enumerate(["ООП", "Математика", "Базы данных", "Английский"], 1):
        end = start + lesson
        print(f"{number}. {name:<12} {start} - {end}")
        start = end + pause

    section("Проверка ошибки")
    try:
        print(b - a)
    except ValueError as e:
        print(f"Ошибка: {e}")


# ============================================================
# ЗАДАНИЕ 6. Деньги (Money)
# ============================================================
class Money:
    def __init__(self, amount, currency="KGS"):
        self.amount = Decimal(str(amount))
        self.currency = currency

    def _check(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Разные валюты: {self.currency} и {other.currency}")

    def __add__(self, other):
        self._check(other)
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        self._check(other)
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, number):
        return Money(self.amount * Decimal(str(number)), self.currency)

    def __truediv__(self, number):
        if number == 0:
            raise ZeroDivisionError("Деление на ноль")
        return Money(self.amount / Decimal(str(number)), self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.currency == other.currency and self.amount == other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        self._check(other)
        return self.amount < other.amount

    def __gt__(self, other):
        self._check(other)
        return self.amount > other.amount

    def __le__(self, other):
        self._check(other)
        return self.amount <= other.amount

    def __ge__(self, other):
        self._check(other)
        return self.amount >= other.amount

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

    def __repr__(self):
        return f"Money('{self.amount}', '{self.currency}')"

    def __round__(self, n=0):
        return Money(round(self.amount, n), self.currency)

    def __abs__(self):
        return Money(abs(self.amount), self.currency)

    def __bool__(self):
        return self.amount != 0

    def convert(self, rate, currency):
        return Money(self.amount * Decimal(str(rate)), currency)


def task6():
    title("ЗАДАНИЕ 6. Деньги (Money)")
    a = Money("1500.50")
    b = Money(500)

    section("Операторы")
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * 3 = {a * 3}")
    print(f"a / 4 = {a / 4}")
    print(f"a == b: {a == b}")
    print(f"a < b: {a < b},  a <= b: {a <= b}")
    print(f"a > b: {a > b},  a >= b: {a >= b}")
    print(f"round(a) = {round(a)}")
    print(f"abs(b - a) = {abs(b - a)}")
    print(f"bool(Money(0)) = {bool(Money(0))}")
    print(f"repr(a) = {repr(a)}")

    section("Смета расходов")
    expenses = [("Проезд", Money(17), 40),
                ("Обеды", Money(220), 20),
                ("Интернет", Money(900), 1)]
    total = Money(0)
    for name, price, count in expenses:
        cost = price * count
        total += cost
        print(f"{name:<10} {str(price):>12} x {count:<3} = {cost}")
    print(f"ИТОГО: {total}")
    # курс взят условно, для примера
    print(f"В долларах (курс условный): {round(total.convert('0.0114', 'USD'), 2)}")

    section("Проверка ошибки")
    try:
        print(a + Money(10, "USD"))
    except ValueError as e:
        print(f"Ошибка: {e}")


# ============================================================
# ЗАДАНИЕ 7. Числовой интервал (Interval)
# ============================================================
class Interval:
    def __init__(self, start, end):
        if start > end:
            raise ValueError("Начало интервала больше конца")
        self.start, self.end = start, end

    def __contains__(self, number):
        return self.start <= number <= self.end

    def overlaps(self, other):
        return self.start <= other.end and other.start <= self.end

    def __and__(self, other):               # пересечение
        if not self.overlaps(other):
            return None
        return Interval(max(self.start, other.start), min(self.end, other.end))

    def __or__(self, other):                # минимальный охватывающий
        return Interval(min(self.start, other.start), max(self.end, other.end))

    def __add__(self, number):              # сдвиг
        return Interval(self.start + number, self.end + number)

    def __len__(self):
        return int(self.end - self.start)

    def __eq__(self, other):
        if not isinstance(other, Interval):
            return NotImplemented
        return self.start == other.start and self.end == other.end

    def __hash__(self):
        return hash((self.start, self.end))

    def __str__(self):
        return f"[{self.start:g}, {self.end:g}]"

    def __repr__(self):
        return f"Interval({self.start}, {self.end})"

    def __bool__(self):
        return self.end != self.start

    def split(self, n):
        if n <= 0:
            raise ValueError("Количество частей должно быть больше 0")
        step = (self.end - self.start) / n
        return [Interval(self.start + i * step, self.start + (i + 1) * step)
                for i in range(n)]


def task7():
    title("ЗАДАНИЕ 7. Числовой интервал (Interval)")
    a = Interval(1, 10)
    b = Interval(5, 15)
    c = Interval(20, 25)

    section("Операторы")
    print(f"a = {a}, b = {b}, c = {c}")
    print(f"3 in a: {3 in a}")
    print(f"a & b = {a & b}")
    print(f"a & c = {a & c}")
    print(f"a | c = {a | c}")
    print(f"a + 5 = {a + 5}")
    print(f"len(a) = {len(a)}")
    print(f"a == b: {a == b}")
    print(f"bool(Interval(3, 3)) = {bool(Interval(3, 3))}")
    print(f"repr(a) = {repr(a)}")

    section("Методы")
    print(f"a пересекается с b: {a.overlaps(b)}")
    print(f"a пересекается с c: {a.overlaps(c)}")
    print("a на 3 части:", ", ".join(str(part) for part in a.split(3)))

    section("Проверка ошибки")
    try:
        Interval(10, 1)
    except ValueError as e:
        print(f"Ошибка: {e}")


# ============================================================
# ЗАДАНИЕ 8. Стек (Stack)
# ============================================================
class Stack:
    def __init__(self, items=()):
        self.items = list(items)            # вершина — конец списка

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            raise ValueError("Стек пуст")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise ValueError("Стек пуст")
        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __contains__(self, item):
        return item in self.items

    def __str__(self):                      # от вершины к основанию
        return " -> ".join(str(x) for x in self) or "(пусто)"

    def __repr__(self):
        return f"Stack({self.items})"

    def __iter__(self):                     # от вершины
        return reversed(self.items)

    def __add__(self, other):               # новый стек, other сверху
        return Stack(self.items + other.items)

    def __eq__(self, other):
        if not isinstance(other, Stack):
            return NotImplemented
        return self.items == other.items

    __hash__ = None

    def __bool__(self):
        return len(self.items) > 0

    def __getitem__(self, i):               # индекс 0 — вершина
        return self.items[::-1][i]


def check_brackets(text):
    """Проверяет правильность скобок с помощью стека."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in pairs.values():
            stack.push(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def task8():
    title("ЗАДАНИЕ 8. Стек (Stack)")
    s = Stack()
    for x in (1, 2, 3):
        s.push(x)
    other = Stack([4, 5])

    section("Операции")
    print(f"Стек s: {s}")
    print(f"len(s) = {len(s)}")
    print(f"peek() = {s.peek()}")
    print(f"s[0] = {s[0]}")
    print(f"2 in s: {2 in s}")
    print(f"s + other = {s + other}")
    print(f"s == other: {s == other}")
    print(f"repr(s) = {repr(s)}")
    print(f"pop() = {s.pop()}")
    print(f"После pop: {s}")

    section("Проверка скобок")
    for text in ["([]{})", "((a+b)*c)", "([)]", "((("]:
        result = "верно" if check_brackets(text) else "ошибка"
        print(f"{text:<12} {result}")

    section("Проверка пустого стека")
    empty = Stack()
    print(f"bool(empty) = {bool(empty)}")
    try:
        empty.pop()
    except ValueError as e:
        print(f"Ошибка: {e}")


# ============================================================
# МЕНЮ
# ============================================================
def main():
    tasks = [task1, task2, task3, task4, task5, task6, task7, task8]
    while True:
        choice = input("\nНомер задания (1-8), 9 - все, 0 - выход: ").strip()
        if choice == "0":
            break
        if choice == "9":
            for task in tasks:
                task()
        elif choice in [str(i) for i in range(1, 9)]:
            tasks[int(choice) - 1]()
        else:
            print("Нет такого задания")


if __name__ == "__main__":
    main()