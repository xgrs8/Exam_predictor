"""The recipes of Engineering Mathematics I. Each one makes a new question of one form, backwards from a clean answer.

A recipe gets r (random numbers) and returns
    the question, the answer, the number of the bank question that it imitates, and sometimes its size.
"""

from math import factorial, gcd
from fractions import Fraction

from writing import *

SMALL = [-3, -2, -1, 1, 2, 3]


def direct_integration(r):
    """Choose y first, then differentiate it to get f(x)."""
    k = r.choice("abcd")
    if k == "a":
        a = r.choice([1, 2, 3])
        m = r.randint(2, 5)
        c = r.randint(1, 5)
        return (f"{expo(a, 'x')} y′ = {a * m},  y(0) = {c}", "y = " + terms([(c + m, ""), (-m, expo(-a, "x"))]), 1)
    if k == "b":
        n = r.choice([2, 3])
        m = r.randint(1, 4)
        c = r.choice([-2, -1, 1, 2, 3, 4])
        return (f"y′ = {terms([(m * n, power(n - 1, 'x'))])},  y(1) = {minus(m + c)}", "y = " + terms([(m, power(n, "x")), (c, "")]), 3)
    if k == "c":
        m = r.randint(1, 4)
        b = r.choice([-4, -3, -2, 2, 3, 4])
        return ("y′ = " + terms([(3 * m, "x²"), (b, "sin x")]), "y = " + terms([(m, "x³"), (-b, "cos x")]) + " + C", 6)
    m = r.choice([1, 2, 3])
    return (f"y′ = {2 * m}/(x³ + x),  y(1) = 0", "y = " + terms([(2 * m, "ln x"), (-m, "ln(x² + 1)"), (m, "ln 2")]), 4)


def separable_powers(r):
    """Choose a clean y, then separate x and y backwards."""
    k = r.choice("abcd")
    if k == "a":
        m = r.randint(1, 4)
        c = r.randint(2, 5)
        return (f"y′ = {2 * m}x y²,  y(0) = 1/{c}", f"y = 1/({terms([(c, ''), (-m, 'x²')])})", 7)
    if k == "b":
        a = r.randint(2, 6)
        c = r.choice([2, 3])
        return (f"y′ = {a}x²/y²,  y(1) = {c}", f"y = ∛({terms([(a, 'x³'), (c ** 3 - a, '')])})", 9)
    if k == "c":
        c = r.choice([2, 3, 4])
        return (f"y′ = −{c * c}x/(y e^(x²)),  y(0) = {c}", f"y = {c}e^(−x²/2)", 11)
    a = r.randint(2, 6)
    c = r.randint(1, 5)
    return (f"y′ = {a}x/y,  y(0) = {c}", f"y = √({a}x² + {c * c})", 9, 1)


def separable_sine(r):
    """Choose the number a and the power of sin x, cos x or x."""
    a = r.randint(2, 5)
    k = r.choice([1, 2, 3])
    f = r.choice("scx")
    if f == "s":
        return (f"sin x/({a} + y) · y′ = {terms([(k, 'cos x')])}", f"y = A sin{raised(k)} x − {a}", 8)
    if f == "c":
        return (f"cos x/({a} + y) · y′ = {terms([(-k, 'sin x')])}", f"y = A cos{raised(k)} x − {a}", 8)
    k = r.choice([2, 3, 4])
    return (f"x/({a} + y) · y′ = {k}", f"y = Ax{raised(k)} − {a}", 8)


def separable_tangent(r):
    """Choose a and the point where y = 0. The answer is always a tan."""
    a = r.choice([1, 2, 3, 4])
    c = r.choice([1, 2, 3])
    if a == 1:
        c = r.choice([2, 3, 4])
        return (f"y′ = y² + 1,  y({c}) = 0", f"y = tan(x − {c})", 10)
    return (f"y′ = y² + {a * a},  y({c}) = 0", f"y = {a} tan({a}(x − {c}))", 10)


def separable_products(r):
    """Keep b = a or b = −a, so the powers disappear."""
    a = r.choice([2, 3, 4, 5])
    if r.random() < 0.5:
        return (f"y′ − y(y + {a})/(x(x − {a})) = 0", f"y/(y + {a}) = A(x − {a})/x", 12)
    return (f"y′ − y(y + {a})/(x(x + {a})) = 0", f"y/(y + {a}) = Ax/(x + {a})", 12)


def exact_equation(r):
    """Choose the answer F(x, y) first. M is its x-derivative and N is its y-derivative."""
    b = r.choice([-4, -3, -2, 2, 3, 4, 5])
    p = r.choice([2, 3])
    q = r.choice([1, 2])
    a, c = (r.randint(1, 4), r.randint(1, 4))
    if q == 1:
        c = 0
        b = abs(b)
    N = terms([(b, "x"), (2 * c, "y")])
    M = terms([(p * a, power(p - 1, "x")), (b, "y")])
    G = terms([(a, power(p, "x")), (b, "xy"), (c, "y²")])
    return (f"({M})dx + " + (f"({N})dy" if " " in N or N[0] == "−" else f"{N} dy") + " = 0", G + " = C", 13 if p == 2 else 14)


def if_cosine(r):
    """Change the sign and the starting value."""
    k = r.randint(2, 6)
    v = r.choice("abcd")
    e = r.choice([1, -1])
    if v == "a":
        return (f"cos x · y′ + sin x · y = 1,  y(π) = {k}", f"y = sin x − {k} cos x", 15)
    if v == "b":
        return (
            f"cos x · y′ + sin x · y = {minus(e)},  y(0) = {k}",
            "y = " + terms([(e, "sin x")] if 0 else [(k, "cos x"), (e, "sin x")]),
            15,
        )
    if v == "c":
        return (f"y′ = y tan x {('+' if e > 0 else '−')} sec x,  y(0) = {k}", f"y = ({k} {('+' if e > 0 else '−')} x) sec x", 26)
    return (f"cos x · y′ − sin x · y = {minus(e)},  y(0) = {k}", f"y = ({k} {('+' if e > 0 else '−')} x) sec x", 26)


