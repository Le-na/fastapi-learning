"""
assert в Python проверяет условие и вызывает исключение AssertionError,
если оно ложно.
Если условие истинно, программа продолжает работу без изменений.
"""


#функция которую проверяем
def sum_number(a: int, b: int) -> int:
    return a + b

#тест для положительных чисел
def test_sum_positive():
    assert sum_number(2, 3) == 5

#тест для отрицательных чисел
def test_sum_negative():
    assert sum_number(-2, -3) == -5
    # assert sum_number(-1, -3) == -5 омается пара  "аргументы + ожидание"


def test_check_zero():
    assert sum_number(0, 5) == 5