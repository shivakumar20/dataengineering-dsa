import pytest


@pytest.mark.parametrize("args, expected", [
    ((13,), True),
    ((10,), False),
    ((1,), False),
    ((2,), True),
    ((49,), False),
    ((-7,), False),
])
def test_is_prime(args, expected):
    from number_checks import is_prime

    assert is_prime(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((2024,), True),
    ((1900,), False),
    ((2000,), True),
    ((2023,), False),
])
def test_is_leap_year(args, expected):
    from number_checks import is_leap_year

    assert is_leap_year(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((16,), True),
    ((18,), False),
    ((1,), True),
    ((0,), False),
    ((-8,), False),
])
def test_is_power_of_two(args, expected):
    from number_checks import is_power_of_two

    assert is_power_of_two(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((49,), True),
    ((14,), False),
    ((0,), True),
    ((-4,), False),
    ((1000000000000000000000000000001,), False),
])
def test_is_perfect_square(args, expected):
    from number_checks import is_perfect_square

    assert is_perfect_square(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((153,), True),
    ((123,), False),
    ((0,), True),
    ((9474,), True),
    ((-153,), False),
])
def test_is_armstrong(args, expected):
    from number_checks import is_armstrong

    assert is_armstrong(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((-5, 10), True),
    ((-3, -7), False),
    ((0, -4), False),
    ((3, 8), False),
])
def test_have_opposite_signs(args, expected):
    from number_checks import have_opposite_signs

    assert have_opposite_signs(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((10, 25, 18), 25),
    ((7, 7, 3), 7),
    ((-1, -5, -3), -1),
    ((1, 2, 3), 3),
])
def test_largest_of_three(args, expected):
    from number_checks import largest_of_three

    assert largest_of_three(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((98765,), 5),
    ((-42,), 2),
    ((0,), 1),
])
def test_count_digits(args, expected):
    from digit_problems import count_digits

    assert count_digits(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((1234,), 10),
    ((-567,), 18),
    ((0,), 0),
])
def test_sum_of_digits(args, expected):
    from digit_problems import sum_of_digits

    assert sum_of_digits(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((1234,), 4321),
    ((-560,), -65),
    ((100,), 1),
    ((0,), 0),
])
def test_reverse_integer(args, expected):
    from digit_problems import reverse_integer

    assert reverse_integer(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((121,), True),
    ((-121,), False),
    ((10,), False),
    ((0,), True),
])
def test_is_palindrome_number(args, expected):
    from digit_problems import is_palindrome_number

    assert is_palindrome_number(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((122333, 3), 3),
    ((1000, 0), 3),
    ((0, 0), 1),
    ((-55, 5), 2),
    ((123, 9), 0),
])
def test_count_digit(args, expected):
    from digit_problems import count_digit

    assert count_digit(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((5,), ['1', '2', 'Fizz', '4', 'Buzz']),
    ((15,), ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']),
    ((0,), []),
])
def test_fizz_buzz(args, expected):
    from sequences_and_math import fizz_buzz

    assert fizz_buzz(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((10,), [2, 4, 6, 8, 10]),
    ((7,), [2, 4, 6]),
    ((1,), []),
])
def test_even_numbers(args, expected):
    from sequences_and_math import even_numbers

    assert even_numbers(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((5,), [0, 1, 1, 2, 3]),
    ((1,), [0]),
    ((0,), []),
    ((2,), [0, 1]),
])
def test_fibonacci(args, expected):
    from sequences_and_math import fibonacci

    assert fibonacci(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((5,), 15),
    ((10,), 55),
    ((0,), 0),
    ((-3,), 0),
])
def test_sum_of_naturals(args, expected):
    from sequences_and_math import sum_of_naturals

    assert sum_of_naturals(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((5,), 120),
    ((0,), 1),
    ((1,), 1),
    ((20,), 2432902008176640000),
])
def test_factorial(args, expected):
    from sequences_and_math import factorial

    assert factorial(*args) == expected
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("args, expected", [
    ((10,), 2),
    ((25,), 6),
    ((4,), 0),
    ((100,), 24),
])
def test_trailing_zeros_in_factorial(args, expected):
    from sequences_and_math import trailing_zeros_in_factorial

    assert trailing_zeros_in_factorial(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((12, 18), 6),
    ((7, 5), 1),
    ((0, 9), 9),
    ((-12, 18), 6),
])
def test_gcd(args, expected):
    from sequences_and_math import gcd

    assert gcd(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((4, 6), 12),
    ((7, 5), 35),
    ((0, 5), 0),
    ((-4, 6), 12),
])
def test_lcm(args, expected):
    from sequences_and_math import lcm

    assert lcm(*args) == expected