def if_constant(r):
    """Choose y first, with a clean particular part, then put it in the left side to get f(x)."""
    v = r.choice("abcd")
    a = r.choice([1, 2, 3, 4])
    K = r.choice([1, 2, 3, 4, 5])
    if v == "a":
        m = r.choice([1, 2, 3])
        if r.random() < 0.5:
            return (f"y′ + {terms([(a, 'y')])} = {terms([(m, expo(-a, 'x'))])}", f"y = {expo(-a, 'x')}({terms([(m, 'x')])} + C)", 16)
        return (
            f"y′ + {terms([(a, 'y')])} = {terms([(m, expo(-a, 'x'))])},  y(0) = {K}",
            f"y = {expo(-a, 'x')}({terms([(m, 'x'), (K, '')])})",
            20,
        )
    if v == "b":
        j = r.choice([1, 2]) if a < 3 else 1
        return (
            f"y′ + {terms([(a, 'y')])} = {terms([(a * a * j, 'x')])},  y(0) = {minus(K - j)}",
            "y = " + terms([(a * j, "x"), (-j, ""), (K, expo(-a, "x"))]),
            19,
        )
    if v == "c":
        j = r.choice([1, 2, 3])
        a = r.choice([1, 2])
        L = r.choice([1, 2, 3])
        al, be, ga = (j, -2 * j, 2 * j) if a == 1 else (2 * j, -2 * j, j)
        return (
            f"{terms([(L, 'y′'), (L * a, 'y')])} = {terms([(L * a * al, 'x²')])},  y(0) = {minus(ga + K)}",
            "y = " + terms([(al, "x²"), (be, "x"), (ga, ""), (K, expo(-a, "x"))]),
            18,
        )
    k = r.choice([1, 2, 3])
    m = r.choice([1, 2])
    return (
        f"y′ + {terms([(a, 'y')])} = {terms([(m * (a + k), expo(k, 'x'))])},  y(0) = {m + K}",
        "y = " + terms([(m, expo(k, "x")), (K, expo(-a, "x"))]),
        20,
    )


def if_x_times_y(r):
    """Choose y first (a power of x plus C), then put it in the left side to get f(x)."""
    v = r.choice("aabbcd")
    L = lambda a: terms([(1, "x y′"), (a, "y")])
    if v == "a":
        while 1:
            a = r.choice([-3, -2, -1, 1, 2, 3])
            n = r.choice([1, 2, 3, 4])
            if n + a > 0 and n != -a:
                break
        m = r.choice([1, 2, 3])
        K = r.choice([-2, -1, 1, 2, 3])
        h = (K, power(-a, "x")) if a < 0 else (K, None, power(a, "x"))
        return (
            f"{L(a)} = {terms([(m * (n + a), power(n, 'x'))])},  y(1) = {minus(m + K)}",
            "y = " + terms([(m, power(n, "x")), h]),
            21 if a > 0 else 22,
        )
    if v == "b":
        a = r.choice([1, 2, 3, 4])
        k = r.choice([1, 2, 3, 4, 5])
        return (f"{L(-a)} = {terms([(k, power(a, 'x'))])}", f"y = {terms([(k, power(a, 'x') + ' ln x')])} + C{power(a, 'x')}", 24)
    if v == "c":
        a = r.choice([1, 2, 3])
        if r.random() < 0.5:
            return (
                f"{L(-a)} = {power(a + 2, 'x')} sin x",
                f"y = −{power(a + 1, 'x')} cos x + {power(a, 'x')} sin x + C{power(a, 'x')}",
                23,
            )
        return (f"{L(-a)} = {power(a + 2, 'x')} cos x", f"y = {power(a + 1, 'x')} sin x + {power(a, 'x')} cos x + C{power(a, 'x')}", 23)
    k = r.choice([1, 2, 3])
    if r.random() < 0.5:
        return (f"y′ + y/x = {terms([(k, 'cos x')])}", f"y = {terms([(k, 'sin x')])} + {terms([(k, '(cos x)/x')])} + C/x", 17)
    return (f"y′ + y/x = {terms([(k, 'eˣ')])}", f"y = {terms([(k, 'eˣ')])} − {terms([(k, 'eˣ/x')])} + C/x", 17)


def if_two_a_x(r):
    """Change a and P(x), but keep x alone on the right side."""
    a = r.choice([1, 2, 3])
    v = r.choice("abc")
    if v == "a":
        return (f"y′ − {2 * a}xy = x", f"y = C{'e^(' + terms([(a, 'x²')]) + ')'} − 1/{2 * a}", 27)
    if v == "b":
        return (f"y′ + {2 * a}xy = x", f"y = 1/{2 * a} + Ce^(−{terms([(a, 'x²')])})", 27)
    k = r.choice([-4, -3, -2, 1, 2, 3, 4])
    a = r.choice([1, 1, 2])
    p = f"(x² {('−' if k < 0 else '+')} {abs(k)})"
    return (f"{p} y′ + {2 * a}xy = x", f"y = (x²/2 + C)/{p}" if a == 1 else f"y = 1/4 + C/{p}²", 25)


def bernoulli(r):
    """Choose the clean answer for the new variable v, then go back to y."""
    v = r.choice("abcd")
    if v == "a":
        a = r.choice([1, 2, 3, 4])
        m = r.choice([1, 2, 3])
        return (f"y′ + {terms([(a, 'y')])} = {terms([(a * m, 'y²')])}", f"y = 1/({m} + C{expo(a, 'x')})", 28)
    if v == "b":
        p, k = r.choice([(1, 1), (3, 1), (5, 1), (5, 2), (1, 2), (5, 3), (3, 3)])
        d = k + 1 - p
        q = abs(d) if d % 2 else abs(d) // 2
        q *= r.choice([1, 2, 3])
        m = Fraction(2 * q, d)
        return (
            f"y′ − ({p}/(2x))y = {terms([(q, power(k, 'x'))])} y^(−1)",
            f"y² = Cx{raised(p)} {('−' if m < 0 else '+')} {terms([(abs(m), power(k + 1, 'x'))])}",
            29,
        )
    if v == "c":
        k = r.choice([1, 2, 3])
        m = r.choice([1, 2])
        return (f"y′ + y/x = {terms([(k * m, power(k, 'x'))])} y²", f"y = 1/(Cx − {terms([(m, power(k + 1, 'x'))])})", 28)
    a = r.choice([1, 2, 3])
    m = r.choice([1, 2, 3])
    return (f"y′ + {terms([(a, 'y')])} = {terms([(a * m, 'y³')])}", f"1/y² = {m} + C{expo(2 * a, 'x')}", 28)


