"""Helpers that write clean plain maths. Recipes use them to print a question and its answer.

    terms([(2, "x"), (-1, "y"), (3, "")])      2x − y + 3
    terms([(1, None, "s²"), (2, None, "s")])   1/s² + 2/s
    poly([1, -5, 6], "s")                      s² − 5s + 6
    expo(-2)  expo(1, "x")                     e^(−2t)   eˣ
    factor("s", 3, 2)                          (s − 3)²
    over("3s", "s² + 4")                       3s/(s² + 4)
"""
from fractions import Fraction

RAISED = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def raised(n):
    """The small number of a power. Power 1 is not written."""
    return "" if n == 1 else str(n).translate(RAISED)


def minus(n):
    """A number with a real minus sign."""
    return str(n).replace("-", "−")


def terms(parts):
    """A sum. Each part is (number, letters) or (number, None, what stands under the fraction line). Zeros are left out."""
    out = ""
    for part in parts:
        c = Fraction(part[0])
        if c == 0:
            continue
        size, body = abs(c), part[1]
        if body is None:
            text = f"{size.numerator}/{part[2]}" if size.denominator == 1 else f"{size.numerator}/({size.denominator}{part[2]})"
        elif body == "":
            text = str(size)
        else:
            number = "" if size == 1 else str(size) if size.denominator == 1 else f"({size})"
            text = number + (" " if number and body[:2] in ("ln", "si", "co", "ta") else "") + body
        if out:
            out += (" − " if c < 0 else " + ") + text
        else:
            out = ("−" if c < 0 else "") + text
    return out or "0"


def power(n, letter):
    return "" if n == 0 else letter + raised(n)


def expo(k, letter="t"):
    """e to the power k times the letter."""
    k = Fraction(k)
    if k == 0:
        return ""
    if k == 1:
        return "e" + {"t": "ᵗ", "x": "ˣ"}[letter]
    size = abs(k)
    inside = ("" if size.numerator == 1 else str(size.numerator)) + letter + ("" if size.denominator == 1 else f"/{size.denominator}")
    return f"e^({'−' if k < 0 else ''}{inside})"


def angle(w, letter):
    return ("" if w == 1 else str(w)) + letter


def poly(numbers, letter):
    """A polynomial, highest power first."""
    return terms([(a, power(len(numbers) - 1 - i, letter)) for i, a in enumerate(numbers)])


def factor(letter, root, n=1):
    """(x − root) to the power n."""
    return power(n, letter) if root == 0 else f"({letter} {'−' if root > 0 else '+'} {abs(root)}){raised(n)}"


def bracket(text):
    return f"({text})" if " " in text else text


def over(top, bottom, several=False):
    """A fraction in one line. several: the bottom is a product and needs brackets."""
    return bracket(top) + "/" + (f"({bottom})" if several or (" " in bottom and not bottom.startswith("(")) else bottom)


def left_side(b, c, a=1):
    """a y″ + b y′ + c y"""
    return terms([(a, "y″"), (b, "y′"), (c, "y")])


def start(*numbers):
    """,  y(0) = 1, y′(0) = −2"""
    return ",  " + ", ".join(f"y{'′' * i}(0) = {minus(v)}" for i, v in enumerate(numbers))


def inverse(text):
    return "L⁻¹{" + text + "}"


# ---------------------------------------------------------------- lists of numbers as polynomials
def times(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def plus(*all_):
    n = max(map(len, all_))
    out = [0] * n
    for p in all_:
        for i, a in enumerate(reversed(p)):
            out[n - 1 - i] += a
    while len(out) > 1 and out[0] == 0:
        out = out[1:]
    return out


def scaled(k, p):
    return [k * a for a in p]


def two_roots(r, low=-4, high=4, zero=False):
    """Two different whole numbers. zero: one of them may be 0."""
    while True:
        a, b = r.randint(low, high), r.randint(low, high)
        if a != b and (zero or a * b):
            return a, b


def from_roots(a, b):
    """b and c of  m² + bm + c = (m − a)(m − b)"""
    return -(a + b), a * b
