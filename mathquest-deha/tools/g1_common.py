"""Pembantu khusus soal Kelas 1: bilangan kecil, 3 pilihan jawaban, banyak gambar emoji."""
from gen_lib import R, mk, name, two_names, thing, build, validate

NAMES = ['Budi', 'Sari', 'Dina', 'Andi', 'Rina', 'Tono', 'Maya', 'Doni', 'Putri', 'Fajar',
         'Lina', 'Raka', 'Nia', 'Bayu', 'Citra', 'Eko', 'Wati', 'Joko', 'Siti', 'Agus']

FRUITS = [('apel', '🍎'), ('jeruk', '🍊'), ('pisang', '🍌'), ('anggur', '🍇'), ('stroberi', '🍓'), ('semangka', '🍉')]
ANIMALS = [('kucing', '🐱'), ('anjing', '🐶'), ('kelinci', '🐰'), ('ayam', '🐔'), ('bebek', '🦆'),
           ('ikan', '🐟'), ('burung', '🐦'), ('kupu-kupu', '🦋'), ('sapi', '🐮'), ('kuda', '🐴')]
VEHICLES = [('mobil', '🚗'), ('sepeda', '🚲'), ('bus', '🚌'), ('kereta', '🚂'), ('pesawat', '✈️'), ('kapal', '🚢')]
CLOTHES = [('baju', '👕'), ('celana', '👖'), ('topi', '🧢'), ('sepatu', '👟'), ('kaus kaki', '🧦'), ('jaket', '🧥')]
PLANTS = [('bunga', '🌸'), ('pohon', '🌳'), ('kaktus', '🌵'), ('jamur', '🍄'), ('daun', '🍃')]
CATS = {'hewan': ANIMALS, 'buah': FRUITS, 'kendaraan': VEHICLES, 'pakaian': CLOTHES, 'tumbuhan': PLANTS}
COUNTABLE = FRUITS + ANIMALS[:6] + [('bintang', '⭐'), ('balon', '🎈'), ('bunga', '🌸'), ('kue', '🧁'), ('buku', '📚'), ('pensil', '✏️')]
STORY_THINGS = [('apel', '🍎'), ('jeruk', '🍊'), ('permen', '🍬'), ('kelereng', '🔵'), ('buku', '📚'),
                ('pensil', '✏️'), ('kue', '🧁'), ('stiker', '⭐'), ('balon', '🎈'), ('mangga', '🥭'), ('bunga', '🌸'), ('topi', '🧢')]

NUM_WORDS = {0: 'nol', 1: 'satu', 2: 'dua', 3: 'tiga', 4: 'empat', 5: 'lima', 6: 'enam', 7: 'tujuh', 8: 'delapan',
             9: 'sembilan', 10: 'sepuluh', 11: 'sebelas', 12: 'dua belas', 13: 'tiga belas', 14: 'empat belas',
             15: 'lima belas', 16: 'enam belas', 17: 'tujuh belas', 18: 'delapan belas', 19: 'sembilan belas',
             20: 'dua puluh'}


def nm2():
    return R.sample(NAMES, 2)


def nm3():
    return R.sample(NAMES, 3)


def st():
    return R.choice(STORY_THINGS)


def row(e, n):
    """n gambar emoji; lebih dari 10 dipecah dua baris agar mudah dihitung."""
    if n <= 10:
        return ' '.join([e] * n)
    return ' '.join([e] * 10) + '\n' + ' '.join([e] * (n - 10))


def wrongs_near(ans, cap, extra=()):
    c = list(extra) + [ans - 1, ans + 1, ans - 2, ans + 2, ans + 3, ans - 3]
    out = []
    for x in c:
        if 0 <= x <= cap and x != ans and x not in out:
            out.append(x)
    return out


def ch(prompt, ans, hint='', expl='', topic='hitung', cap=20, extra=(), p_input=0.0, mix=True):
    """Soal berjawaban bilangan kecil: 3 pilihan dekat jawaban (atau isian dgn peluang p_input)."""
    if R.random() < p_input:
        return mk(prompt, str(ans), None, hint, expl, topic, 1)
    w = wrongs_near(ans, cap, extra)
    if mix:                       # pengecoh dekat jawaban lebih diutamakan, tapi diacak
        near = [x for x in w if abs(x - ans) <= 2]
        far = [x for x in w if abs(x - ans) > 2]
        R.shuffle(near)
        w = near + far
    w = w[:2]
    assert len(w) == 2, (prompt, ans)
    return mk(prompt, str(ans), [str(ans)] + [str(x) for x in w], hint, expl, topic, 1)


def pk(prompt, ans, others, hint='', expl='', topic='hitung', n_opts=3):
    """Pilih satu dari beberapa teks/emoji. n_opts total pilihan (2–4)."""
    others = [o for o in dict.fromkeys(others) if str(o) != str(ans)]
    R.shuffle(others)
    return mk(prompt, str(ans), [str(ans)] + [str(o) for o in others[:n_opts - 1]], hint, expl, topic, 1)


def ref(a, b):
    """Pilihan tetap 2: Benar / Salah, dsb."""
    return [a, b]
