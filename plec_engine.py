"""
Plekatika (Плекатика) — 3-Bit Hexagonal & Ternary Math Engine
Author: Plekatika Research Project
License: MIT

Компактный вычислительный движок на основе трёх равноправных направлений (+, -, |)
с упаковкой 21 состояния в одно 64-битное целое число и O(1) табличными вычислениями.
"""


class Plec3BitEngine:
    def __init__(self):
        # 8 базовых 3-битных состояний: биты [p, m, k]
        self.states = [
            (0, 0, 0),  # 0: 000 — Ноль / Покой
            (0, 0, 1),  # 1: 001 — Направление | (поворот 240°)
            (0, 1, 0),  # 2: 010 — Направление - (поворот 120°)
            (0, 1, 1),  # 3: 011 — Противоположное к + (классический -1)
            (1, 0, 0),  # 4: 100 — Направление + (классический +1)
            (1, 0, 1),  # 5: 101 — Противоположное к -
            (1, 1, 0),  # 6: 110 — Противоположное к |
            (1, 1, 1),  # 7: 111 — Активное равновесие (сокращается в 000)
        ]

        # Таблицы быстрого поиска (Lookup Tables — O(1))
        self.reduce_lut = [0] * 8
        self.neg_lut = [0] * 8
        self.rot_lut = [0] * 8
        self.add_lut = [[0] * 8 for _ in range(8)]
        self.sub_lut = [[0] * 8 for _ in range(8)]
        self.mul_lut = [[0] * 8 for _ in range(8)]

        self._build_all_tables()

    def _reduce_and_clamp(self, p, m, k):
        """Закон равновесия: вычитание минимума и приведение к 3-битному коду."""
        t = min(p, m, k)
        p, m, k = p - t, m - t, k - t
        p = 1 if p > 0 else 0
        m = 1 if m > 0 else 0
        k = 1 if k > 0 else 0
        return (p << 2) | (m << 1) | k

    def _build_all_tables(self):
        """Предрасчёт всех таблиц при инициализации движка."""
        # 1. Унарные операции (сокращение, отрицание, поворот на 120°)
        for a in range(8):
            p, m, k = self.states[a]
            self.reduce_lut[a] = self._reduce_and_clamp(p, m, k)
            # Аддитивное противоположное (-A): дополнение до равновесия
            self.neg_lut[a] = self._reduce_and_clamp(m + k, p + k, p + m)
            # Циклический поворот ω(p, m, k) = (k, p, m)
            self.rot_lut[a] = self._reduce_and_clamp(k, p, m)

        # 2. Бинарные операции (сложение, вычитание, циклическое умножение)
        for a in range(8):
            pa, ma, ka = self.states[a]
            for b in range(8):
                pb, mb, kb = self.states[b]

                # Сложение
                self.add_lut[a][b] = self._reduce_and_clamp(
                    pa + pb, ma + mb, ka + kb
                )

                # Вычитание: A - B = A + (-B)
                neg_b = self.neg_lut[b]
                pnb, mnb, knb = self.states[neg_b]
                self.sub_lut[a][b] = self._reduce_and_clamp(
                    pa + pnb, ma + mnb, ka + knb
                )

                # Умножение по таблице поворотов на 120°
                p_res = pa * pb + ma * kb + ka * mb
                m_res = pa * mb + ma * pb + ka * kb
                k_res = pa * kb + ka * pb + ma * mb
                self.mul_lut[a][b] = self._reduce_and_clamp(p_res, m_res, k_res)

    # --- БЫСТРЫЕ ОПЕРАЦИИ ЗА O(1) ---

    def reduce(self, code):
        return self.reduce_lut[code & 0b111]

    def neg(self, code):
        """Аддитивное противоположное число (-A)."""
        return self.neg_lut[code & 0b111]

    def rotate_120(self, code):
        """Циклический поворот ω(A) на 120°."""
        return self.rot_lut[code & 0b111]

    def add(self, code_a, code_b):
        """Быстрое сложение через таблицу поиска."""
        return self.add_lut[code_a & 0b111][code_b & 0b111]

    def sub(self, code_a, code_b):
        """Быстрое вычитание через таблицу поиска."""
        return self.sub_lut[code_a & 0b111][code_b & 0b111]

    def mul(self, code_a, code_b):
        """Быстрое умножение через таблицу поиска."""
        return self.mul_lut[code_a & 0b111][code_b & 0b111]

    # --- БИТОВАЯ УПАКОВКА (21 ЧИСЛО В 64 БИТА) ---

    def pack_21(self, codes):
        """Упаковывает список до 21 плекового кода в одно 64-битное целое число."""
        packed = 0
        for i, code in enumerate(codes[:21]):
            packed |= (code & 0b111) << (i * 3)
        return packed

    def unpack_21(self, packed, count=21):
        """Извлекает список плековых кодов из 64-битного числа."""
        return [(packed >> (i * 3)) & 0b111 for i in range(count)]


# --- ДЕМОНСТРАЦИЯ РАБОТЫ ---
if __name__ == "__main__":
    plec = Plec3BitEngine()

    plus_1 = 0b100   # (1, 0, 0)
    minus_1 = 0b011  # (0, 1, 1)
    dir_m = 0b010    # (0, 1, 0)

    print("=== Проверка арифметики плекатики ===")
    print(f"100 (+1) + 011 (-1) = {plec.add(plus_1, minus_1):03b} (ожидается 000)")
    print(f"Поворот 100 на 120° = {plec.rotate_120(plus_1):03b} (ожидается 010)")
    print(f"Умножение 010 * 010 = {plec.mul(dir_m, dir_m):03b} (ожидается 001)")
    print(f"Вычитание 100 - 100 = {plec.sub(plus_1, plus_1):03b} (ожидается 000)")

    print("\n=== Проверка сжатия памяти ===")
    sample_data = [0b100, 0b010, 0b011, 0b001, 0b101, 0b110, 0b000] * 3
    packed = plec.pack_21(sample_data)
    restored = plec.unpack_21(packed)

    print(f"Исходные 21 число : {[f'{x:03b}' for x in sample_data]}")
    print(f"Упаковано в uint64: {packed} (занимает всего 8 байт)")
    print(f"Распаковка верна  : {sample_data == restored}")