def fractions_two_factors(r, v="x"):
    """Choose the two small fractions first, then add them."""
    a, b = two_roots(r, -5, 5)
    while 1:
        A, B = (r.choice(SMALL), r.choice(SMALL))
        if A + B > 0:
            break
    N = poly([A + B, -(A * b + B * a)], v)
    D = poly(times([1, -a], [1, -b]), v) if r.random() < 0.6 else None
    return (
        over(N, D) if D else over(N, factor(v, a) + factor(v, b), True),
        terms([(A, None, factor(v, a)), (B, None, factor(v, b))]),
        30 if D else 36,
    )


def squared_parts(r):
    """A/(v − a) + B/(v − a)² − A/(v − b), added to one fraction."""
    while 1:
        a, b = two_roots(r, -3, 3, True)
        A, B = (r.choice([-2, -1, 1, 2]), r.choice(SMALL))
        N = [A * (a - b) + B, -A * a * (a - b) - B * b]
        if N[0] > 0 and max(map(abs, N)) < 16:
            return (a, b, A, B, N)


squared_bottom = lambda v, a, b: factor(v, b) + factor(v, a, 2) if b == 0 else factor(v, a, 2) + factor(v, b)


def fractions_squared(r):
    """Choose the three small fractions first, then add them."""
    a, b, A, B, N = squared_parts(r)
    return (
        over(poly(N, "x"), squared_bottom("x", a, b), True),
        terms([(A, None, factor("x", a)), (B, None, factor("x", a, 2)), (-A, None, factor("x", b))]),
        31,
    )


def fractions_quadratic(r):
    """Choose the two small fractions first, then add them."""
    while 1:
        b, c = (r.randint(-2, 2), r.randint(1, 5))
        a = r.choice([-3, -2, -1, 1, 2, 3])
        if b * b < 4 * c:
            break
    p, q, k = (r.choice([1, 2, 3]), r.choice([-3, -2, -1, 1, 2, 3]), r.choice([-1, 1, 2, 3]))
    D = poly([1, b, c], "x")
    if plus(times([p, q], [1, -a]), scaled(k, [1, b, c]))[0] < 0:
        return fractions_quadratic(r)
    return (
        over(poly(plus(times([p, q], [1, -a]), scaled(k, [1, b, c])), "x"), f"({D}){factor('x', a)}", True),
        f"({poly([p, q], 'x')})/({D})" + (" − " if k < 0 else " + ") + f"{abs(k)}/{factor('x', a)}",
        32,
    )


def fractions_quadratic_squared(r):
    """Choose the two small fractions first, then add them."""
    a = r.randint(1, 5)
    p = r.randint(1, 6)
    d = r.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    D = f"(x² + {a})"
    return (
        over(poly([p, 0, a * p + d, 0], "x"), D + "²"),
        f"{terms([(p, 'x')])}/{D}" + (" − " if d < 0 else " + ") + f"{terms([(abs(d), 'x')])}/{D}²",
        33,
    )


def fractions_division(r):
    """Choose the division result and the remainder, then multiply back."""
    m, n, k, c = (
        r.choice([1, 2, 3, 4]),
        r.choice([-3, -2, -1, 1, 2, 3]),
        r.choice([-3, -2, -1, 1, 2, 3]),
        r.choice([-5, -4, -3, -2, 1, 2, 3, 4, 5]),
    )
    return (
        over(poly(plus(times([m, n], [1, -k]), [c]), "x"), poly([1, -k], "x")),
        poly([m, n], "x") + (" − " if c < 0 else " + ") + f"{abs(c)}/{factor('x', k)}",
        34,
    )


def fractions_cubed(r):
    """Choose the three small fractions first, then add them."""
    a = r.choice([-2, -1, 1, 2])
    k = r.choice([1, 2]) * (1 if a > 0 else -1)
    d = r.choice([-4, -3, -2, 2, 3, 4, 5])
    N = plus(scaled(k * a, times([1, -a], [1, -a])), [d, 0])
    return (
        over(poly(N, "x"), "x" + factor("x", a, 3), True),
        terms([(-k, None, "x"), (k, None, factor("x", a)), (d, None, factor("x", a, 3))]),
        40,
    )


def linearity(r):
    """Change the numbers and use the table."""
    v = r.choice("abc")
    if v == "a":
        k, a = (r.randint(2, 7), r.choice([-4, -3, -2, 2, 3, 4]))
        return (f"Find L{{{k}{expo(a)}}}", f"{k}/{factor('s', a)}", 49)
    if v == "b":
        n = r.choice([2, 3])
        a, b = (r.choice([1, 2, 3]), r.choice([-6, -4, -3, -2, 2, 3, 4, 6]))
        return (
            f"Find L{{{terms([(a, power(n, 't')), (b, 't')])}}}",
            terms([(a * factorial(n), None, power(n + 1, "s")), (b, None, "s²")]),
            50,
        )
    a, k, w, b = (r.choice([2, 3, 4, 5]), r.choice([-3, -2, 2, 3]), r.choice([2, 3, 4]), r.choice([2, 3, 4]))
    return (f"Find L{{{a}{expo(k)} + {b} cos {w}t}}", f"{a}/{factor('s', k)} + {b}s/(s² + {w * w})", 49)


