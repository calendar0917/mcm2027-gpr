# -*- coding: utf-8 -*-
"""Convert the small LaTeX subset used in content.py into Unicode text, so that the same
strings can be rendered by python-docx and by the matplotlib typesetter."""
import re

SYM = {
    r'\pm': '±', r'\times': '×', r'\cdot': '·', r'\approx': '≈', r'\neq': '≠',
    r'\le': '≤', r'\ge': '≥', r'\infty': '∞', r'\leftrightarrow': '↔',
    r'\Gamma': 'Γ', r'\alpha': 'α', r'\beta': 'β', r'\gamma': 'γ', r'\delta': 'δ',
    r'\epsilon': 'ε', r'\varepsilon': 'ε', r'\theta': 'θ', r'\lambda': 'λ',
    r'\mu': 'µ', r'\pi': 'π', r'\rho': 'ρ', r'\sigma': 'σ', r'\tau': 'τ',
    r'\phi': 'φ', r'\varphi': 'φ', r'\omega': 'ω', r'\Delta': 'Δ', r'\Sigma': 'Σ',
    r'\Omega': 'Ω', r'\sum': 'Σ', r'\int': '∫', r'\partial': '∂', r'\in': '∈',
    r'\setminus': '∖', r'\ldots': '…', r'\dots': '…', r'\quad': '  ', r'\qquad': '    ',
    r'\,': ' ', r'\;': ' ', r'\!': '', r'\\': ' ', r'\left': '', r'\right': '',
    r'\exp': 'exp', r'\log': 'log', r'\max': 'max', r'\min': 'min', r'\mathrm': '',
    r'\mathcal': '', r'\tilde': '', r'\hat': '',
}
SUP_SRC = '0123456789+-()nl'
SUP = str.maketrans(SUP_SRC, '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿˡ')
SUB_SRC = '0123456789+-aeijklmnoprstuvxy'
SUB = str.maketrans(SUB_SRC, '₀₁₂₃₄₅₆₇₈₉₊₋ₐₑᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓᵧ')


def _brace(s, i):
    """Return (content, next index) for a {...} group starting at s[i] == '{'."""
    if i >= len(s) or s[i] != '{':
        return (s[i] if i < len(s) else ''), i + 1
    depth, j = 0, i
    while j < len(s):
        if s[j] == '{':
            depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def demath(text):
    s = text
    for _ in range(8):
        m = re.search(r'\\frac\{', s)
        if not m:
            break
        i = m.start()
        a, j = _brace(s, i + 5)
        b, k = _brace(s, j)
        num = a if re.fullmatch(r'[0-9A-Za-z]+', a) else '(' + a + ')'
        den = b if re.fullmatch(r'[0-9A-Za-z]+', b) else '(' + b + ')'
        s = s[:i] + num + '/' + den + s[k:]
    for _ in range(8):
        m = re.search(r'\\sqrt', s)
        if not m:
            break
        i = m.start()
        a, j = _brace(s, i + 5)
        s = s[:i] + '√' + a + s[j:]
    for _ in range(8):
        s2 = re.sub(r'\\(?:mathcal|mathrm|text|mathit|operatorname)\s*\{([^{}]*)\}', r'\1', s)
        if s2 == s:
            break
        s = s2
    s = s.replace(r'\{', '{').replace(r'\}', '}')

    def _resub(t):
        return re.sub(r'\\([a-zA-Z]+)', lambda mm: SYM.get(mm.group(0), mm.group(0)[1:]), t)

    def _script(s, ch, table, src):
        keys = set(src)
        out, i = [], 0
        while i < len(s):
            if s[i] == ch:
                if i + 1 < len(s) and s[i + 1] == '{':
                    a, j = _brace(s, i + 1)
                else:
                    a, j = s[i + 1:i + 2], i + 2
                a = _resub(a)
                if a and re.fullmatch(r'[A-Za-z0-9]{1,3}', a) and all(c in keys for c in a):
                    out.append(a.translate(table))
                else:
                    out.append(('^(' if ch == '^' else '(') + a + ')')
                i = j
            else:
                out.append(s[i])
                i += 1
        return ''.join(out)

    s = _script(s, '^', SUP, SUP_SRC)
    s = _script(s, '_', SUB, SUB_SRC)
    s = s.replace('\\ ', ' ').replace('\\,', ' ')
    for k, v in sorted(SYM.items(), key=lambda kv: -len(kv[0])):
        s = s.replace(k, v)
    s = s.replace('$', '')
    s = re.sub(r'\s{2,}', ' ', s)
    return s


if __name__ == '__main__':
    for t in [r'$g(y) = ((y^2+\tau_0^2)/(y_0^2+\tau_0^2))^{\alpha/2}$',
              r'$\Gamma = |\sum_k z_k| / \sum_k |z_k|$', r'$10^4$', r'$\epsilon_r = 4$',
              r'$0.47 \pm 0.06$ m', r'$\mathcal{K} = \{0,\ldots,64\}\setminus\{27\}$',
              r'$20\log_{10}(\Gamma \cdot 63)$', r'$1.1\times 10^4$']:
        print(t, '->', demath(t))
