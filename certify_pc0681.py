"""Exact rational certificates and finite arithmetic checks for PC-681."""

import json
from fractions import Fraction
from itertools import combinations, permutations, product


def is_prime(prime):
    if type(prime) is not int or prime < 2:
        return False
    if prime % 2 == 0:
        return prime == 2
    divisor = 3
    while divisor * divisor <= prime:
        if prime % divisor == 0:
            return False
        divisor += 2
    return True


def _validate_prime(prime):
    if not is_prime(prime):
        raise ValueError('expected a positive integer prime')


def _exact(value):
    if type(value) not in (int, Fraction):
        raise TypeError('expected int or Fraction')
    return value


def _multiplicity(number, prime):
    if number.bit_length() > 1024:
        candidate = prime
        exponent = 1
        while candidate < number:
            candidate *= candidate
            exponent *= 2
        if candidate == number:
            return exponent
    powers = []
    power = prime
    while number % power == 0:
        powers.append(power)
        power *= power
    exponent = 0
    for power in reversed(powers):
        exponent *= 2
        if number % power == 0:
            number //= power
            exponent += 1
    return exponent


def order(value, prime):
    """Return the additive order of a nonzero int or Fraction."""
    _validate_prime(prime)
    _exact(value)
    if not value:
        raise ValueError('zero has no finite order')
    return (_multiplicity(abs(value.numerator), prime)
            - _multiplicity(value.denominator, prime))


def certificate(masses, prime):
    """Return normalized sorted depths and separation margins, or None."""
    _validate_prime(prime)
    values = [_exact(mass) for mass in masses]
    if len(values) < 3 or min(values) <= 0:
        raise ValueError('expected at least three positive masses')
    ranked = sorted((order(mass, prime), mass) for mass in values)
    base = ranked[0][0]
    depths = [depth - base for depth, mass in ranked]
    if depths[1] or order(ranked[0][1] + ranked[1][1], prime) != base:
        return None
    margins = []
    total = 0
    for depth in depths[2:]:
        margin = depth - (2 * len(values) - 1) * total
        if margin <= 0:
            return None
        margins.append(margin)
        total += depth
    return depths, margins


def _check(condition):
    if not condition:
        raise AssertionError('arithmetic verification failed')


def _six(depths):
    count = 0
    for coeffs in product(range(-11, 12), repeat=4):
        first, second, third, fourth = coeffs
        if not (first * depths[2] + second * depths[3]
                + third * depths[4] + fourth * depths[5]):
            _check(not any(coeffs))
        count += 1
    _check(count == 279841)
    margins = []
    for pivot in range(2, 6):
        weights = [sum(pair) for pair in combinations(depths[:pivot], 2)]
        losses = {0}
        for weight in weights:
            losses = {loss + sign * weight for loss in losses for sign in (-1, 0, 1)}
        _check(max(map(abs, losses)) == (pivot - 1) * sum(depths[:pivot]))
        margins.append(depths[pivot] - max(map(abs, losses)) - max(weights))
    _check(margins == [1, 9, 92, 944])
    return dict(coefficient_vectors=count, third_side_margins=margins)


def _examples():
    results = {}
    for size, second in ((6, 4), (6, 1), (7, 1), (8, 1)):
        depths = [0, 0] + [(2 * size)**index for index in range(size - 2)]
        masses = [1, second] + [3**depth for depth in depths[2:]]
        _check(masses[1] == masses[0] + (masses[2] if second == 4 else 0))
        actual = certificate(masses, 3)
        _check(actual == (depths, [1] * (size - 2)))
        report = dict(depths=actual[0], separation_margins=actual[1])
        if size == 6:
            _check(certificate([Fraction(mass, 9) for mass in reversed(masses)], 3) == actual)
            report.update(_six(actual[0]))
        results['N={0}, m2={1}'.format(size, second)] = report
    return results