def shifting(r):
    """Change a and b, or change the function next to e^(at)."""
    v = r.choice("abcde")
    a = r.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    b = r.choice([1, 2, 3, 4, 5])
    if v == "a":
        n = r.choice([1, 2, 3])
        return (f"Find L{{{power(n, 't')} {expo(a)}}}", f"{factorial(n)}/{factor('s', a, n + 1)}", 60)
    if v == "b":
        return (f"Find L{{{expo(a)} sin {angle(b, 't')}}}", f"{b}/({factor('s', a, 2)} + {b * b})", 61)
    if v == "c":
        return (f"Find L{{{expo(a)} cos {angle(b, 't')}}}", f"{factor('s', a)}/({factor('s', a, 2)} + {b * b})", 53)
    if v == "d":
        a = r.choice([1, 2, 3])
        k = r.choice([2, 4, 6])
        return (f"Find L{{{k}t² {expo(-a)} cosh {angle(a, 't')}}}", f"{k}/s³ + {k}/(s + {2 * a})³", 62)
    a = r.choice([1, 2, 3])
    return (
        f"Find L{{sinh {angle(a, 't')} · cos {angle(b, 't')}}}",
        f"½[(s − {a})/((s − {a})² + {b * b}) − (s + {a})/((s + {a})² + {b * b})]",
        54,
    )


def multiply_by_t(r):
    """Change a, or change between sin, cos, sinh and cosh."""
    a = r.choice([1, 2, 3, 4, 5])
    v = r.choice(["sinh", "cosh", "sin", "cos"])
    sg = "−" if v[-1] == "h" else "+"
    o = "+" if v[-1] == "h" else "−"
    return (
        f"Find L{{t {v} {angle(a, 't')}}}",
        f"{2 * a}s/(s² {sg} {a * a})²" if v[0] == "s" else f"(s² {o} {a * a})/(s² {sg} {a * a})²",
        56 if v[0] == "s" else 63,
    )


def divide_by_t(r):
    """Change a, or use two exponentials, which gives ln."""
    v = r.choice("aab")
    a = r.choice([2, 4, 5, 6])
    if v == "a":
        return (f"Find L{{sin {a}t / t}}", f"π/2 − tan⁻¹(s/{a})", 64)
    a, b = two_roots(r, -3, 4)
    return (f"Find L{{({terms([(1, expo(a)), (-1, expo(b))])})/t}}", f"ln({factor('s', b)}/{factor('s', a)})", 58)


def integral_of_f(r):
    """Change the function inside the integral."""
    v = r.choice("abcd")
    a = r.choice([2, 3, 4, 5])
    g = lambda f: "Find L{∫₀ᵗ " + f + " du}"
    if v == "a":
        a = r.choice([3, 4, 5])
        return (g(f"sin {a}u"), f"{a}/(s(s² + {a * a}))", 70)
    if v == "b":
        a = r.choice([3, 4, 5])
        return (g(f"sinh {a}u"), f"{a}/(s(s² − {a * a}))", 65)
    if v == "c":
        n = r.choice([1, 2, 4])
        return (g(power(n, "u")), f"{factorial(n)}/s{raised(n + 2)}", 71)
    return (g(f"e^({a}u)"), f"1/(s(s − {a}))", 65)


def inverse_from_table(r):
    """Choose f(t) from the table, then write its F(s)."""
    v = r.choice("abc")
    if v == "a":
        n = r.choice([1, 2, 3, 4])
        m = r.choice([1, 2, 3])
        return (inverse(f"{m * factorial(n)}/s{raised(n + 1)}"), terms([(m, power(n, "t"))]), 66)
    w = r.choice([2, 3, 4, 5])
    if v == "b":
        return (inverse(f"s/(s² + {w * w})"), f"cos {w}t", 67)
    m = r.choice([1, 2, 3])
    return (inverse(f"{m * w}/(s² + {w * w})"), terms([(m, f"sin {w}t")]), 67)


def inverse_different_factors(r):
    """Choose the answer (exponentials with whole numbers), then add the fractions."""
    if r.random() < 0.6:
        a, b = two_roots(r, -5, 5)
        while 1:
            A, B = (r.choice([-3, -2, -1, 1, 2, 3, 4]), r.choice([-3, -2, -1, 1, 2, 3, 4]))
            if A + B > 0:
                break
        return (
            inverse(over(poly([A + B, -(A * b + B * a)], "s"), poly(times([1, -a], [1, -b]), "s"))),
            terms(sorted([(A, expo(a)), (B, expo(b))], key=lambda z: z[0] < 0)),
            68,
        )
    while 1:
        a, b = two_roots(r, -3, 3)
        A, B, C = (r.choice([1, 2, 3]), r.choice([-2, -1, 1, 2]), r.choice([-2, -1, 1, 2]))
        if A + B + C > 0:
            break
    q = times([1, -a], [1, -b])
    N = plus(scaled(A, q), scaled(B, [1, -b, 0]), scaled(C, [1, -a, 0]))
    return (inverse(over(poly(N, "s"), poly(q + [0], "s"))), terms([(A, ""), (B, expo(a)), (C, expo(b))]), 79)


def inverse_cubed(r):
    """Choose a and the top number so that the answer has no fractions."""
    while 1:
        a = r.choice([-3, -2, -1, 1, 2, 3])
        p = r.choice([1, 2, 3, 4])
        if a * p % 2 == 0:
            break
    q = Fraction(a * p, 2)
    return (inverse(f"{terms([(p, 's')])}/{factor('s', a, 3)}"), f"{expo(a)}({terms([(p, 't'), (q, 't²')])})", 69)


def inverse_integral_rule(r):
    """Change a, or use s² + a² instead of s + a."""
    a = r.choice([2, 4, 5, 6])
    if r.random() < 0.6:
        return (inverse(f"1/(s(s + {a}))") + " by the integral rule", f"(1 − {expo(-a)})/{a}", 72)
    a = r.choice([2, 3, 4])
    return (inverse(f"{a * a}/(s(s² + {a * a}))") + " by the integral rule", f"1 − cos {a}t", 72)


