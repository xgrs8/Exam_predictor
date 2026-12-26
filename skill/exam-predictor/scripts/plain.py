"""Plain maths, as it is typed in course.json and in the Excel files:   y″ + 3y′ + 2y = e^(2x),  y(0) = 1

    value(text)      reads it into sympy, so that the computer can check it
    latex(text)      writes it as LaTeX, for the PDFs and the 3D graph
    question(text)   the same for a whole question, with its conditions, 'Prove that ...' or 'by convolution'

How to type:  powers x² x⁻¹ e^(2x) yⁿ,  roots √2 √(x + 1) ∛x,  fractions 3s/(s² + 5s + 6),  primes y′ y″,  minus − (not -),
functions sin 2x  cos²x  tan⁻¹(s/3)  ln x,  letters π α ω,  numbers below V₁,  small fractions ½ ⅓ ¼.  Conditions stand after a comma and two spaces.
"""
import re

import sympy as sp

SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ", "0123456789-n")
LOWER = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
GREEK = dict(zip("αβγδεζηθκλμνξπρστφχψωΓΔΘΛΣΦΨΩ", (
    "alpha beta gamma delta varepsilon zeta eta theta kappa lambda mu nu xi pi rho sigma tau varphi chi psi omega "
    "Gamma Delta Theta Lambda Sigma Phi Psi Omega").split()))
FUNCTIONS = ("sinh", "cosh", "tanh", "sin", "cos", "tan", "sec", "csc", "cot", "ln", "log")
SYMPY = {f: getattr(sp, f) for f in FUNCTIONS if f != "ln"} | {"ln": sp.log}
PARTS = {"½": (1, 2), "⅓": (1, 3), "⅔": (2, 3), "¼": (1, 4), "¾": (3, 4), "⅕": (1, 5), "⅙": (1, 6), "⅛": (1, 8)}
LETTER = "a-zA-Z" + "".join(GREEK)
TOKEN = re.compile(rf"\s*(?:(\d+(?:\.\d+)?)|({'|'.join(FUNCTIONS)}|√|∛|[{''.join(PARTS)}]|[{LETTER}][₀-₉]*[′″]?)|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ]+)|([ᵗˣ])|(.))")


class CannotRead(Exception):
    """The text is not plain maths that this reader knows. Give the question its own 'tex' or 'check'."""


def tokens(text):
    if re.search(r"[a-zA-Z]{4}", re.sub("|".join(FUNCTIONS), "", text)):
        raise CannotRead(f"{text}   (words, not maths)")
    out = []
    for m in TOKEN.finditer(text.strip()):
        number, word, power, small, other = m.groups()
        out.append(("number", number) if number else ("word", word) if word else ("power", power.translate(SUPER)) if power
                   else ("small", {"ᵗ": "t", "ˣ": "x"}[small]) if small else ("sign", other))
    return out


class Reader:
    """Goes through the tokens from left to right. value() and latex() share it."""

    def __init__(self, text):
        self.text, self.list, self.at = text, tokens(text), 0

    def look(self):
        return self.list[self.at] if self.at < len(self.list) else ("end", None)

    def take(self):
        self.at += 1
        if self.at > len(self.list):
            raise CannotRead(self.text)
        return self.list[self.at - 1]

    def starts(self):
        return self.look()[0] in ("number", "word") or self.look() in (("sign", "("), ("sign", "["))

    def argument(self):
        """Is the next token still inside sin 2x, cos √3t, ln x?"""
        kind, z = self.look()
        return kind == "number" or kind == "word" and (z in ("√", "π") or len(z.rstrip("₀₁₂₃₄₅₆₇₈₉")) == 1 and z not in FUNCTIONS)

    def ends(self):
        """sin at: the letter a is only a number in front, so t still belongs to it. sin x ends after x."""
        kind, z = self.look()
        return kind == "word" and z not in ("√", "π") and z[0] not in "abkmnpwωαβλ"

    def end(self):
        if self.at != len(self.list):
            raise CannotRead(f"{self.text}   (stopped at {self.list[self.at][1]!r})")


# ------------------------------------------------------------------ text to sympy
def symbol(name):
    """y is y, y′ is y1, y″ is y2, V₁ is V_1."""
    base = name.rstrip("′″")
    low = base[1:].translate(LOWER)
    return sp.Symbol(base[0] + (f"_{low}" if low else "") + {"": "", "′": "1", "″": "2"}[name[len(base):]])


