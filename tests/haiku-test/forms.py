# This work was done by Ridha. It is under the MIT License, for all use cases.
"""Gives a written question its subject and its form number (1 to 62). 0 means: not one of our forms.

It looks only at the text of the question and at the method that the agent named. It never sees which agent or which team wrote it.
"""

import re
from fractions import Fraction

SUPR = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ", "0123456789-n")


def clean(q):
    q = q.replace("eᵗ", "e^(t)").replace("eˣ", "e^(x)")
    q = re.sub(r"e\^([tx])(?![\w(])", r"e^(\1)", q)
    q = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ]+", lambda m: "^" + m[0].translate(SUPR), q)
    return re.sub(r"\s+", "", q).rstrip(".").replace("*", "").replace("·", "")


SUBJECT = {}
for a, b, n in (
    (1, 1, "Direct integration"),
    (2, 5, "Separable"),
    (6, 6, "Exact"),
    (7, 10, "Integrating factor (IF)"),
    (11, 11, "Bernoulli"),
    (12, 17, "Partial fractions"),
    (18, 24, "Definition (proofs)"),
    (25, 33, "Properties"),
    (34, 41, "Inverse Laplace"),
    (42, 44, "Convolution"),
    (45, 48, "Solving D.E.s by Laplace"),
    (49, 49, "Simultaneous D.E.s"),
    (50, 52, "Homogeneous"),
    (53, 56, "Undetermined coefficients"),
    (57, 61, "D-operator"),
    (62, 62, "Basic integration"),
):
    for i in range(a, b + 1):
        SUBJECT[i] = n


def num(z):
    z = z.replace("−", "-").replace("+", "")
    return {"": 1, "-": -1}.get(z) if z in ("", "-") else float(Fraction(z))


def quad(p, v):  # a v^2 + b v + c
    m = re.fullmatch(rf"([+−]?[\d/]*){v}\^2(?:([+−][\d/]*){v})?([+−][\d/]+)?", p)
    return None if not m else (num(m[1]), num(m[2]) if m[2] else 0, num(m[3]) if m[3] else 0)


