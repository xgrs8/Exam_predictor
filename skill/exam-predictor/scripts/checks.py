"""Machine checks: is the printed answer right for the printed question?

    auto(q, a)       reads both texts back into maths and tests them. True, False, or None = 'I can't read this kind'
    run(text)        works out the 'check' of a question in course.json, a line of Python with sympy, for example
                         same("sin(x)**2", "(1 - cos(2*x))/2")          two things are equal
                         ode("y1 + 2*y - x", "x/2 - 1/4 + C*exp(-2*x)") y solves the equation; y1 = y′, y2 = y″
                         near(12/4, 3)                                  a number is right

All tests are numerical: both sides are worked out at a few odd points. That is quick, and a wrong answer can't pass by luck.
"""
import re

import numpy as np
import sympy as sp

from plain import CannotRead, conditions, is_condition, value

x, y, t, s, u = sp.symbols("x y t s u")
y1, y2, D = sp.symbols("y1 y2 D")
POINTS = (0.63, 1.17, 1.46)
FIXED = {"A": 0.37, "B": -0.61, "C": 0.43, "K": -0.29, "a": 1.3, "b": 0.9, "k": 0.71, "n": 2.0}


def _numbers(expression, point):
    """A different value for every letter, so that two letters are never mixed up."""
    out = {}
    for z in expression.free_symbols:
        name = str(z)
        out[z] = FIXED.get(name, 2.2 + point if name == "y" else point + 0.013 * (sum(map(ord, name)) % 17) * (name not in ("x", "t")))
    return out


def zero(expression):
    """Is this always 0?"""
    e = sp.sympify(expression)
    if e == 0:
        return True
    letters = sorted(e.free_symbols, key=str)
    f = sp.lambdify(letters, e, "numpy")
    for p in POINTS:
        at = _numbers(e, p)
        result = abs(complex(f(*[complex(at[z]) for z in letters])))
        size = sum(abs(complex(sp.N(part.subs(at)))) for part in (e.args if e.is_Add else [e]))
        if not result < 1e-8 * (1 + size):
            return False
    return True


def same(a, b):
    return zero(sp.sympify(a) - sp.sympify(b))


def near(a, b, off=1e-6):
    return abs(complex(sp.N(sp.sympify(a) - sp.sympify(b)))) <= off * (1 + abs(complex(sp.N(sp.sympify(b)))))


def _starts_right(answers, variable, given):
    for name, order, point, number in given:
        got = answers[name].diff(variable, order).subs(variable, value(point)) if order else answers[name].subs(variable, value(point))
        if not near(got, value(number), 1e-9):
            return False
    return True


def ode(equation, solution, *given, variable=x):
    """equation = 0 with y, y1 = y′ and y2 = y″. given: (order, point, number)."""
    e, f = sp.sympify(equation), sp.sympify(solution)
    ok = zero(e.subs({y2: f.diff(variable, 2), y1: f.diff(variable), y: f}, simultaneous=True))
    return ok and all(near(f.diff(variable, k).subs(variable, sp.sympify(p)) if k else f.subs(variable, sp.sympify(p)), v, 1e-9) for k, p, v in given)


NODES, WEIGHTS = np.polynomial.laguerre.laggauss(90)


def laplace(f, F):
    """L{f(t)} = F(s), worked out as an integral."""
    f, F = sp.sympify(f), sp.sympify(F)
    extra = {z: _numbers(f + F, 0.4)[z] for z in (f.free_symbols | F.free_symbols) - {t, s}}
    g, h = sp.lambdify(t, f.subs(extra), "numpy"), sp.lambdify(s, F.subs(extra), "numpy")
    for at in (21.0, 27.0):
        got = (WEIGHTS * (g(NODES / at) * np.ones_like(NODES))).sum() / at
        if not abs(got - h(at)) < 1e-9 * (1 + abs(h(at))):
            return False
    return True


def _operator(text):
    """D² + 3D + 2   →   what it does to a function of x"""
    c = sp.Poly(value(text), D).all_coeffs()[::-1]
    return lambda f: sum(k * (f.diff(x, i) if i else f) for i, k in enumerate(c))


def auto(q, a):
    """Reads the question and the answer and tests them against each other."""
    try:
        return _auto(q, a)
    except (CannotRead, KeyError, TypeError, ValueError, AttributeError, NotImplementedError, IndexError, sp.PolynomialError):
        return None