def inverse_squared(r):
    """Choose the answer first, then add the three fractions."""
    a, b, A, B, N = squared_parts(r)
    return (
        inverse(over(poly(N, "s"), squared_bottom("s", a, b), True)),
        terms([(A, expo(a)), (B, ("t " + expo(a)).strip()), (-A, expo(b))]),
        78,
    )


def inverse_completing_square(r):
    """Choose e^(at)(p cos wt + q sin wt) with whole numbers, then build F(s)."""
    a = r.choice([-3, -2, -1, 1, 2, 3])
    w = r.choice([1, 2, 3, 4])
    p = r.choice([1, 2, 3, 4])
    q = r.choice([-3, -2, -1, 1, 2, 3])
    return (
        inverse(over(poly([p, q * w - p * a], "s"), poly([1, -2 * a, a * a + w * w], "s"))),
        f"{expo(a)}({terms([(p, 'cos ' + angle(w, 't')), (q, 'sin ' + angle(w, 't'))])})",
        76,
    )


def inverse_with_quadratic(r):
    """Choose the exponential, cos and sin parts first, then add the fractions."""
    a = r.choice([-3, -2, -1, 1, 2, 3])
    w = r.choice([1, 1, 2, 3])
    A, B, C = (r.choice([1, 2, 3]), r.choice([-2, -1, 1, 2, 3]), r.choice([-2, -1, 1, 2, 3]))
    N = plus(scaled(A, [1, 0, w * w]), times([B, C * w], [1, -a]))
    if N[0] <= 0 or len(N) < 2:
        return inverse_with_quadratic(r)
    return (
        inverse(over(poly(N, "s"), f"{factor('s', a)}(s² + {w * w})", True)),
        terms([(A, expo(a)), (B, "cos " + angle(w, "t")), (C, "sin " + angle(w, "t"))]),
        80,
    )


def inverse_multiply_by_t(r):
    """Change a, or change + to −, which gives sinh."""
    a = r.choice([2, 3, 4, 5])
    if r.random() < 0.6:
        return (inverse(f"{2 * a}s/(s² + {a * a})²"), f"t sin {a}t", 83)
    return (inverse(f"{2 * a}s/(s² − {a * a})²"), f"t sinh {a}t", 83)


BY_CONVOLUTION = " by convolution"


def convolution_s_squared(r):
    """Change a. The answer keeps the same shape."""
    a = r.choice([2, 3])
    v = r.choice("ab")
    if v == "a":
        return (inverse(f"1/(s²(s² + {a * a}))") + BY_CONVOLUTION, f"({a}t − sin {a}t)/{a ** 3}", 84)
    return (inverse(f"{a * a}/(s²(s² + {a * a}))") + BY_CONVOLUTION, f"t − (1/{a}) sin {a}t", 84)


def convolution_one_s(r):
    """Change a and its sign."""
    a = r.choice([2, 4, 5, 6])
    if r.random() < 0.5:
        return (inverse(f"1/(s(s + {a}))") + BY_CONVOLUTION, f"(1 − {expo(-a)})/{a}", 85)
    return (inverse(f"1/(s(s − {a}))") + BY_CONVOLUTION, f"({expo(a)} − 1)/{a}", 85)


def convolution_two_quadratics(r):
    """Change a. The answer keeps the same shape."""
    a = r.choice([2, 3])
    if a == 3 or r.random() < 0.5:
        return (inverse(f"1/(s² + {a * a})²") + BY_CONVOLUTION, f"(sin {a}t − {a}t cos {a}t)/{2 * a ** 3}", 86)
    return (inverse(f"{2 * a ** 3}/(s² + {a * a})²") + BY_CONVOLUTION, f"sin {a}t − {a}t cos {a}t", 86)


SIZES = [-2, -1, 1, 2, 3]


def equation_power_of_t(r):
    """Choose the roots and the full answer, then calculate b, c, the right side and the conditions."""
    while 1:
        a, b = two_roots(r, -3, 3)
        B, C = from_roots(a, b)
        al, be = (r.choice([1, 2, 3]), r.choice([-3, -2, -1, 0, 1, 2, 3]))
        A1, B1 = (r.choice(SIZES), r.choice(SIZES))
        E = 0
        k = 0
        if r.random() < 0.5:
            k = r.choice([-2, -1, 1, 2, 3])
            E = r.choice([1, 2])
            if k in (a, b):
                continue
        rhs = [C * al, C * be + B * al]
        K = E * (k * k + B * k + C)
        if K < 0:
            continue
        y0, y1 = (be + A1 + B1 + E, al + A1 * a + B1 * b + k * E)
        if rhs[1] and E:
            continue
        if rhs[0] > 0 and K <= 12 and (abs(y0) < 8) and (abs(y1) < 10):
            break
    return (
        f"{left_side(B, C)} = {terms([(rhs[0], 't'), (rhs[1], ''), (K, expo(k))])}{start(y0, y1)}",
        "y = " + terms([(al, "t"), (be, ""), (E, expo(k)), (A1, expo(a)), (B1, expo(b))]),
        93 if E else 87,
    )


def equation_zero_right(r):
    """Choose the roots and the full answer, then calculate b, c and the conditions."""
    if r.random() < 0.6:
        a, b = two_roots(r, -4, 4)
        A, B = (r.choice(SIZES), r.choice(SIZES))
        return (f"{left_side(*from_roots(a, b))} = 0{start(A + B, A * a + B * b)}", "y = " + terms([(A, expo(a)), (B, expo(b))]), 92)
    a = r.choice([-2, -1, 1, 2])
    w = r.choice([1, 2, 3])
    A, B = (r.choice([1, 2, 3]), r.choice(SIZES))
    return (
        f"{left_side(-2 * a, a * a + w * w)} = 0{start(A, A * a + B * w)}",
        f"y = {expo(a)}({terms([(A, 'cos ' + angle(w, 't')), (B, 'sin ' + angle(w, 't'))])})",
        88,
    )


