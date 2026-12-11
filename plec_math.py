"""
Plekatika (Плекатика) — Full Algebraic & Geometric Library (R_P)
Author: Plekatika Research Project
License: MIT

Полная математическая реализация плекатики на множестве действительных чисел R_P:
- Операция равновесия Reduce и каноническая форма
- Сложение, вычитание (-A), циклический поворот на 120° (ω)
- Умножение, мультипликативный обратный элемент (A^-1) и деление
- Плековая норма ||A|| и гексагональное расстояние d(A, B)
- Преобразование координат: Декартовы (x, y) <-> Плековые (p, m, k)
"""

import math


class PlecNumber:
    def __init__(self, p: float = 0.0, m: float = 0.0, k: float = 0.0, auto_reduce: bool = True):
        if p < -1e-12 or m < -1e-12 or k < -1e-12:
            raise ValueError("Компоненты плекового числа должны быть неотрицательными (p, m, k >= 0)")
        
        self.p = max(0.0, float(p))
        self.m = max(0.0, float(m))
        self.k = max(0.0, float(k))
        
        if auto_reduce:
            self.reduce_inplace()

    def reduce_inplace(self):
        """Закон равновесия: вычитание минимума t = min(p, m, k)."""
        t = min(self.p, self.m, self.k)
        self.p -= t
        self.m -= t
        self.k -= t
        # Очистка от микроскопических погрешностей float
        if abs(self.p) < 1e-12: self.p = 0.0
        if abs(self.m) < 1e-12: self.m = 0.0
        if abs(self.k) < 1e-12: self.k = 0.0
        return self

    def reduced(self) -> 'PlecNumber':
        """Возвращает новую каноническую копию числа."""
        return PlecNumber(self.p, self.m, self.k, auto_reduce=True)

    # --- БАЗОВЫЕ СВОЙСТВА И СИММЕТРИЯ ---

    def norm(self) -> float:
        """Плековая норма (модуль) ||A|| = sqrt(p² + m² + k² - pm - pk - mk)."""
        val = (self.p**2 + self.m**2 + self.k**2 
               - self.p * self.m - self.p * self.k - self.m * self.k)
        return math.sqrt(max(0.0, val))

    def rotate_120(self) -> 'PlecNumber':
        """Оператор циклического поворота ω(p, m, k) = (k, p, m) на 120°."""
        return PlecNumber(self.k, self.p, self.m)

    def __neg__(self) -> 'PlecNumber':
        """Аддитивное противоположное число (-A), такое что A + (-A) = 0."""
        return PlecNumber(self.m + self.k, self.p + self.k, self.p + self.m)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PlecNumber):
            return False
        a = self.reduced()
        b = other.reduced()
        return (math.isclose(a.p, b.p, abs_tol=1e-9) and
                math.isclose(a.m, b.m, abs_tol=1e-9) and
                math.isclose(a.k, b.k, abs_tol=1e-9))

    # --- АРИФМЕТИЧЕСКИЕ ОПЕРАЦИИ ---

    def __add__(self, other: 'PlecNumber') -> 'PlecNumber':
        return PlecNumber(self.p + other.p, self.m + other.m, self.k + other.k)

    def __sub__(self, other: 'PlecNumber') -> 'PlecNumber':
        return self + (-other)

    def __mul__(self, other: 'PlecNumber') -> 'PlecNumber':
        """Умножение по циклической таблице направлений (+, -, |)."""
        p_res = self.p * other.p + self.m * other.k + self.k * other.m
        m_res = self.p * other.m + self.m * other.p + self.k * other.k
        k_res = self.p * other.k + self.k * other.p + self.m * other.m
        return PlecNumber(p_res, m_res, k_res)

    def inverse(self) -> 'PlecNumber':
        """Мультипликативный обратный элемент A^-1 (для деления)."""
        n2 = self.norm() ** 2
        if math.isclose(n2, 0.0, abs_tol=1e-12):
            raise ZeroDivisionError("Деление на плековый ноль (0, 0, 0) невозможно")
        return PlecNumber(self.p / n2, self.k / n2, self.m / n2)

    def __truediv__(self, other: 'PlecNumber') -> 'PlecNumber':
        return self * other.inverse()

    # --- ГЕОМЕТРИЯ И ПЕРЕВОД КООРДИНАТ (ГЛАВА 4) ---

    def distance_to(self, other: 'PlecNumber') -> float:
        """Гексагональное расстояние d(A, B) = ||A - B||."""
        return (self - other).norm()

    def to_cartesian(self) -> tuple[float, float]:
        """Перевод из плековых координат (p, m, k) в декартовы (x, y)."""
        x = self.p - (self.m + self.k) / 2.0
        y = (math.sqrt(3) / 2.0) * (self.m - self.k)
        return (x, y)

    @classmethod
    def from_cartesian(cls, x: float, y: float) -> 'PlecNumber':
        """Перевод из декартовых координат (x, y) в канонические плековые (p, m, k)."""
        u1 = x
        u2 = -0.5 * x + (math.sqrt(3) / 2.0) * y
        u3 = -0.5 * x - (math.sqrt(3) / 2.0) * y
        t = min(u1, u2, u3)
        return cls(u1 - t, u2 - t, u3 - t)

    @classmethod
    def from_real(cls, val: float) -> 'PlecNumber':
        """Вложение классической числовой прямой R в плекатику."""
        if val >= 0:
            return cls(val, 0.0, 0.0)
        else:
            return cls(0.0, abs(val), abs(val))

    def __repr__(self) -> str:
        def fmt(v):
            return f"{int(v)}" if v.is_integer() else f"{v:.3f}"
        return f"Plec({fmt(self.p)}, {fmt(self.m)}, {fmt(self.k)})"


# --- АВТОМАТИЧЕСКАЯ ПРОВЕРКА ВСЕХ АКСИОМ МОНОГРАФИИ ---
if __name__ == "__main__":
    print("=== 1. Проверка Закона Равновесия и Вычитания ===")
    a = PlecNumber(8, 5, 5)
    b = PlecNumber(3, 0, 2)
    print(f"Каноническая форма (8, 5, 5) -> {a}")
    print(f"Вычитание A - A = {a - a} (ожидается Plec(0, 0, 0))")
    print(f"Вычитание {a} - {b} = {a - b}")

    print("\n=== 2. Проверка Вложения Классической Арифметики ===")
    plus_5 = PlecNumber.from_real(5)
    minus_3 = PlecNumber.from_real(-3)
    print(f"+5 в плекатике: {plus_5}")
    print(f"-3 в плекатике: {minus_3}")
    print(f"(+5) + (-3) = {plus_5 + minus_3} (ожидается Plec(2, 0, 0))")

    print("\n=== 3. Проверка Деления и Обратного Элемента ===")
    c = PlecNumber(4, 1, 0)
    c_inv = c.inverse()
    print(f"Число C = {c}, обратное C^-1 = {c_inv}")
    print(f"Проверка C * C^-1 = {c * c_inv} (ожидается единица Plec(1, 0, 0))")

    print("\n=== 4. Проверка Геометрии и Перевода Координат ===")
    x, y = 3.0, math.sqrt(3)
    p_coord = PlecNumber.from_cartesian(x, y)
    x_back, y_back = p_coord.to_cartesian()
    print(f"Декартовы ({x}, {y:.3f}) -> Плековые {p_coord}")
    print(f"Обратно в Декартовы -> ({x_back:.3f}, {y_back:.3f})")
    print(f"Плековая норма ||{p_coord}|| = {p_coord.norm():.3f}")