def value(text):
    r = Reader(text)
    v = _sum(r)
    r.end()
    return v


def _sum(r):
    sign = -1 if r.look() == ("sign", "−") else 1
    if sign < 0:
        r.take()
    v = sign * _product(r)
    while r.look() in (("sign", "+"), ("sign", "−")):
        v = v + _product(r) if r.take()[1] == "+" else v - _product(r)
    return v


def _product(r):
    v = _power(r)
    while True:
        if r.look() in (("sign", "·"), ("sign", "×")):
            r.take()
            v *= _power(r)
        elif r.look() == ("sign", "/"):
            r.take()
            v /= _power(r)
        elif r.starts():
            v *= _power(r)
        else:
            return v


def _power(r):
    v = _atom(r)
    while r.look()[0] == "power" or r.look() == ("sign", "^"):
        kind, z = r.take()
        v = v ** (_atom(r) if kind == "sign" else sp.Integer(z) if z.lstrip("-").isdigit() else sp.Symbol(z))
    return v


def _atom(r):
    kind, z = r.take()
    if kind == "number":
        return sp.Rational(z)
    if z in ("(", "["):
        v = _sum(r)
        if r.take()[1] not in (")", "]"):
            raise CannotRead(r.text)
        return v
    if z == "−":
        return -_power(r)
    if z in ("√", "∛"):
        v = _atom(r)
        return sp.sqrt(v) if z == "√" else sp.cbrt(v)
    if z in PARTS:
        return sp.Rational(*PARTS[z])
    if z == "π":
        return sp.pi
    if z in FUNCTIONS:
        power = int(r.take()[1]) if r.look()[0] == "power" else 1
        if r.look() == ("sign", "("):
            v = _atom(r)
        else:
            v, some = sp.Integer(1), False
            while r.argument():
                last = r.ends()
                v, some = v * _power(r), True
                if last:
                    break
            if not some:
                raise CannotRead(r.text)
        if power == -1:
            return {"sin": sp.asin, "cos": sp.acos, "tan": sp.atan}[z](v)
        return SYMPY[z](v) ** power
    if z == "e" and r.look()[0] == "small":
        return sp.exp(sp.Symbol(r.take()[1]))
    if z == "e" and r.look() == ("sign", "^"):
        r.take()
        return sp.exp(_atom(r))
    if kind == "word":
        return symbol(z)
    raise CannotRead(r.text)


# ------------------------------------------------------------------ text to LaTeX
NAMES = r"\\(sin|cos|tan|sec|csc|cot|ln|log|sinh|cosh|tanh)"


def latex(text, dydx=False):
    """dydx: write dy/dx in place of y′."""
    return " = ".join(_latex_side(side, dydx) for side in text.split(" = "))


def _latex_side(text, dydx):
    r = Reader(text)
    s = _tex_sum(r, dydx)
    r.end()
    return s


def _tex_sum(r, d):
    out = ""
    if r.look() == ("sign", "−"):
        r.take()
        out = "-"
    out += _tex_product(r, d)
    while r.look() in (("sign", "+"), ("sign", "−")):
        out += (" + " if r.take()[1] == "+" else " - ") + _tex_product(r, d)
    return out


def _simple_fraction(s):
    return re.fullmatch(r"\\frac\{[^{}]*(\\sqrt\{?\d\}?)?[^{}]*\}\{[^{}]*(\\sqrt\{?\d\}?)?[^{}]*\}", s) and not re.search(
        r"[a-z+\-]", re.sub(r"\\(frac|sqrt)", "", s))


def _show(factor):
    kind, s = factor
    if kind != "bracket" or _simple_fraction(s):
        return s
    return rf"\left({s}\right)" if "\\frac" in s else f"({s})"