def equation_exponential(r):
    """Choose the roots and the full answer, then calculate b, c, the right side and the conditions."""
    while 1:
        a, b = two_roots(r, -4, 4)
        B, C = from_roots(a, b)
        A1, B1 = (r.choice(SIZES), r.choice(SIZES))
        E = r.choice([-2, -1, 1, 2])
        if r.random() < 0.35:
            K = E * (b - a)
            y0, y1 = (A1 + B1, A1 * a + B1 * b + E)
            T = [(A1, expo(a)), (B1, expo(b)), (E, "t " + expo(b))]
            k = b
            par_ = 90
        else:
            k = r.choice([-3, -2, -1, 1, 2, 3])
            if k in (a, b):
                continue
            K = E * (k * k + B * k + C)
            y0, y1 = (A1 + B1 + E, A1 * a + B1 * b + k * E)
            T = [(E, expo(k)), (A1, expo(a)), (B1, expo(b))]
            par_ = 89
        if 0 < K <= 12 and abs(y0) < 7 and (abs(y1) < 10):
            return (f"{left_side(B, C)} = {terms([(K, expo(k))])}{start(y0, y1)}", "y = " + terms(sorted(T, key=lambda z: z[0] < 0)), par_)


def equation_first_order(r):
    """Choose a, the point and the value there."""
    a = r.choice([-4, -3, -2, 2, 3, 4, 6])
    k = r.choice([1, 3, 4, 5])
    p = r.choice(["π", "1", "2", "π/2"])
    return (f"{terms([(1, 'y′'), (-a, 'y')])} = 0,  y({p}) = {k}", f"y = {terms([(k, 'e^(' + minus(a) + '(t − ' + p + '))')])}", 91)


def simultaneous(r):
    """Choose x(t) and y(t) first, then calculate the right sides and the conditions."""
    while 1:
        a, b = (r.choice([-4, -3, -2, -1, 1, 2, 3, 4]), r.choice([-4, -3, -2, -1, 1, 2, 3, 4]))
        w = int(abs(a * b) ** 0.5 + 0.5)
        if w * w != abs(a * b) or w > 3:
            continue
        X, Y = ([], [])
        f = g = "0"
        x0 = y0 = 0
        v = r.choice("tec")
        c, d = (r.choice([-2, -1, 0, 1, 2]), r.choice([-2, -1, 0, 1, 2]))
        if (c, d) == (0, 0):
            continue
        if v == "t":
            j = r.choice([-1, 1])
            x0 += -j
            X += [(-j, "")]
            Y += [(b * j, "t")]
            f = terms([(a * b * j, "t")])
            if a * b * j < 0:
                continue
        elif v == "e":
            k = r.choice([-2, -1, 1, 2])
            m, n = (r.choice([-1, 1, 2]), r.choice([-1, 0, 1, 2]))
            if a * b > 0 and abs(k) == w:
                continue
            p, q = (k * m + a * n, k * n + b * m)
            f, g = (terms([(p, expo(k))]), terms([(q, expo(k))]))
            X += [(m, expo(k))]
            Y += [(n, expo(k))]
            x0 += m
            y0 += n
            if max(abs(p), abs(q)) > 6 or (p, q) == (0, 0):
                continue
        else:
            k = r.choice([1, 2, 3])
            m, n = (r.choice([-1, 1, 2]), r.choice([-1, 0, 1]))
            if a * b < 0 and k == w:
                continue
            p, q = (m * k + a * n, b * m - n * k)
            f, g = (terms([(p, "cos " + angle(k, "t"))]), terms([(q, "sin " + angle(k, "t"))]))
            X += [(m, "sin " + angle(k, "t"))]
            Y += [(n, "cos " + angle(k, "t"))]
            y0 += n
            if max(abs(p), abs(q)) > 6 or (p, q) == (0, 0):
                continue
        if a * b > 0:
            h = [(c, expo(w)), (d, expo(-w))]
            l = [(Fraction(-w * c, a), expo(w)), (Fraction(w * d, a), expo(-w))]
            x0 += c + d
            y0 += Fraction(w * (d - c), a)
        else:
            h = [(c, "cos " + angle(w, "t")), (d, "sin " + angle(w, "t"))]
            l = [(Fraction(-w * d, a), "cos " + angle(w, "t")), (Fraction(w * c, a), "sin " + angle(w, "t"))]
            x0 += c
            y0 += Fraction(-w * d, a)
        if any((Fraction(z[0]).denominator > 2 for z in l)) or Fraction(y0).denominator > 1:
            continue
        return (
            f"{terms([(1, 'x′'), (a, 'y')])} = {f},  {terms([(1, 'y′'), (b, 'x')])} = {g},  x(0) = {minus(x0)}, y(0) = {minus(y0)}",
            f"x = {terms(X + h)},  y = {terms(Y + l)}",
            {"t": 96, "e": 95, "c": 94}[v],
        )


def roots_real(r):
    """Choose two clean roots, then b and c come from them."""
    if r.random() < 0.5:
        p = r.choice([-5, -3, -1, 1, 3, 5])
        q = r.choice([-3, -2, -1, 1, 2, 3])
        return (f"{left_side(-(p + 2 * q), p * q, 2)} = 0", f"y = A{expo(Fraction(p, 2), 'x')} + B{expo(q, 'x')}", 97)
    a, b = two_roots(r, -5, 5)
    return (f"{left_side(*from_roots(a, b))} = 0", f"y = A{expo(a, 'x')} + B{expo(b, 'x')}", 97)


def roots_equal(r):
    """Choose one root r. Then b = −2r and c = r²."""
    a = r.choice([-6, -5, -4, -3, -2, -1, 1, 2, 4, 5, 6])
    return (f"{left_side(-2 * a, a * a)} = 0", f"y = (A + Bx){expo(a, 'x')}", 98)