def _oracle_cases():
    count = 0
    for size in (3, 4):
        for prime in (2, 3, 5):
            powers = {depth: Fraction(prime)**depth for depth in (-2, -1, 0, 1, 6, 8)}
            for exponents in product(sorted(powers), repeat=size):
                for first in (1, prime - 1):
                    units = [first] + [1] * (size - 1)
                    masses = [unit * powers[depth] for unit, depth in zip(units, exponents)]
                    expected = False
                    for perm in permutations(range(size)):
                        left, right = perm[:2]
                        base = exponents[left]
                        if exponents[right] != base or (units[left] + units[right]) % prime == 0:
                            continue
                        tail = [exponents[index] - base for index in perm[2:]]
                        if tail[0] > 0 and (size == 3 or tail[1] > 7 * tail[0]):
                            expected = True
                    _check((certificate(masses, prime) is not None) == expected)
                    count += 1
    _check(count == 9072)
    return count


def _approximate(target, prime, depth, denominator):
    step = prime**(depth + 1)
    offset = denominator * prime**depth % step
    numerator = offset + step * round((target * denominator - offset) / step)
    value = Fraction(numerator, denominator)
    _check(value > 0 and order(value, prime) == depth)
    _check(abs(value - target) <= Fraction(step, 2 * denominator))
    return value


def _hyperplanes():
    results = []
    for coefficients, prime, target in (
            ((1, -1, 1, 0), 3, (1, 2, 1, 1)),
            ((1, -1, 0, 0), 3, (1, 1, 1, 1)),
            ((1, 2, -3, -1), 5, (2, 1, 1, 1))):
        left = next(index for index, coef in enumerate(coefficients) if coef > 0)
        right = next(index for index, coef in enumerate(coefficients) if coef < 0)
        positive, negative = coefficients[left], coefficients[right]
        _check(positive * negative * (negative - positive) % prime != 0)
        masses = [0] * 4
        free = [left] + [index for index in range(4) if index not in (left, right)]
        for index, depth in zip(free, (0, 1, 8)):
            masses[index] = _approximate(Fraction(target[index]), prime, depth, prime**16 + 1)
        masses[right] = -sum(coef * mass for coef, mass in zip(coefficients, masses)) / negative
        _check(sum(coef * mass for coef, mass in zip(coefficients, masses)) == 0)
        _check(max(abs(mass - goal) for mass, goal in zip(masses, target)) < Fraction(1, 100))
        _check(certificate(masses, prime) == ([0, 0, 1, 8], [1, 1]))
        results.append(dict(coefficients=coefficients, prime=prime, masses=list(map(str, masses))))
    return results


def _identities():
    """Illustrative algebraic identities only; not a proof of the inequalities."""
    for gamma, pivot, chosen, other, loss in product(range(-1, 2), repeat=5):
        lower = 2 * (gamma + pivot + chosen) - 2 * loss
        _check(lower - 2 * (gamma + chosen + other) == 2 * (pivot - loss - other))
    for size, total in product(range(3, 9), range(4)):
        _check((2 * size - 1) * total - (size - 3) * total - total == (size + 1) * total)


def _negative_tests():
    for masses in ([1, 2, 3], [1, 4, 3, 3**7], [1] * 6):
        _check(certificate(masses, 3) is None)
    _check(certificate([1, 1, Fraction(3, 10)], 3) is not None)
    cases = [(order, 0, 3), (order, 0.3, 3), (certificate, [1, 1, 0.3], 3),
             (certificate, [1, 1, 0], 3), (certificate, [1, -1, 3], 3),
             (certificate, [1, 1], 3), (certificate, [True, 1, 3], 3)]
    for prime in (-3, -1, 0, 1, 4, 9, 25, 3.0, True, Fraction(3)):
        cases.extend([(order, 1, prime), (certificate, [1, 1, 3], prime)])
    for function, value, prime in cases:
        try:
            function(value, prime)
        except (ValueError, TypeError):
            continue
        raise AssertionError('invalid input accepted')
    return len(cases)


if __name__ == '__main__':
    _identities()
    print(json.dumps(dict(status='PASS', examples=_examples(), hyperplanes=_hyperplanes(),
                          permutation_cases=_oracle_cases(), invalid_inputs=_negative_tests(),
                          illustrative_algebraic_identities='PASS (not a proof)'),
                     sort_keys=True, indent=2))