def _join(factors):
    """Puts factors next to each other. (sin x) y gets brackets, so that nobody reads it as sin(xy)."""
    out = ""
    for i, (dot, f) in enumerate(factors):
        s = _show(f)
        if i + 1 < len(factors) and f[0] == "function" and not re.match(NAMES, _show(factors[i + 1][1])):
            s = f"({s})"
        if out:
            before = factors[i - 1][1]
            if dot:
                out += dot
            elif re.match(NAMES, s) or before[0] == "function" or re.search(NAMES, _show(before)) or "fraction" in (before[0], f[0]):
                out += r"\,"
            elif re.match(r"[a-zA-Z\\]", s):
                out += " "
        out += s
    return out


def _tex_product(r, d):
    factors, start = [("", _tex_power(r, d))], 0                    # start: where the part after the last dot begins
    while True:
        if r.look() in (("sign", "·"), ("sign", "×")):
            dot = r"\," if r.take()[1] == "·" else r" \times "
            start = len(factors)
            factors.append((dot, _tex_power(r, d)))
        elif r.look() == ("sign", "/"):
            r.take()
            below = _tex_power(r, d)
            above = factors[start:]
            top = above[0][1][1] if len(above) == 1 else _join([("", above[0][1])] + above[1:])
            factors[start:] = [(above[0][0], ("fraction", rf"\frac{{{top}}}{{{below[1]}}}"))]
        elif r.starts():
            factors.append(("", _tex_power(r, d)))
        else:
            return _join(factors) if len(factors) > 1 else _show(factors[0][1])


def _tex_power(r, d):
    v = _tex_atom(r, d)
    while r.look()[0] == "power" or r.look() == ("sign", "^"):
        kind, z = r.take()
        v = ("atom", _show(v) + "^{" + (z if kind == "power" else _tex_atom(r, d)[1]) + "}")
    return v


def _tex_letter(z, dydx):
    base = z.rstrip("′″")
    primes = {"": 0, "′": 1, "″": 2}[z[len(base):]]
    s = "\\" + GREEK[base[0]] if base[0] in GREEK else base[0]
    if len(base) > 1:
        s += "_{" + base[1:].translate(LOWER) + "}"
    if primes and dydx and base == "y":
        return r"\frac{dy}{dx}" if primes == 1 else r"\frac{d^2y}{dx^2}"
    return s + "'" * primes


def _tex_atom(r, d):
    kind, z = r.take()
    if kind == "number":
        return "atom", z
    if z in ("(", "["):
        v = _tex_sum(r, d)
        if r.take()[1] not in (")", "]"):
            raise CannotRead(r.text)
        if z == "[":
            return "atom", rf"\left[{v}\right]"
        return ("fraction" if re.fullmatch(r"\\frac\{[^{}]*\}\{[^{}]*\}", v) else "bracket"), v
    if z == "−":
        return "atom", "-" + _show(_tex_power(r, d))
    if z in ("√", "∛"):
        return "atom", (r"\sqrt{" if z == "√" else r"\sqrt[3]{") + _tex_atom(r, d)[1] + "}"
    if z in PARTS:
        return "atom", r"\frac{%d}{%d}" % PARTS[z]
    if z in FUNCTIONS:
        s = "\\" + z
        if r.look()[0] == "power":
            s += "^{" + r.take()[1] + "}"
        if r.look() == ("sign", "("):
            return "atom", s + _show(_tex_atom(r, d))
        inside = ""
        while r.argument():
            last = r.ends()
            inside += _show(_tex_power(r, d))
            if last:
                break
        return "function", f"{s} {inside}"
    if z == "e" and r.look()[0] == "small":
        return "atom", "e^{" + r.take()[1] + "}"
    if z == "e" and r.look() == ("sign", "^"):
        r.take()
        up = re.sub(r"\\frac\{((?:[^{}]|\{[^{}]*\})*)\}\{([^{}]*)\}", r"\1/\2", _tex_atom(r, d)[1])     # small fractions in a power are hard to read
        return "atom", "e^{" + up + "}"
    if z == "π":
        return "atom", r"\pi"
    if kind == "word":
        return "atom", _tex_letter(z, d)
    raise CannotRead(r.text)


# ------------------------------------------------------------------ whole questions
CONDITION = re.compile(rf"([{LETTER}])(′*″*)\(([^)]+)\) = (−?[\d./π]+)")


