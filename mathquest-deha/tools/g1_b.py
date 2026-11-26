"""Kelas 1 — Wilayah 3 (Gunung Penalaran) dan Wilayah 4 (Istana Cerita)."""
from g1_common import *

PAT = ['🍎', '🍌', '🍇', '🍊', '🍓', '🐱', '🐶', '🔴', '🔵', '🟡', '🟢', '⭐', '🌸', '❤️']


def region3():
    """Gunung Penalaran — pola gambar, pola bilangan, bilangan hilang, urutan, selisih, kesetaraan."""
    M = []
    T = 'penalaran'

    def add(title, desc, tpls):
        M.append(dict(title=title, desc=desc, grade=1, tpls=tpls))

    def pattern(unit, shown, hide=None):
        """unit: daftar emoji pola yang berulang. Tampilkan `shown` item lalu tanya berikutnya (atau item ke-hide)."""
        full = [unit[i % len(unit)] for i in range(shown + 1)]
        if hide is None:
            return full[:shown], full[shown]
        seq = full[:shown]; ans = seq[hide]; seq[hide] = '❓'
        return seq, ans

    def pat_next(units):
        def f():
            u = R.sample(PAT, units); pat = []
            kind = R.choice(['AB', 'AAB', 'ABB', 'ABC'] if units == 3 else ['AB'])
            m = {'AB': [0, 1], 'AAB': [0, 0, 1], 'ABB': [0, 1, 1], 'ABC': [0, 1, 2]}[kind]
            unit = [u[i] for i in m]
            shown = len(unit) * 2 + R.randint(0, 1)
            seq, ans = pattern(unit, shown)
            if len(unit) == 2 and not seq:
                raise RuntimeError
            return pk("Lanjutkan pola:\n" + ' '.join(seq) + ' ❓', ans, [x for x in u] + [x for x in PAT if x not in u][:1], "Lihat gambar yang berulang.", f"Berikutnya adalah {ans}.", T)
        return f

    def pat_missing():
        u = R.sample(PAT, 2); unit = [u[0], u[1]]
        seq, ans = pattern(unit, 6, hide=R.choice([2, 3, 4]))
        return pk("Isi yang kosong:\n" + ' '.join(seq), ans, u + [x for x in PAT if x not in u][:1], "Lihat gambar yang berulang.", f"Yang hilang adalah {ans}.", T)

    def pat_missing3():
        u = R.sample(PAT, 3)
        seq, ans = pattern(u, 7, hide=R.choice([3, 4, 5]))
        return pk("Isi yang kosong:\n" + ' '.join(seq), ans, u, "Lihat gambar yang berulang.", f"Yang hilang adalah {ans}.", T)

    def pat_color_shape():
        e = R.sample(['🔴', '🔵', '🟡', '🟢'], 2); big = R.choice([2, 3])
        unit = [e[0]] * big + [e[1]]
        seq, ans = pattern(unit, big * 2 + 2)
        return pk("Lanjutkan pola:\n" + ' '.join(seq) + ' ❓', ans, e + [x for x in ['🔴', '🔵', '🟡', '🟢'] if x not in e][:1], "Hitung berapa gambar yang sama berurutan.", f"Berikutnya adalah {ans}.", T)
    add("Pola Gambar (AB)", "Melanjutkan pola dua gambar.", [pat_next(2), pat_missing])
    add("Pola Gambar (ABC)", "Pola tiga gambar dan pola berulang.", [pat_next(3), pat_missing3, pat_color_shape])

    # 3 ---- pola naik
    def up():
        s = R.randint(1, 14)
        return ch(f"Lanjutkan: {s}, {s + 1}, {s + 2}, ❓", s + 3, "Angkanya naik satu-satu.", f"{s + 2} + 1 = {s + 3}.", T, cap=20)

    def up_miss():
        s = R.randint(1, 12); k = R.randint(1, 3); seq = [str(s + i) for i in range(5)]; ans = s + k; seq[k] = '❓'
        return ch("Isi yang kosong:\n" + ', '.join(seq), ans, "Angkanya naik satu-satu.", f"Yang hilang adalah {ans}.", T, cap=20)

    def up2():
        s = R.randint(1, 12)
        return ch(f"Angka berikutnya: {s}, {s + 1}, {s + 2}, {s + 3}, ❓", s + 4, "Naik satu-satu.", f"{s + 4}.", T, cap=20)
    add("Pola Bilangan Naik", "Pola bilangan yang bertambah satu.", [up, up_miss, up2])

    # 4 ---- pola turun
    def down():
        s = R.randint(6, 20)
        return ch(f"Lanjutkan: {s}, {s - 1}, {s - 2}, ❓", s - 3, "Angkanya turun satu-satu.", f"{s - 2} − 1 = {s - 3}.", T, cap=20)

    def down_miss():
        s = R.randint(8, 20); k = R.randint(1, 3); seq = [str(s - i) for i in range(5)]; ans = s - k; seq[k] = '❓'
        return ch("Isi yang kosong:\n" + ', '.join(seq), ans, "Angkanya turun satu-satu.", f"Yang hilang adalah {ans}.", T, cap=20)

    def count_back():
        s = R.randint(5, 10)
        return ch(f"Hitung mundur: {s}, {s - 1}, ❓", s - 2, "Angkanya turun satu-satu.", f"{s - 2}.", T, cap=20)
    add("Pola Bilangan Turun", "Pola bilangan yang berkurang satu.", [down, down_miss, count_back])

    # 5 ---- loncat
    def skip():
        d = R.choice([2, 5, 10]); s = d * R.randint(0, 2) if d != 10 else 0
        s = s if s > 0 else d
        seq = [s + d * i for i in range(3)]; ans = s + d * 3
        return ch(f"Hitung loncat {d}:\n{', '.join(map(str, seq))}, ❓", ans, f"Angkanya naik {d}-{d}.", f"{seq[-1]} + {d} = {ans}.", T, cap=60, extra=[ans + d, ans - d, ans + 1, ans - 1])

    def skip_miss():
        d = R.choice([2, 5, 10]); s = d; seq = [s + d * i for i in range(5)]; k = R.randint(1, 3); ans = seq[k]; seq[k] = '❓'
        return ch(f"Isi yang kosong (loncat {d}):\n{', '.join(map(str, seq))}", ans, f"Angkanya naik {d}-{d}.", f"Yang hilang adalah {ans}.", T, cap=60, extra=[ans + d, ans - d, ans + 1, ans - 1])

    def skip_sum():
        d = R.choice([2, 5]); n = R.randint(2, 5)
        return ch(f"{' + '.join([str(d)] * n)} = ...", d * n, f"Loncat {d}-{d} sebanyak {n} kali.", f"{d} dikali {n} = {d * n}.", T, cap=30, extra=[d * n + d, d * n - d])
    add("Hitung Loncat 2, 5, 10", "Menghitung loncat dua-dua, lima-lima, sepuluh-sepuluh.", [skip, skip_miss, skip_sum])

    # 6 ---- bilangan hilang
    def miss_a():
        a = R.randint(1, 12); b = R.randint(1, 20 - a)
        return ch(f"{a} + ❓ = {a + b}", b, f"{a + b} − {a}.", f"{a} + {b} = {a + b}.", T, cap=20)

    def miss_b():
        a = R.randint(1, 12); b = R.randint(1, 20 - a)
        return ch(f"❓ + {a} = {a + b}", b, f"{a + b} − {a}.", f"{b} + {a} = {a + b}.", T, cap=20)

    def miss_c():
        a = R.randint(5, 20); b = R.randint(1, a - 1)
        return ch(f"{a} − ❓ = {a - b}", b, f"{a} − {a - b}.", f"{a} − {b} = {a - b}.", T, cap=20)

    def miss_d():
        a = R.randint(5, 20); b = R.randint(1, a - 1)
        return ch(f"❓ − {b} = {a - b}", a, f"{a - b} + {b}.", f"{a} − {b} = {a - b}.", T, cap=20)
    add("Bilangan yang Hilang", "Mencari angka yang hilang pada penjumlahan dan pengurangan.", [miss_a, miss_b, miss_c, miss_d])

    # 7 ---- urutan & peringkat
    def rank():
        a, b, c = nm3(); k = R.choice(['depan', 'belakang', 'tengah', 'tinggi', 'pendek'])
        if k in ('depan', 'belakang', 'tengah'):
            s = f"{a} berdiri di depan {b}.\n{b} berdiri di depan {c}."
            q = {'depan': ('Siapa yang paling depan?', a), 'belakang': ('Siapa yang paling belakang?', c), 'tengah': ('Siapa yang berdiri di tengah?', b)}[k]
        else:
            s = f"{a} lebih tinggi dari {b}.\n{b} lebih tinggi dari {c}."
            q = {'tinggi': ('Siapa yang paling tinggi?', a), 'pendek': ('Siapa yang paling pendek?', c)}[k]
        return pk(f"{s}\n{q[0]}", q[1], [a, b, c], "Gambarkan urutannya di kepalamu.", f"Jawabannya {q[1]}.", T)

    def rank_behind():
        a, b, c = nm3()
        return pk(f"{b} berdiri di belakang {a}.\n{c} berdiri di belakang {b}.\nSiapa yang paling depan?", a, [a, b, c], "Yang berdiri di depan tidak punya orang di depannya.", f"Jawabannya {a}.", T)

    def race():
        a, b, c = nm3(); k = R.choice(['juara 1', 'terakhir'])
        s = f"{a} masuk garis finis sebelum {b}.\n{b} masuk garis finis sebelum {c}."
        return pk(f"{s}\nSiapa yang {'menjadi juara 1' if k == 'juara 1' else 'masuk finis paling akhir'}?", a if k == 'juara 1' else c, [a, b, c], "Yang masuk paling awal menjadi juara.", "Urutannya " + f"{a}, {b}, {c}.", T)
    add("Urutan & Peringkat", "Siapa paling depan, paling belakang, paling tinggi.", [rank, rank_behind, race])

    # 8 ---- selisih
    def diff_pic():
        (n1, e1), (n2, e2) = R.sample(COUNTABLE, 2); a = R.randint(3, 10); b = R.randint(1, a - 1)
        return ch(f"{row(e1, a)}\n{row(e2, b)}\n{n1.capitalize()} lebih banyak berapa dari {n2}?", a - b, "Kurangkan: banyak − sedikit.", f"{a} − {b} = {a - b}.", T, cap=10)

    def diff_story():
        n, m = nm2(); t, e = st(); a = R.randint(4, 12); b = R.randint(1, a - 1)
        return ch(f"{n} punya {a} {t}.\n{m} punya {b} {t}.\n{n} lebih banyak ... {t} dari {m}.", a - b, "Kurangkan: banyak − sedikit.", f"{a} − {b} = {a - b}.", T, cap=20)

    def need_equal():
        n, m = nm2(); t, e = st(); b = R.randint(1, 8); a = R.randint(b + 1, 12)
        return ch(f"{n} punya {a} {t}. {m} punya {b} {t}.\n{m} perlu tambah ... {t} supaya sama banyak.", a - b, "Berapa kurangnya?", f"{a} − {b} = {a - b}.", T, cap=20)

    def less_by():
        n, m = nm2(); t, e = st(); b = R.randint(5, 12); a = R.randint(1, b - 1)
        return ch(f"{n} punya {a} {t}. {m} punya {b} {t}.\n{n} lebih sedikit ... {t} dari {m}.", b - a, "Kurangkan: banyak − sedikit.", f"{b} − {a} = {b - a}.", T, cap=20)
    add("Lebih Banyak Berapa?", "Menghitung selisih dua kelompok.", [diff_pic, diff_story, need_equal, less_by])

    # 9 ---- seimbang
    def balance():
        t, e = R.choice(COUNTABLE); a = R.randint(3, 10); b = R.randint(1, a - 1)
        return ch(f"⚖️ Timbangan kiri: {row(e, a)}\nTimbangan kanan: {row(e, b)}\nAgar seimbang, kanan perlu tambah ... {t}.", a - b, "Berapa kurangnya di kanan?", f"{a} − {b} = {a - b}.", T, cap=10)

    def equal_expr():
        a = R.randint(1, 9); b = R.randint(1, 10 - a); c = R.randint(1, a + b - 1)
        return ch(f"{a} + {b} = {c} + ❓", a + b - c, "Kedua sisi harus sama.", f"{a} + {b} = {a + b}; {c} + {a + b - c} = {a + b}.", T, cap=20)

    def _same(a, b):
        s = a + b; x = R.randint(1, s - 1); ans = f"{x} + {s - x}"
        alt = []
        while len(alt) < 2:
            p = R.randint(1, s + 2); q = R.randint(1, s + 2)
            if p + q != s and f"{p} + {q}" not in alt:
                alt.append(f"{p} + {q}")
        return pk(f"Mana yang hasilnya sama dengan {a} + {b}?", ans, alt, f"Hitung {a} + {b} dulu.", f"{a} + {b} = {s} dan {ans} = {s}.", T)

    def same_value2():
        a = R.randint(2, 8); b = R.randint(1, 9 - a)
        return _same(a, b)

    def heavier():
        n, m, k = nm3(); a = R.randint(5, 15); b = R.randint(5, 15)
        if a == b:
            b += 1
        ans = n if a > b else m
        return pk(f"{n} punya {a} kelereng.\n{m} punya {b} kelereng.\nSiapa yang kelerengnya lebih banyak?", ans, [n, m, 'Sama banyak'], "Bandingkan kedua angka.", f"{max(a, b)} lebih besar dari {min(a, b)}.", T)
    add("Seimbang & Sama Nilai", "Timbangan dan penjumlahan yang hasilnya sama.", [balance, equal_expr, same_value2, heavier])

    # 10 --- penalaran campuran
    def legs():
        nm, e, k, w = R.choice([('ayam', '🐔', 2, 'kaki'), ('bebek', '🦆', 2, 'kaki'), ('sepeda', '🚲', 2, 'roda'), ('kucing', '🐱', 4, 'kaki'), ('mobil', '🚗', 4, 'roda')])
        n = R.randint(1, 5 if k == 2 else 2)
        return ch(f"1 {nm} {e} punya {k} {w}.\n{n} {nm} punya ... {w}.", k * n, f"Tambah {k} sebanyak {n} kali.", f"{' + '.join([str(k)] * n)} = {k * n}.", T, cap=20, extra=[k * n + k, k * n - k])

    def odd_even_next():
        s = R.randint(1, 5) * 2
        return ch(f"Lanjutkan: {s}, {s + 2}, {s + 4}, ❓", s + 6, "Naik dua-dua.", f"{s + 4} + 2 = {s + 6}.", T, cap=30, extra=[s + 5, s + 7, s + 4 + 1])

    def count_obj():
        a = R.randint(2, 6); b = R.randint(1, 5)
        return ch(f"Ada {a} 🚗 dan {b} 🚲.\nBerapa banyak kendaraan semuanya?", a + b, "Gabungkan semua kendaraan.", f"{a} + {b} = {a + b}.", T, cap=20)
    add("Penalaran Campuran", "Gabungan pola, urutan, dan kesetaraan.", [pat_missing, up_miss, skip, miss_a, rank, diff_story, legs, odd_even_next, count_obj])
    return M