def complex_part(a, w):
    """A cos and B sin, with the exponential in front."""
    return (f"{expo(a, 'x')}(" if a else "") + f"A cos {angle(w, 'x')} + B sin {angle(w, 'x')}" + (")" if a else "")


def roots_complex(r):
    """Choose the roots p ± qi. Then b = −2p and c = p² + q²."""
    a = r.choice([-3, -2, -1, 1, 2, 3])
    w = r.choice([1, 2, 3, 4])
    return (f"{left_side(-2 * a, a * a + w * w)} = 0", "y = " + complex_part(a, w), 99)


def complementary(r, kind=None):
    """Clean roots for the left side: b, c, the C.F. and the roots. d = different, e = equal, c = complex."""
    k = kind or r.choice(["d", "d", "e", "c"])
    if k == "d":
        a, b = two_roots(r, -4, 4)
        return (*from_roots(a, b), f"A{expo(a, 'x')} + B{expo(b, 'x')}", (a, b))
    if k == "e":
        a = r.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        return (-2 * a, a * a, f"{expo(a, 'x')}(A + Bx)", (a, a))
    a = r.choice([-2, -1, 1, 2])
    w = r.choice([1, 2, 3])
    return (-2 * a, a * a + w * w, complex_part(a, w), (None, None))


then = lambda s: " − " + s[1:] if s[0] == "−" else " + " + s


def right_side_constant(r):
    """Choose the roots and the particular answer k. The right side is c × k."""
    b, c, h, _ = complementary(r)
    k = r.choice([-3, -2, 2, 3, 4, 5])
    if c * k < 0:
        k = -k
    return (f"{left_side(b, c)} = {c * k}", "y = " + h + then(minus(k)), 100)


def right_side_exponential(r):
    """Choose the roots and the particular answer E e^(mx), then calculate the right side."""
    while 1:
        b, c, h, z = complementary(r, r.choice(["e", "e", "d"]))
        m = r.choice([-2, -1, 1, 2, 3, 4, 5])
        E = r.choice([1, 1, 2, 3])
        if m in z:
            continue
        K = E * (m * m + b * m + c)
        if 0 < K <= 50:
            return (f"{left_side(b, c)} = {terms([(K, expo(m, 'x'))])}", "y = " + h + then(terms([(E, expo(m, "x"))])), 104)


def right_side_power(r):
    """Choose the roots and the particular answer px + q, then calculate the right side."""
    b, c, h, _ = complementary(r, r.choice(["d", "c"]))
    al = r.choice([1, 2, 3])
    be = r.choice([-2, -1, 1, 2, 3])
    if c < 0:
        al = -al
    return (f"{left_side(b, c)} = {terms([(c * al, 'x'), (c * be + b * al, '')])}", "y = " + h + then(terms([(al, "x"), (be, "")])), 105)