def _auto(q, a):
    q = re.sub(r" by (?:the )?[a-z ]+$", "", q)
    q = re.sub(r"^(?:Find|Evaluate|Simplify|Calculate|Solve) ", "", q)
    m = re.fullmatch(r"L\{(.+)\}", q)
    if m:                                                                        # Laplace transform
        inside = re.fullmatch(r"∫₀ᵗ (.+) du", m[1])
        return laplace(sp.integrate(value(inside[1]), (u, 0, t)) if inside else value(m[1]), value(a))
    m = re.fullmatch(r"L⁻¹\{(.+)\}", q)
    if m:                                                                        # inverse Laplace transform
        return laplace(value(a), value(m[1]))
    m = re.fullmatch(r"(1/)?\((.+)\)\{(.+)\}", q)
    if m:                                                                        # D-operator
        f, g = value(m[3].replace("ax", "a x")), value(a.replace("ax", "a x"))
        return zero(_operator(m[2])(g) - f) if m[1] else zero(_operator(m[2])(f) - g)
    m = re.fullmatch(r"∫ (.+) dx", q)
    if m:                                                                        # integral
        return zero(value(a).diff(x) - value(m[1]))
    m = re.fullmatch(r"\((.+)\)dx \+ (?:\((.+)\)|(.+)) ?dy = 0", q)
    if m:                                                                        # exact equation, answer F(x, y) = C
        F = value(a.split(" = ")[0])
        return zero(F.diff(x) - value(m[1])) and zero(F.diff(y) - value((m[2] or m[3]).strip()))
    m = re.fullmatch(r"(?:Prove|Show) that (.+?) = (.+)", q)
    if m:                                                                        # a rule: test it with numbers for its letters
        if re.search(r"[fgFGV]\(|\bV\b", q):
            return None                                                          # a rule about any function f(t): only a person can read it
        inside = re.fullmatch(r"L\{(.+)\}", m[1])
        return laplace(value(inside[1]), value(m[2])) if inside else zero(value(m[1]) - value(m[2]))
    parts = q.split(",  ")
    given = [c for p in parts if is_condition(p) for c in conditions(p)]
    equations = [p for p in parts if not is_condition(p)]
    if any("′" in p or "″" in p for p in equations):
        return _system(equations, a, given) if len(equations) > 1 else _equation(equations[0], a, given)
    if len(equations) == 1 and " = " not in q:
        return zero(value(q) - value(a))
    return None


def _system(equations, a, given):
    """Two or more equations with unknown functions of t."""
    answers = {p.split(" = ")[0]: value(p.split(" = ")[1]) for p in a.split(",  ")}
    put = {sp.Symbol(f + d): g.diff(t, k) if k else g for f, g in answers.items() for k, d in enumerate(("", "1", "2"))}
    for e in equations:
        left, right = e.split(" = ")
        if not zero((value(left) - value(right)).subs(put, simultaneous=True)):
            return False
    return len(given) >= len(answers) and _starts_right(answers, t, given)


def _equation(text, a, given):
    """One differential equation for y(x) or y(t)."""
    left, right = text.split(" = ")
    e, order = value(left) - value(right), 2 if "y″" in text else 1
    if " = " not in a:
        return None
    a_left, a_right = a.split(" = ")
    f = value(a_right)
    v = t if t in (e.free_symbols | f.free_symbols) else x
    free = [z for z in map(sp.Symbol, "ABC") if z in f.free_symbols]
    if a_left == "y":
        ok = zero(e.subs({y2: f.diff(v, 2), y1: f.diff(v), y: f}, simultaneous=True))
        ok = ok and len(free) + len(given) == order and _starts_right({"y": f}, v, given)
        if len(free) == 2:                                                       # the two parts must be really different
            ok = ok and not zero(f.diff(free[0]) * f.diff(free[1]).diff(v) - f.diff(free[1]) * f.diff(free[0]).diff(v))
        return ok
    if len(free) != 1 or given:                                                  # an answer like y² = Cx³ − 4x²
        return None
    h = (value(a_left) - f.subs(free[0], 0)) / f.diff(free[0])
    slope = sp.solve(e, y1)[0]
    return zero(h.diff(x) + h.diff(y) * slope)


SPACE = {k: getattr(sp, k) for k in ("exp sin cos tan sinh cosh tanh log sqrt cbrt pi atan asin acos sec Rational Matrix diff integrate expand simplify "
                                     "limit oo I factorial binomial Sum Abs re im det").split() if hasattr(sp, k)}
SPACE.update({c: sp.Symbol(c) for c in "abcdfghjklmnopqruvwzABCDFGHJKLMPQRTUVWXYZ"})           # every other letter is just a letter
SPACE.update(x=x, y=y, t=t, s=s, u=u, y1=y1, y2=y2, D=D, np=np, sp=sp, value=value, zero=zero, same=same, near=near, ode=ode, laplace=laplace, auto=auto)


def run(line):
    """Works out one 'check' line. It must be True."""
    return bool(eval(line, dict(SPACE)))