# =====================================================================
def region4():
    """Istana Cerita — soal cerita penjumlahan & pengurangan sehari-hari."""
    M = []
    T = 'cerita'

    def add(title, desc, tpls):
        M.append(dict(title=title, desc=desc, grade=1, tpls=tpls))

    def join_story(maxv, lo=1):
        def f():
            n, m = nm2(); t, e = st(); a = R.randint(lo, maxv - 1); b = R.randint(1, maxv - a)
            s = R.choice([
                f"{n} punya {a} {t}. {m} memberi {b} {t} lagi.\nSekarang {n} punya ... {t}.",
                f"Ada {a} {t} di atas meja. Lalu datang {b} {t} lagi.\nSekarang ada ... {t}.",
                f"{n} membeli {a} {t} pagi hari dan {b} {t} sore hari.\n{n} membeli ... {t} semuanya.",
                f"{n} punya {a} {t} dan {m} punya {b} {t}.\nBerapa {t} mereka berdua?"])
            return ch(s, a + b, "Digabung berarti ditambah.", f"{a} + {b} = {a + b}.", T, cap=maxv + 1 if maxv < 20 else 20, p_input=.1 if maxv > 10 else 0)
        return f

    def take_story(maxv, lo=3):
        def f():
            n, m = nm2(); t, e = st(); a = R.randint(lo, maxv); b = R.randint(1, a - 1)
            s = R.choice([
                f"{n} punya {a} {t}. {b} {t} diberikan kepada {m}.\nSisa {t} {n} ada ... buah.",
                f"Ada {a} {t} di keranjang. {n} mengambil {b} {t}.\nSisa {t} di keranjang ... buah.",
                f"{n} punya {a} {t}. {b} {t} hilang.\nSekarang {n} punya ... {t}.",
                f"Di meja ada {a} {t}. {b} {t} jatuh.\nSisa {t} di meja ... buah."])
            return ch(s, a - b, "Diambil atau hilang berarti dikurangi.", f"{a} − {b} = {a - b}.", T, cap=maxv, p_input=.1 if maxv > 10 else 0)
        return f

    add("Cerita Gabung (sampai 10)", "Soal cerita penjumlahan dengan hasil sampai 10.", [join_story(10, 1)])
    add("Cerita Diambil (sampai 10)", "Soal cerita pengurangan dari bilangan sampai 10.", [take_story(10, 3)])
    add("Cerita Tambah (sampai 20)", "Soal cerita penjumlahan dengan hasil sampai 20.", [join_story(20, 5)])
    add("Cerita Kurang (sampai 20)", "Soal cerita pengurangan dari bilangan sampai 20.", [take_story(20, 8)])

    # 5 ---- cerita bergambar
    def pic_join():
        t, e = st(); a = R.randint(2, 7); b = R.randint(1, 10 - a); n = name()
        return ch(f"{n} punya:\n{row(e, a)}\nIa diberi lagi:\n{row(e, b)}\nSekarang ada ... {t}.", a + b, "Hitung semuanya.", f"{a} + {b} = {a + b}.", T, cap=10)

    def pic_take():
        t, e = st(); a = R.randint(4, 10); b = R.randint(1, a - 1); n = name()
        return ch(f"{n} punya:\n{row(e, a)}\n{b} {t} dimakan atau diberikan.\nSisanya ada ... {t}.", a - b, "Kurangi dari banyaknya semula.", f"{a} − {b} = {a - b}.", T, cap=10)

    def pic_two():
        (n1, e1), (n2, e2) = R.sample(COUNTABLE, 2); a = R.randint(1, 6); b = R.randint(1, 6)
        return ch(f"Di taman ada:\n{row(e1, a)}\n{row(e2, b)}\nBerapa banyak semuanya?", a + b, "Hitung semua gambar.", f"{a} + {b} = {a + b}.", T, cap=12)
    add("Cerita Bergambar", "Cerita dengan gambar yang dihitung bersama.", [pic_join, pic_take, pic_two])

    # 6 ---- berapa lagi
    def need_more():
        n = name(); t, e = st(); a = R.randint(2, 9); s = R.randint(a + 1, 12)
        return ch(f"{n} punya {a} {t}. {n} ingin punya {s} {t}.\n{n} perlu ... {t} lagi.", s - a, "Berapa lagi dari {0} agar menjadi {1}?".format(a, s), f"{a} + {s - a} = {s}.", T, cap=20)

    def given_how_many():
        n = name(); t, e = st(); a = R.randint(2, 9); s = R.randint(a + 1, 15)
        return ch(f"{n} punya {a} {t}. Setelah diberi Ibu, {t} {n} jadi {s}.\nIbu memberi ... {t}.", s - a, f"{s} − {a}.", f"{a} + {s - a} = {s}.", T, cap=20)

    def seats():
        s = R.randint(6, 12); a = R.randint(1, s - 1)
        return ch(f"Ada {s} kursi. {a} kursi sudah diduduki.\nSisa kursi kosong ... buah.", s - a, "Kursi kosong = semua − yang diduduki.", f"{s} − {a} = {s - a}.", T, cap=20)

    def total_known():
        n = name(); t, e = st(); b = R.randint(1, 8); s = R.randint(b + 2, 16)
        return ch(f"{n} punya beberapa {t}. Ia membeli {b} {t} lagi dan sekarang punya {s} {t}.\nAwalnya {n} punya ... {t}.", s - b, "Awalnya + beli = sekarang.", f"{s - b} + {b} = {s}.", T, cap=20)
    add("Cerita Berapa Lagi?", "Mencari bilangan yang belum diketahui dalam cerita.", [need_more, given_how_many, seats, total_known])

    # 7 ---- perbandingan
    def who_more():
        n, m = nm2(); t, e = st(); a, b = R.sample(range(2, 15), 2); who = R.choice(['banyak', 'sedikit'])
        ans = (n if a > b else m) if who == 'banyak' else (n if a < b else m)
        return pk(f"{n} punya {a} {t}. {m} punya {b} {t}.\nSiapa yang punya {t} lebih {who}?", ans, [n, m, 'Sama banyak'], "Bandingkan kedua banyaknya.", f"{a} dan {b}.", T)

    def how_many_more():
        n, m = nm2(); t, e = st(); b = R.randint(2, 8); a = R.randint(b + 1, 15)
        return ch(f"{n} punya {a} {t}. {m} punya {b} {t}.\n{n} lebih banyak ... {t} dari {m}.", a - b, "Kurangkan: banyak − sedikit.", f"{a} − {b} = {a - b}.", T, cap=20)

    def both():
        n, m = nm2(); t, e = st(); a = R.randint(2, 9); b = R.randint(2, 20 - a)
        return ch(f"{n} punya {a} {t}. {m} punya {b} {t}.\nJika digabung, ada ... {t}.", a + b, "Digabung berarti ditambah.", f"{a} + {b} = {a + b}.", T, cap=20)

    def age_older():
        n, m = nm2(); a = R.randint(5, 10); d = R.randint(1, 4)
        return ch(f"Umur {n} {a} tahun. {m} lebih muda {d} tahun dari {n}.\nUmur {m} ... tahun.", a - d, "Lebih muda berarti umurnya dikurangi.", f"{a} − {d} = {a - d}.", T, cap=20)
    add("Cerita Perbandingan", "Siapa yang lebih banyak dan selisihnya.", [who_more, how_many_more, both, age_older])

    # 8 ---- uang
    def rp(k):
        return f"Rp {k}.000"

    def money_opts(ans, cap=10):
        return [x for x in [ans - 1, ans + 1, ans - 2, ans + 2] if 1 <= x <= cap and x != ans]

    OBJ = [('permen', 'permen'), ('pensil', 'pensil'), ('buku tulis', 'buku tulis'), ('penghapus', 'penghapus'), ('es krim', 'es krim'), ('kue', 'kue')]

    def money_add():
        (o1, _), (o2, _) = R.sample(OBJ, 2); a = R.randint(1, 6); b = R.randint(1, 10 - a)
        return pk(f"{o1.capitalize()} harganya {rp(a)}.\n{o2.capitalize()} harganya {rp(b)}.\nJumlah harganya ...", rp(a + b), [rp(x) for x in money_opts(a + b)], "Tambahkan kedua harga.", f"{a} + {b} = {a + b}, jadi {rp(a + b)}.", T)

    def money_left():
        n = name(); o, _ = R.choice(OBJ); a = R.randint(4, 10); b = R.randint(1, a - 1)
        return pk(f"{n} punya uang {rp(a)}.\n{n} membeli {o} seharga {rp(b)}.\nSisa uang {n} ...", rp(a - b), [rp(x) for x in money_opts(a - b)], "Uang dikurangi harga barang.", f"{a} − {b} = {a - b}, jadi {rp(a - b)}.", T)

    def money_more():
        a, b = R.sample(range(1, 10), 2)
        return pk(f"Mana uang yang lebih banyak?", rp(max(a, b)), [rp(min(a, b)), 'Sama banyak'], "Bandingkan angkanya.", f"{rp(max(a, b))} lebih banyak.", T)

    def money_given():
        n = name(); a = R.randint(1, 5); b = R.randint(1, 10 - a)
        return pk(f"Ibu memberi {n} uang {rp(a)}.\nAyah memberi {rp(b)}.\nUang {n} sekarang ...", rp(a + b), [rp(x) for x in money_opts(a + b)], "Tambahkan pemberian Ibu dan Ayah.", f"{a} + {b} = {a + b}.", T)
    add("Cerita Uang", "Cerita belanja dengan uang rupiah sederhana.", [money_add, money_left, money_more, money_given])

    # 9 ---- tiga bilangan
    def three_add():
        n = name(); t, e = st(); a = R.randint(2, 8); b = R.randint(2, 8); c = R.randint(1, 20 - a - b) if a + b < 19 else 1
        return ch(f"Pagi hari {n} punya {a} {t}.\nSiang hari dapat {b} {t}.\nSore hari dapat {c} {t}.\nSemuanya ada ... {t}.", a + b + c, "Tambahkan dua dulu, lalu tambah lagi.", f"{a} + {b} = {a + b}; {a + b} + {c} = {a + b + c}.", T, cap=20)

    def add_then_take():
        n = name(); t, e = st(); a = R.randint(3, 10); b = R.randint(1, 8); c = R.randint(1, a + b - 1)
        return ch(f"{n} punya {a} {t}. Ia diberi {b} {t}.\nLalu ia memberikan {c} {t} kepada adik.\nSisa {t} {n} ... buah.", a + b - c, "Tambah dulu, lalu kurangi.", f"{a} + {b} = {a + b}; {a + b} − {c} = {a + b - c}.", T, cap=20)

    def take_then_add():
        n = name(); t, e = st(); a = R.randint(6, 14); b = R.randint(1, a - 1); c = R.randint(1, 6)
        return ch(f"Ada {a} {t} di rak. {n} mengambil {b} {t}.\nLalu ditambah {c} {t} lagi.\nSekarang ada ... {t} di rak.", a - b + c, "Kurangi dulu, lalu tambah.", f"{a} − {b} = {a - b}; {a - b} + {c} = {a - b + c}.", T, cap=20)

    def two_takes():
        n = name(); t, e = st(); a = R.randint(10, 20); b = R.randint(1, 5); c = R.randint(1, 5)
        return ch(f"{n} punya {a} {t}. Ia memberi {b} {t} kepada Ani dan {c} {t} kepada Rudi.\nSisa {t} {n} ... buah.", a - b - c, "Kurangi dua kali.", f"{a} − {b} = {a - b}; {a - b} − {c} = {a - b - c}.", T, cap=20)
    add("Cerita Tiga Bilangan", "Cerita dengan dua langkah hitung.", [three_add, add_then_take, take_then_add, two_takes])

    # 10 --- campuran
    add("Cerita Campuran", "Petualangan soal cerita terakhir!", [join_story(20, 3), take_story(20, 6), pic_join, pic_take, need_more, how_many_more, money_add, money_left, three_add, add_then_take, age_older])
    return M