def form_of(q, m):
    n = clean(q)
    M = m.lower().replace(" ", "")
    if n.startswith("Prove"):
        T = [
            ("{1}", 18),
            ("{t}=", 19),
            ("{e^(at)}", 20),
            ("{e^(−at)}", 20),
            ("{sinat}", 21),
            ("{cosat}", 22),
            ("{sinhat}", 23),
            ("{coshat}", 24),
            ("bg(t)", 26),
            ("{e^(at)f(t)}", 28),
            ("{t^nf(t)}", 30),
            ("{tf(t)}", 30),
            ("{f(t)/t}", 32),
        ]
        for k, f in T:
            if k in n:
                return SUBJECT[f], f
        return ("Properties" if any(z in n for z in ("f′", "tsin", "e^(at)cos", "te^")) else "Definition (proofs)"), 0
    if n.startswith("Write") or (re.match(r"\(.+\)/\(", n) and "y′" not in n):
        d = n.split(")/(")[-1].split("/(")[-1]
        if re.search(r"\)\^2\(|x\^2\(x[−+]\d", n):
            return "Partial fractions", 13
        if re.search(r"/\(\(?x[−+]\d\)?\(x|/\(x\^2[+−]\d*x[+−]\d+\)", n):
            return "Partial fractions", 12
        return "Partial fractions", 0
    if n.startswith("L^-1{"):
        body = re.match(r"L\^-1\{(.+?)\}(?:by|$)", n)[1]
        den = body.split("/", 1)[1]
        den = (
            den[1:-1]
            if den.startswith("(") and den.endswith(")") and not re.match(r"\([^()]*\)\(", den) and not re.fullmatch(r"\([^()]*\)", den)
            else den
        )
        top = body.split("/", 1)[0]
        cv = "convolution" in n or ("convolution" in M and "integralrule" not in M)
        if re.fullmatch(r"\([^()]*\)", den):
            den = den[1:-1]
        s2 = re.fullmatch(r"s\^2\(s\^2\+\d+\)|\(s\^2\+\d+\)s\^2", den)
        s1 = re.fullmatch(r"s\(s[+−]\d+\)", den)
        sq = re.fullmatch(r"\(s\^2\+\d+\)\^2", den)
        if cv:
            f = 42 if s2 else 43 if s1 else 44 if sq and "s" not in top else 0
            return "Convolution", f
        if "integralrule" in n or "integralrule" in M or "integrationrule" in M or "divisionbys" in M:
            return "Inverse Laplace", 37
        if sq:
            return "Inverse Laplace", 41 if "s" in top else 0
        if s2:
            return "Inverse Laplace", 0
        q2 = quad(den, "s")
        if q2:
            a, b, c = q2
            if b == 0:
                return "Inverse Laplace", 34
            return "Inverse Laplace", 39 if b * b - 4 * a * c < 0 else 35
        if re.fullmatch(r"\(s[+−]\d+\)\^3", den):
            return "Inverse Laplace", 36
        if re.fullmatch(r"\(s[+−]\d+\)\^2\(s[+−]\d+\)|\(s[+−]\d+\)\(s[+−]\d+\)\^2|s\^2\(s[+−]\d+\)", den):
            return "Inverse Laplace", 38
        if re.fullmatch(r"\(s[+−]\d+\)\(s[+−]\d+\)|s\(s[+−]\d+\)", den):
            return "Inverse Laplace", 35
        if re.fullmatch(r"\(s[+−]\d+\)\(s\^2\+\d+\)|\(s\^2\+\d+\)\(s[+−]\d+\)|s\(s\^2\+\d+\)", den):
            return "Inverse Laplace", 40
        return "Inverse Laplace", 0
    if n.startswith("L{") or n.startswith("FindL{"):
        b = n[n.index("{") + 1 : n.rindex("}")]
        if "∫" in b:
            return "Properties", 33
        if b.endswith("/t"):
            return "Properties", 31
        if "e^(" in b:
            return "Properties", 27
        if re.match(r"t(\^\d)?(sin|cos)", b):
            return "Properties", 29
        if re.fullmatch(r"t\^?\d?", b):
            return "Properties", 0
        raise ValueError(n)
    if "{" in n and "D" in n:
        b = n[n.index("{") + 1 : n.rindex("}")]
        return "D-operator", 57 if re.fullmatch(r"e\^\([^)]*\)", b) else 58 if "e^(" in b else 59
    if "dx+" in n:
        return "Exact", 6
    if "x′" in n or "z′" in n:
        p = n.split(",")[:2]
        ok = all(re.fullmatch(r"[xyz]′[+−]\d*[xyz]=.*", z) for z in p)
        return "Simultaneous D.E.s", 49 if ok else 0
    ic = "(0)=" in n or "(1)=" in n or "(π)=" in n
    L = n.split(",y(")[0].split(",solved")[0].split(",solve")[0]
    l, r = L.split("=", 1)
    if "y″" in l or l.startswith("(D^2"):
        lap = "laplace" in M
        Dop = (
            l.startswith("(D") or "d-operator" in M and "undetermined" not in M or ("d-operator" in M and "undetermined" in M and l.startswith("(D"))
        )
        und = "undetermined" in M
        if l.startswith("(D"):
            c = quad(re.match(r"\((D\^2[^)]*)\)y", l)[1], "D")
        else:
            m0 = re.fullmatch(r"(\d*)y″(?:([+−]\d*)y′)?([+−]\d*)y", l)
            c = (num(m0[1]), num(m0[2]) if m0[2] else 0, num(m0[3]))
        d = c[1] ** 2 - 4 * c[0] * c[2]
        kind = (
            "0"
            if r == "0"
            else (
                "const"
                if re.fullmatch(r"\d+", r)
                else (
                    "poly"
                    if not re.search(r"e\^|sin|cos", r)
                    else (
                        "mix"
                        if re.search(r"e\^\([^)]*\)[a-z(]|[xt]\^?\d?e\^", r)
                        else "polyexp" if "e^" in r and re.search(r"\dt\+", r) else "exp" if "e^" in r else "trig"
                    )
                )
            )
        )
        if lap or (ic and not (und or Dop or "homogeneous" in M)):
            return "Solving D.E.s by Laplace", {"0": 46, "poly": 45, "polyexp": 45, "exp": 47}.get(kind, 0)
        if kind == "0":
            return "Homogeneous", 50 if d > 0 else 51 if d == 0 else 52
        if Dop:
            return "D-operator", {"exp": 60, "trig": 61}.get(kind, 0)
        return "Undetermined coefficients", {"const": 53, "exp": 54, "poly": 55, "trig": 56}.get(kind, 0)
    # first order
    n1 = L.replace("dy/dx", "y′")
    l, r = n1.split("=", 1)
    if "laplace" in M:
        return "Solving D.E.s by Laplace", 48 if r == "0" else 0
    if r == "0" and re.fullmatch(r"y′[+−]\d+y", l):
        return "Solving D.E.s by Laplace", 48
    if l == "y′" and "y" not in r:
        return "Direct integration", 1
    if re.search(r"^(\d?y′|x?y′)[+−].*y$|^y′[+−].*y/x$", l) or l in ("y′+ycotx",) or re.search(r"y′[+−]2xy$|y′[+−]sinxy$", l):
        if re.search(r"y\^(-?\d)", r):
            return "Bernoulli", 11
        if l.startswith("cosx"):
            return "Integrating factor (IF)", 7 if r in ("1", "−1") else 0
        if "2xy" in l:
            return "Integrating factor (IF)", 10 if r == "x" else 0
        if l.startswith("xy′") or "/x" in l:
            return "Integrating factor (IF)", 9
        if re.fullmatch(r"\d?y′[+−]\d*y", l):
            return "Integrating factor (IF)", 8
        return "Integrating factor (IF)", 0
    if re.search(r"/\(\d\+y\)y′|y′/\(y\+\d\)", l) or (l == "y′" and re.fullmatch(r"\(y\+1\)sinx|x(\^2)?\((1\+y|y[+−]\d)\)", r)):
        return "Separable", 3
    if l == "y′":
        if re.fullmatch(r"y\^2\+\d", r):
            return "Separable", 4
        if re.fullmatch(r"y\(y\+\d\)/\(x\(x\+\d\)\)", r):
            return "Separable", 5
        if re.fullmatch(r"\d?x(\^\d)?y(\^\d)?|\d?x(\^\d)?/y(\^\d)?|x\^2/\(y\(1\+x\^3\)\)|\(2x\+1\)/\(3y\^2\)|ycosx", r):
            return "Separable", 2
        return "Separable", 0
    if l in ("(x+1)y′", "(1+x)y′", "(1+x^2)y′", "3y^2y′"):
        return "Separable", 2
    if l in ("e^yy′", "(1−y)y′", "x/(y+2)y′"):
        return "Separable", 0
    raise ValueError((q, m, l, r))


def parts(q):
    if q.startswith("(a)"):
        x = re.split(r"\s+\(b\) ", q[4:], maxsplit=1)
        p = [z.strip() for z in x]
        return [z for z in p if not z.startswith("State")]
    if "  and  " in q:
        return [z.strip() for z in q.split("  and  ")]
    return [q]
