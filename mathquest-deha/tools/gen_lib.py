"""Pustaka kecil pembuat soal MathQuest Deha (semua jawaban dihitung oleh kode)."""
import random
from fractions import Fraction
from math import gcd

R = random.Random(20261116)          # tetap -> hasil seed selalu sama

NAMES = ['Budi', 'Sari', 'Dina', 'Andi', 'Rina', 'Tono', 'Maya', 'Doni', 'Putri', 'Fajar',
         'Lina', 'Raka', 'Nia', 'Bayu', 'Citra', 'Eko', 'Wati', 'Joko', 'Siti', 'Agus']
THINGS = [('apel', '🍎'), ('jeruk', '🍊'), ('permen', '🍬'), ('kelereng', '🔵'), ('buku', '📚'),
          ('pensil', '✏️'), ('kue', '🧁'), ('stiker', '⭐'), ('balon', '🎈'), ('mangga', '🥭'),
          ('telur', '🥚'), ('bunga', '🌸')]


def name():
    return R.choice(NAMES)


def two_names():
    a, b = R.sample(NAMES, 2)
    return a, b


def thing():
    return R.choice(THINGS)


def idn(n):
    """Format bilangan bulat gaya Indonesia: 1.250"""
    n = int(n)
    s = f"{abs(n):,}".replace(",", ".")
    return ("-" if n < 0 else "") + s


def dec(x, places=4):
    """Desimal dengan koma: 0,5"""
    s = f"{round(float(x), places):.{places}f}".rstrip('0').rstrip('.')
    if s in ('', '-0'):
        s = '0'
    return s.replace('.', ',')


def fr(f):
    f = Fraction(f)
    return f"{f.numerator}/{f.denominator}" if f.denominator != 1 else str(f.numerator)


def mixed(f):
    f = Fraction(f)
    w, r = divmod(f.numerator, f.denominator)
    if r == 0:
        return str(w)
    return f"{w} {r}/{f.denominator}" if w else f"{r}/{f.denominator}"


def rhu(x, base):
    """Pembulatan matematika (setengah ke atas) ke kelipatan `base`."""
    return int((x + base // 2) // base * base)


def mk(prompt, answer, options=None, hint='', expl='', topic='hitung', grade=1):
    answer = str(answer)
    if options is not None:
        options = [str(o) for o in options]
        if answer not in options:
            options.append(answer)
        options = list(dict.fromkeys(options))
        assert len(options) >= 2, (prompt, options)
        R.shuffle(options)
    return dict(prompt=prompt, answer=answer, options=options, hint=hint, expl=expl,
                topic=topic, grade=grade)


def near(ans, wrongs, fmt, lo, k=3):
    if isinstance(ans, int):
        extra = [ans + 1, ans - 1, ans + 2, ans - 2, ans + 10, ans - 10, ans + 5, ans - 5,
                 ans + 3, ans - 3, ans + 100, ans - 100, ans * 2]
    else:
        extra = [ans + 0.1, ans - 0.1, ans + 1, ans - 1, ans * 10, ans / 10, ans + 0.5,
                 ans - 0.5, ans + 0.01, ans - 0.01, ans * 2]
    R.shuffle(extra)
    out, seen = [], {fmt(ans)}
    for c in list(wrongs) + extra:
        if lo is not None and c < lo:
            continue
        f = fmt(c)
        if f in seen:
            continue
        seen.add(f)
        out.append(f)
        if len(out) == k:
            break
    return out


def num(prompt, ans, wrongs=(), hint='', expl='', topic='hitung', grade=1, p_input=0.0,
        fmt=None, lo=0):
    """Soal berjawaban angka: pilihan ganda, atau isian dengan peluang p_input."""
    if fmt is None:
        fmt = idn if isinstance(ans, int) else dec
    if R.random() < p_input:
        return mk(prompt, fmt(ans), None, hint, expl, topic, grade)
    return mk(prompt, fmt(ans), [fmt(ans)] + near(ans, wrongs, fmt, lo), hint, expl, topic, grade)


def choice(prompt, ans, others, hint='', expl='', topic='hitung', grade=1):
    others = [o for o in dict.fromkeys(others) if str(o) != str(ans)]
    R.shuffle(others)
    return mk(prompt, ans, [ans] + others[:3], hint, expl, topic, grade)


def build(templates, n, label=''):
    out, seen = [], set()
    for _ in range(600):
        q = R.choice(templates)()
        if q['prompt'] in seen:
            continue
        seen.add(q['prompt'])
        out.append(q)
        if len(out) == n:
            return out
    raise RuntimeError(f'tidak cukup variasi soal: {label} ({len(out)}/{n})')


def validate(q, label=''):
    assert q['prompt'].strip() and q['answer'].strip(), label
    if q['options'] is not None:
        assert q['answer'] in q['options'], (label, q)
        assert 2 <= len(q['options']) <= 5, (label, q)
        assert len(set(q['options'])) == len(q['options']), (label, q)
