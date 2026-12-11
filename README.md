# plec-engine
3-bit hexagonal &amp; ternary math engine: pack 21 states into 64 bits with O(1) lookup tables
Plec-Engine (Плекатика) — 3-Bit Hexagonal & Ternary Math Engine

Русский ниже ↓
Plekatika is an experimental, ultra-compact math and logic engine built on three equal directions (+, −, |) balanced at 120° angles instead of traditional binary or square-grid axes.
It requires zero external libraries, runs on standard CPUs, and packs 21 ternary/hexagonal states into a single 64-bit integer with O(1) lookup table operations.

Who is this for? (Use Cases)

• Game Developers & Map Engines: Eliminate sqrt(3), sin, and cos on hexagonal grids. Move in 6 directions using simple integer addition and compress massive world maps by up to 10x in RAM.
• AI & Edge ML Engineers: Build lightweight ternary neural networks (inspired by 1.58-bit LLMs). Unlike standard math where +10 + (-10) = 0 (losing context), Plekatika preserves active conflict (1, 1, 0) before collapsing to zero (0, 0, 0).
• Physics, Chemistry & Electrical Engineering: Model graphene lattices, crystals, and three-phase AC power directly along three 120° axes without complex number overhead.
• Math Researchers & Enthusiasts: Explore a self-consistent algebraic field (\(\mathbb{R}_{P}\)) with an equilibrium law (+1) + (-1) + (|1) = 0.

Repository Structure

1. plec_engine.py — High-speed 3-bit engine (000 to 111). Precomputes all operations into tiny 64-byte Lookup Tables (LUT) and packs 21 states into one uint64 (8 bytes).
2. plec_math.py — Full algebraic & geometric library (\(\mathbb{R}_{P}\)). Supports arbitrary floats, division (A⁻¹), hexagonal norm \(\Vert{}A\Vert{}\), and Cartesian \((x, y) \leftrightarrow (p, m, k)\) coordinate conversion.

Quick Start

python
from plec_engine import Plec3BitEngine
from plec_math import PlecNumber

# 1. Ultra-fast 3-bit mode (8 bytes for 21 states)
engine = Plec3BitEngine()
res = engine.add(0b100, 0b011)  # +1 and -1 cancel out -> 000
packed = engine.pack_21([0b100, 0b010, 0b011] * 7)

# 2. Full algebraic & geometric mode
a = PlecNumber(8, 5, 5)  # Automatically reduces to Plec(3, 0, 0)
b = PlecNumber.from_cartesian(3.0, 1.732)
print(f"Distance: {a.distance_to(b):.2f}")
Используйте код с осторожностью.

Русская версия: Плекатика (plec-engine)

Плекатика — это компактный математический и вычислительный движок, построенный на трёх равноправных направлениях (+, −, |) под углом 120° вместо привычной квадратной сетки и двух знаков.
Библиотека работает на чистом Python без сторонних зависимостей, запускается на обычных процессорах и сжимает 21 состояние в одно 64-битное число (8 байт) с мгновенными вычислениями за O(1).

Кому и зачем это нужно?

1. Создателям игр и карт (Геймдев)
	• Проблема: В играх с шестиугольными клетками приходится постоянно считать дробные числа, \(\sqrt{3}\), синусы и косинусы.
	• Решение: Шаг в любую из 6 сторон считается простым целым сложением, а вся карта занимает в памяти до 10 раз меньше места.
2. Разработчикам ИИ и нейросетей
	• Проблема: Обычные нейросети тратят много памяти, а при сложении «за (+10)» и «против (-10)» получают 0, путая спор с пустотой.
	• Решение: Движок упаковывает 21 вес в одно число и до сокращения Reduce отличает активный спор (1, 1, 0) от реальной пустоты (0, 0, 0).
3. Инженерам, физикам и химикам
	• Проблема: Трёхфазный ток, кристаллы и молекулы (например, графен) устроены под углом 120°, но их неудобно считать в квадратных координатах.
	• Решение: Плекатика считает трёхфазные системы и гексагональные решётки напрямую по трём осям, мгновенно показывая любой перекос фаз.
4. Математикам и энтузиастам
	• Задача: Протестировать новую алгебраическую систему с законом равновесия (+1) + (-1) + (|1) = 0, проверить теоремы на коде и предложить свои улучшения.

Что внутри репозитория?

• plec_engine.py — быстрый 3-битный движок (коды от 000 до 111). Все операции заранее просчитаны в мини-таблицы (шпаргалки на 64 ячейки), а 21 число упаковывается в один uint64.
• plec_math.py — полная математическая и геометрическая библиотека. Поддерживает дробные числа, деление, вычисление плековой нормы \(\Vert{}A\Vert{}\) и перевод координат \((x, y) \leftrightarrow (p, m, k)\).

Как поучаствовать?

Скачайте код, запустите оба файла (python plec_engine.py и python plec_math.py) и откройте вкладку Issues, если найдёте способ ускорить алгоритмы или захотите предложить задачу для тестов!

License / Лицензия

MIT License — свободно для изучения, тестов и использования с указанием авторства.