def sine_answer(b, c, m):
    """cos and sin parts of the P.I. of sin mx, and the number on the right side that keeps them whole."""
    u, v = (c - m * m, b * m)
    g = gcd(u, v)
    return (-v // g, u // g, (u * u + v * v) // g)


def right_side_sine(r):
    """Choose the roots and clean numbers for cos and sin, then calculate the right side."""
    while 1:
        b, c, h, _ = complementary(r)
        m = r.choice([1, 2, 3])
        p, q, k = sine_answer(b, c, m)
        if k <= 65 and q:
            return (
                f"{left_side(b, c)} = {k} sin {angle(m, 'x')}",
                "y = " + h + then(terms([(p, "cos " + angle(m, "x")), (q, "sin " + angle(m, "x"))])),
                103,
            )


def operator_on_exponential(r):
    """Change the numbers in F(D), then put a in place of D."""
    b, c = (r.choice([-5, -4, -3, 3, 4, 5, 6]), r.choice([-6, -4, -2, 2, 4, 6, 8]))
    if r.random() < 0.5:
        return (f"({poly([1, b, c], 'D')}){{e^(ax)}}", f"e^(ax)({terms([(1, 'a²'), (b, 'a'), (c, '')])})", 107)
    while 1:
        m = r.choice([-3, -2, 2, 3, 4])
        v = m * m + b * m + c
        if v:
            return (f"({poly([1, b, c], 'D')}){{{expo(m, 'x')}}}", terms([(v, expo(m, "x"))]), 107)


def operator_on_product(r):
    """Change F(D) and V, then use D + a in place of D."""
    v = r.choice("abc")
    while v == "a":
        p, a = (r.choice([-5, -3, -2, 2, 3, 5, 6]), r.choice([-2, -1, 1, 2, 4]))
        if p + a:
            return (
                f"(D {('−' if p < 0 else '+')} {abs(p)}){{{expo(a, 'x')} x²}}",
                f"{expo(a, 'x')}({terms([(a + p, 'x²'), (2, 'x')])})",
                109,
            )
    while v == "b":
        b, c, a, k = (r.choice([-4, -3, -2, 2, 3, 4]), r.choice([-5, -3, -2, 2, 3, 5]), r.choice([-2, -1, 1, 2, 3]), r.choice([1, 2, 3]))
        u, w = (a * a + a * b + c - k * k, k * (2 * a + b))
        if u and w:
            return (
                f"({poly([1, b, c], 'D')}){{{expo(a, 'x')} sin {angle(k, 'x')}}}",
                f"{expo(a, 'x')}({terms([(u, 'sin ' + angle(k, 'x')), (w, 'cos ' + angle(k, 'x'))])})",
                110,
            )
    a = r.choice([-3, -2, -1, 1, 2, 3, 5])
    n = r.choice([1, 2, 3])
    return (
        f"1/({poly([1, -2 * a, a * a], 'D')}){{{expo(a, 'x')} {power(n, 'x')}}}",
        f"{expo(a, 'x')} {power(n + 2, 'x')}/{(n + 1) * (n + 2)}",
        111,
    )


def operator_on_sine(r):
    """Change the numbers, then put −a² in place of D²."""
    f = r.choice(["sin", "cos"])
    m = r.choice([1, 2, 3, 4, 5])
    k = r.choice([-6, -5, -4, -3, -2, 2, 3, 6, 7, 8])
    D = f"D² {('−' if k < 0 else '+')} {abs(k)}"
    e = k - m * m
    q = f"{f} {angle(m, 'x')}"
    if e == 0:
        return operator_on_sine(r)
    if r.random() < 0.5:
        return (f"({D}){{{q}}}", terms([(e, q)]), 112)
    return (f"1/({D}){{{q}}}", terms([(Fraction(1, e), q)]), 113)


def operator_equation_exponential(r):
    """Choose the roots and m so that F(m) is a small number."""
    while 1:
        b, c, h, z = complementary(r, r.choice(["d", "e"]))
        m = r.choice([-2, -1, 1, 2, 3, 4])
        if m in z:
            continue
        v = m * m + b * m + c
        if 1 < v <= 30:
            return (f"{left_side(b, c)} = {expo(m, 'x')}", f"y = {h} + {expo(m, 'x')}/{v}", 116)


def operator_equation_sine(r):
    """Choose the roots and m so that the bottom number stays small."""
    while 1:
        b, c, h, z = complementary(r, r.choice(["d", "d", "e"]))
        m = r.choice([1, 2, 3])
        p, q, k = sine_answer(b, c, m)
        if k <= 65 and q:
            i = ""
            g = terms([(p, "cos " + angle(m, "x")), (q, "sin " + angle(m, "x"))])
            i = "+"
            if g[0] == "−":
                g = terms([(-p, "cos " + angle(m, "x")), (-q, "sin " + angle(m, "x"))])
                i = "−"
            return (f"{left_side(b, c)} = sin {angle(m, 'x')}", f"y = {h} {i} ({g})/{k}", 118)


def sine_squared(r):
    """Change between sin² and cos², or change the angle."""
    f = r.choice(["sin", "cos"])
    a = r.choice([1, 2, 3, 4]) if f == "cos" else r.choice([2, 3, 4])
    return (
        f"∫ {f}²{('(' + angle(a, 'x') + ')' if a > 1 else 'x')} dx",
        f"x/2 {('−' if f == 'sin' else '+')} (sin {2 * a}x)/{4 * a} + C",
        119,
    )


RECIPES = {
    "y′ = f(x)": direct_integration,
    "y′ = f(x)·yⁿ": separable_powers,
    "f(x)/(a + y) · y′ = g(x)": separable_sine,
    "y′ = y² + a²": separable_tangent,
    "y′ = y(y + a)/(x(x + b))": separable_products,
    "M dx + N dy = 0": exact_equation,
    "cos x · y′ ± sin x · y = ±1": if_cosine,
    "a y′ + b y = f(x)": if_constant,
    "x y′ + a y = f(x)": if_x_times_y,
    "P(x) y′ + 2axy = x": if_two_a_x,
    "y′ + P(x)y = Q(x)yⁿ": bernoulli,
    "(px + q)/((x − a)(x − b))": fractions_two_factors,
    "N(x)/((x − a)²(x − b))": fractions_squared,
    "N(x)/((x² + bx + c)(x − a))": fractions_quadratic,
    "N(x)/(x² + a)²": fractions_quadratic_squared,
    "Top degree ≥ bottom degree": fractions_division,
    "N(x)/(x(x − a)³)": fractions_cubed,
    "Linearity: L{a f + b g}": linearity,
    "Shifting: L{e^(at) f(t)}": shifting,
    "Multiply by t: L{tⁿ f(t)}": multiply_by_t,
    "Divide by t: L{f(t)/t}": divide_by_t,
    "Integral: L{∫f}": integral_of_f,
    "Straight from the table": inverse_from_table,
    "N(s)/((s − a)(s − b)…), different factors": inverse_different_factors,
    "N(s)/(s − a)³": inverse_cubed,
    "F(s)/s, integral rule": inverse_integral_rule,
    "N(s)/((s − a)²(s − b)), squared factor": inverse_squared,
    "(ps + q)/(s² + bs + c), completing the square": inverse_completing_square,
    "N(s)/((s − a)(s² + b²))": inverse_with_quadratic,
    "2as/(s² + a²)²": inverse_multiply_by_t,
    "1/(s²(s² + a²))": convolution_s_squared,
    "1/(s(s + a))": convolution_one_s,
    "1/(s² + a²)²": convolution_two_quadratics,
    "y″ + by′ + cy = power of t (with or without e^(kt))": equation_power_of_t,
    "y″ + by′ + cy = 0": equation_zero_right,
    "y″ + by′ + cy = e^(kt)": equation_exponential,
    "y′ + ay = 0": equation_first_order,
    "x′ + ay = f(t),  y′ + bx = g(t)": simultaneous,
    "ay″ + by′ + cy = 0, two real roots": roots_real,
    "ay″ + by′ + cy = 0, equal roots": roots_equal,
    "ay″ + by′ + cy = 0, complex roots": roots_complex,
    "ay″ + by′ + cy = constant": right_side_constant,
    "ay″ + by′ + cy = k e^(mx)": right_side_exponential,
    "ay″ + by′ + cy = power of x": right_side_power,
    "ay″ + by′ + cy = k sin mx": right_side_sine,
    "F(D){e^(ax)}": operator_on_exponential,
    "F(D){e^(ax) V}": operator_on_product,
    "F(D²){sin ax or cos ax}": operator_on_sine,
    "ay″ + by′ + cy = e^(mx)": operator_equation_exponential,
    "ay″ + by′ + cy = sin mx": operator_equation_sine,
    "∫ sin² or cos²": sine_squared,
}


def nice(q):
    """Good enough to be shown as the example of its form."""
    left = q.split("=")[0]
    if " = 0,  " in q and "y″ − " in q and "y′" not in left.replace("y″", ""):
        return False
    return not ("y(0) = 0" in q and "y′(0) = 0" in q or "y″ − 4y" in q or "y″ − y " in q)