def conditions(text):
    """y(0) = 1, y′(0) = −1   →   [('y', 0, '0', '1'), ('y', 1, '0', '−1')].   at (0, 1) means y(0) = 1."""
    text = re.sub(r"^at \(([^,]+), ([^)]+)\)$", r"y(\1) = \2", text)
    return [(f, d.count("′") + 2 * d.count("″"), p, v) for f, d, p, v in CONDITION.findall(text)]


def conditions_latex(text, gap=r"\;"):
    out = []
    for f, d, p, v in conditions(text):
        v = v.replace("−", "-").replace("π", r"\pi")
        if "/" in v:
            a, b = v.split("/")
            v = ("-" if a[0] == "-" else "") + rf"\frac{{{a.lstrip('-')}}}{{{b}}}"
        out.append(f"{f}{chr(39) * d}({p.replace('π', chr(92) + 'pi').replace('−', '-')}) = {v}")
    return f"{gap} ".join(z + ("," if k < len(out) - 1 else "") for k, z in enumerate(out))


def is_condition(part):
    return re.match(rf"[{LETTER}][′″]*\([^)]*\) = |at \(", part) is not None


def equation(q):
    """The question without its conditions."""
    return ",  ".join(p for p in q.split(",  ") if not is_condition(p))


def is_sentence(q):
    """Words, not maths: 'Explain why the diode gets hot'."""
    q = re.sub(r"^(?:Prove|Show) that |^(?:Find|Evaluate|Simplify|Calculate|Solve) (?!the )| by (?:the )?[a-z ]+$", "", re.sub(r"\$[^$]*\$", "", q))
    return re.search(r"[A-Za-z]{4}", re.sub("|".join(FUNCTIONS), "", q)) is not None


def question(q, dydx=False, gap=r"\;", inner=r"\;"):
    """LaTeX of a whole question. gap: the space before the conditions, inner: the space between them."""
    by = ""
    m = re.fullmatch(r"(.+?) (by (?:the )?[a-z ]+)", q)
    if m:
        q, by = m[1], rf"\;\text{{{m[2]}}}"
    m = re.fullmatch(r"(?:Prove|Show) that (.+)", q)
    if m:
        return " = ".join(_operator(side, dydx) for side in m[1].split(" = "))
    q = re.sub(r"^(?:Find|Evaluate|Simplify|Calculate) ", "", q)
    m = re.fullmatch(r"\((.+)\)dx \+ (?:\((.+)\)|(.+)) ?dy = 0", q)                              # M dx + N dy = 0
    if m:
        n = latex((m[2] or m[3]).strip(), dydx)
        return f"({latex(m[1], dydx)})" + r"\,dx + " + (f"({n})" if m[2] else n) + r"\,dy = 0"
    parts = q.split(",  ")
    out = [conditions_latex(p, inner) if is_condition(p) else " = ".join(_operator(side, dydx) for side in p.split(" = ")) for p in parts]
    return f"{',' if gap[1] == ';' else ', '}{gap} ".join(out) + by


def _operator(side, dydx=False):
    """L{...}, L⁻¹{...}, (D² + 3){...} and plain maths."""
    m = re.fullmatch(r"L(⁻¹)?\{(.+)\}", side)
    if m:
        return r"\mathcal{L}" + ("^{-1}" if m[1] else "") + rf"\left\{{{_integral(m[2], dydx)}\right\}}"
    m = re.fullmatch(r"(1/)?(\(.+\))\{(.+)\}", side)
    if m:
        front = rf"\frac{{1}}{{{latex(m[2][1:-1], dydx)}}}" if m[1] else latex(m[2], dydx)
        return front + rf"\left\{{{latex(m[3], dydx)}\right\}}"
    return _integral(side, dydx)


def _integral(side, dydx=False):
    """∫₀ᵗ sin 2u du,  ∫ sin²x dx"""
    m = re.fullmatch(r"∫(?:([₀-₉])([ᵗˣ⁰¹²³⁴⁵⁶⁷⁸⁹]+))? ?(.+?)(?: d([a-zθ]))?", side)
    if not m:
        return latex(side, dydx)
    low, high = (m[1] or "").translate(LOWER), (m[2] or "").replace("ᵗ", "t").replace("ˣ", "x").translate(SUPER)
    return r"\int" + (f"_{{{low}}}^{{{high}}}" if low else "") + " " + latex(m[3], dydx) + (rf"\,d{m[4]}" if m[4] else "")
