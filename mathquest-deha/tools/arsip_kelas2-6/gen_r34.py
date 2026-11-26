"""Wilayah 3 (Gunung Pecahan) dan 4 (Kota Pengukuran)."""
from fractions import Fraction
from math import gcd
from gen_lib import *


def fs(n, d):
    return f"{n}/{d}"


def fchoice(prompt, ans, wrongs, hint, expl, grade, p_input=0.0, topic='pecahan'):
    """ans/wrongs: Fraction. Ditampilkan sebagai bentuk paling sederhana."""
    ans = Fraction(ans)
    a = fr(ans)
    if R.random() < p_input and ans < 1:
        return mk(prompt + "\n(tulis dalam bentuk a/b, paling sederhana)", a, None, hint, expl, topic, grade)
    ws = []
    pads = list(wrongs) + [Fraction(ans.numerator + 1, ans.denominator), Fraction(ans.numerator, ans.denominator + 1),
                           Fraction(ans.numerator + 2, ans.denominator), Fraction(ans.numerator, ans.denominator + 2),
                           Fraction(ans.denominator, ans.numerator) if ans.numerator else Fraction(1, 3)]
    for w in pads:
        w = Fraction(w)
        if w != ans and fr(w) not in ws and w > 0:
            ws.append(fr(w))
    return mk(prompt, a, [a] + ws[:3], hint, expl, topic, grade)


def region3():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))

    # 1 Mengenal pecahan
    def part():
        d = R.choice([3, 4, 5, 6, 8, 10]); n = R.randint(1, d - 1)
        while 2 * n == d:
            n = R.randint(1, d - 1)
        item = R.choice(['pizza', 'kue', 'roti', 'semangka', 'cokelat', 'pita'])
        return mk(f"Sebuah {item} dibagi menjadi {d} bagian sama besar. {n} bagian diambil.\nPecahan bagian yang diambil adalah ...", fs(n, d),
                  [fs(n, d), fs(d - n, d), fs(n, d + 1), fs(d, n)], "Pembilang = bagian yang diambil, penyebut = jumlah seluruh bagian.", f"Diambil {n} dari {d} bagian → {fs(n, d)}.", 'pecahan', 2)

    def denom():
        d = R.randint(3, 12); n = R.randint(1, d - 1)
        return num(f"Pada pecahan {fs(n, d)}, penyebutnya adalah ...", d, [n, n + d], "Penyebut adalah bilangan di bawah garis pecahan.", f"Penyebut {fs(n, d)} adalah {d}.", 'pecahan', 2)

    def numer():
        d = R.randint(3, 12); n = R.randint(1, d - 1)
        return num(f"Pada pecahan {fs(n, d)}, pembilangnya adalah ...", n, [d, d - n if d - n != n else n + 1], "Pembilang adalah bilangan di atas garis pecahan.", f"Pembilang {fs(n, d)} adalah {n}.", 'pecahan', 2)

    def half():
        return choice("Pecahan yang menyatakan setengah adalah ...", "1/2", ["1/3", "1/4", "2/3", "3/4"], "Setengah = 1 dari 2 bagian sama besar.", "Setengah ditulis 1/2.", 'pecahan', 2)

    def ofqty():
        d = R.choice([2, 3, 4, 5, 10]); n = R.randint(1, d - 1); m = R.randint(2, 6); t, _ = thing(); nm = name()
        return num(f"{nm} punya {d * m} {t}. {fs(n, d)} bagian diberikan kepada adiknya.\nBanyak {t} yang diberikan ... buah.", n * m, [d * m - n * m, m, n + m], f"Bagi {d * m} dengan {d}, lalu kalikan dengan {n}.", f"{d * m} ÷ {d} = {m}; {m} × {n} = {n * m}.", 'pecahan', 3)

    def unit_big():
        a, b = R.sample([2, 3, 4, 5, 6, 8], 2)
        return choice(f"Manakah yang lebih besar, {fs(1, a)} atau {fs(1, b)}?", fs(1, min(a, b)), [fs(1, max(a, b)), "Sama besar"], "Makin banyak bagian, makin kecil tiap bagiannya.", f"{fs(1, min(a, b))} lebih besar.", 'pecahan', 3)
    add("Mengenal Pecahan", "Pembilang, penyebut, dan pecahan sebagai bagian dari keseluruhan.", 2, [part, denom, numer, half, ofqty, unit_big])

    # 2 Membandingkan pecahan
    def cmp_same_d():
        d = R.randint(5, 12); a, b = R.sample(range(1, d), 2)
        return choice(f"{fs(a, d)} ... {fs(b, d)}", '>' if a > b else '<', ['>', '<', '='], "Penyebut sama: bandingkan pembilangnya.", f"{a} {'>' if a > b else '<'} {b}, jadi {fs(a, d)} {'>' if a > b else '<'} {fs(b, d)}.", 'pecahan', 3)

    def cmp_same_n():
        n = R.randint(1, 5); a, b = R.sample(range(n + 1, n + 9), 2)
        return choice(f"{fs(n, a)} ... {fs(n, b)}", '>' if a < b else '<', ['>', '<', '='], "Pembilang sama: penyebut lebih kecil → pecahan lebih besar.", f"Penyebut {min(a, b)} lebih kecil, jadi pecahan itu lebih besar.", 'pecahan', 3)

    def biggest3():
        ds = R.choice([4, 5, 6, 8, 10, 12]); xs = R.sample(range(1, ds), 3)
        ans = fs(max(xs), ds)
        return mk("Pecahan yang paling besar adalah ...", ans, [fs(x, ds) for x in xs], "Penyebut sama: pembilang terbesar menang.", f"{ans} yang terbesar.", 'pecahan', 3)

    def cmp_half():
        a = fs(R.randint(1, 4), 8); b = fs(R.randint(5, 7), 8)
        return choice(f"Manakah yang kurang dari setengah?", a, [b, "Keduanya", "Tidak ada"], "Setengah dari 8 adalah 4. Bandingkan pembilangnya dengan 4.", f"{a} kurang dari 4/8.", 'pecahan', 4)

    def cmp_diff():
        pairs = [(1, 2, 2, 3), (1, 2, 3, 4), (1, 3, 1, 2), (2, 3, 3, 4), (1, 4, 1, 3), (3, 5, 1, 2), (2, 5, 1, 2), (3, 4, 4, 5), (1, 2, 4, 6), (3, 8, 1, 2)]
        a, b, c, d = R.choice(pairs); x, y = Fraction(a, b), Fraction(c, d)
        ans = '>' if x > y else ('<' if x < y else '=')
        return choice(f"{fs(a, b)} ... {fs(c, d)}", ans, ['>', '<', '='], "Samakan penyebutnya dulu.", f"{fs(a, b)} {ans} {fs(c, d)}.", 'pecahan', 4)

    def order_small():
        ds = R.choice([5, 6, 8, 10]); xs = R.sample(range(1, ds), 3)
        return mk("Pecahan yang paling kecil adalah ...", fs(min(xs), ds), [fs(x, ds) for x in xs], "Penyebut sama: pembilang terkecil menang.", f"{fs(min(xs), ds)} yang terkecil.", 'pecahan', 3)
    add("Membandingkan Pecahan", "Membandingkan dan mengurutkan pecahan.", 3, [cmp_same_d, cmp_same_n, biggest3, cmp_half, cmp_diff, order_small])

    # 3 Pecahan senilai
    def eq_mult():
        d = R.choice([2, 3, 4, 5, 6]); n = R.randint(1, d - 1); k = R.randint(2, 5)
        return num(f"{fs(n, d)} = {fs('...', d * k)}  →  nilai yang tepat untuk titik-titik adalah ...", n * k, [n + k, n * k + 1, d * k], f"Penyebut dikali {k}, maka pembilang juga dikali {k}.", f"{n} × {k} = {n * k}.", 'pecahan', 4, p_input=0.3)

    def eq_div():
        d = R.choice([2, 3, 4, 5]); n = R.randint(1, d - 1); k = R.randint(2, 5)
        return num(f"{fs(n * k, d * k)} = {fs('...', d)}  →  nilai yang tepat untuk titik-titik adalah ...", n, [n + 1, k, n * k], f"Bagi pembilang dan penyebut dengan {k}.", f"{n * k} ÷ {k} = {n}.", 'pecahan', 4, p_input=0.3)

    def eq_pick():
        d = R.choice([2, 3, 4, 5]); n = R.randint(1, d - 1); k = R.randint(2, 4)
        ans = fs(n * k, d * k)
        return mk(f"Pecahan yang senilai dengan {fs(n, d)} adalah ...", ans, [ans, fs(n + k, d + k), fs(n, d * k), fs(n * k, d + k)], "Kalikan pembilang dan penyebut dengan bilangan yang sama.", f"{fs(n, d)} = {ans}.", 'pecahan', 4)

    def eq_half():
        k = R.randint(2, 9)
        return mk("Pecahan berikut yang senilai dengan 1/2 adalah ...", fs(k, 2 * k), [fs(k, 2 * k), fs(k, 2 * k + 1), fs(k + 1, 2 * k), fs(k, k + 2)], "Pembilang harus separuh penyebut.", f"{fs(k, 2 * k)} = 1/2.", 'pecahan', 4)
    add("Pecahan Senilai", "Mencari pecahan yang bernilai sama.", 4, [eq_mult, eq_div, eq_pick, eq_half])

    # 4 Menyederhanakan
    def simp():
        while True:
            a, b = R.randint(1, 8), R.randint(2, 9)
            if a < b and gcd(a, b) == 1:
                break
        k = R.randint(2, 6)
        return fchoice(f"Bentuk paling sederhana dari {fs(a * k, b * k)} adalah ...", Fraction(a, b), [Fraction(a * k, b), Fraction(a, b * k)], "Bagi pembilang dan penyebut dengan FPB-nya.", f"{a * k} ÷ {k} = {a}; {b * k} ÷ {k} = {b}.", 4, p_input=0.4)

    def simp_fpb():
        while True:
            a, b = R.randint(1, 8), R.randint(2, 9)
            if a < b and gcd(a, b) == 1:
                break
        k = R.randint(2, 6)
        return num(f"FPB dari pembilang dan penyebut {fs(a * k, b * k)} adalah ...", k, [k + 1, a, b], "Cari faktor terbesar yang membagi kedua bilangan.", f"FPB {a * k} dan {b * k} = {k}.", 'pecahan', 5)

    def simp_yn():
        ok = R.random() < .5
        if ok:
            a, b = R.choice([(2, 4), (3, 6), (4, 8), (6, 9), (5, 10), (4, 6), (9, 12)])
        else:
            a, b = R.choice([(2, 5), (3, 7), (5, 8), (3, 4), (5, 9), (7, 10), (4, 9)])
        return choice(f"Apakah {fs(a, b)} dapat disederhanakan lagi?", "Ya" if ok else "Tidak", ["Ya", "Tidak", "Tidak tahu"], "Cek apakah ada bilangan (selain 1) yang membagi pembilang dan penyebut.", "Cari FPB-nya.", 'pecahan', 4)

    def simp_story():
        k = R.choice([2, 3, 4, 5]); a, b = R.choice([(1, 3), (2, 5), (3, 4), (1, 4), (3, 5)])
        nm = name()
        return fchoice(f"{nm} menghabiskan {a * k} dari {b * k} bagian kue. Pecahan paling sederhananya adalah ...", Fraction(a, b), [Fraction(a * k, b * k) if k == 1 else Fraction(a, b * k)], "Sederhanakan dengan membagi dengan FPB.", f"{fs(a * k, b * k)} = {fs(a, b)}.", 4)
    add("Menyederhanakan Pecahan", "Mengubah pecahan ke bentuk paling sederhana.", 4, [simp, simp_fpb, simp_yn, simp_story])

    # 5 Tambah kurang penyebut sama
    PR = [3, 5, 7, 11, 13]

    def same_add():
        d = R.choice(PR); a = R.randint(1, d - 2); b = R.randint(1, d - 1 - a)
        return fchoice(f"{fs(a, d)} + {fs(b, d)} = ...", Fraction(a + b, d), [Fraction(a + b, 2 * d)], "Penyebut tetap, jumlahkan pembilangnya.", f"({a} + {b})/{d} = {fs(a + b, d)}.", 4, p_input=0.4)

    def same_sub():
        d = R.choice(PR); a = R.randint(2, d - 1); b = R.randint(1, a - 1)
        return fchoice(f"{fs(a, d)} − {fs(b, d)} = ...", Fraction(a - b, d), [Fraction(a - b, 2 * d)], "Penyebut tetap, kurangkan pembilangnya.", f"({a} − {b})/{d} = {fs(a - b, d)}.", 4, p_input=0.4)

    def same_story():
        d = R.choice(PR); a = R.randint(1, d - 2); b = R.randint(1, d - 1 - a); nm = name()
        return fchoice(f"{nm} minum {fs(a, d)} botol jus di pagi hari dan {fs(b, d)} botol di siang hari.\nBanyak jus yang diminum ... botol.", Fraction(a + b, d), [Fraction(a + b, 2 * d)], "Gabungkan dengan penjumlahan.", f"{fs(a, d)} + {fs(b, d)} = {fs(a + b, d)}.", 4)

    def same_left():
        d = R.choice(PR); a = R.randint(2, d - 1); b = R.randint(1, a - 1); nm = name()
        return fchoice(f"Ibu punya {fs(a, d)} kg gula. {nm} memakai {fs(b, d)} kg. Sisa gula ... kg.", Fraction(a - b, d), [Fraction(a + b, d) if a + b < d else Fraction(1, d)], "Pemakaian berarti dikurangi.", f"{fs(a, d)} − {fs(b, d)} = {fs(a - b, d)}.", 4)

    def whole_minus():
        d = R.choice(PR); a = R.randint(1, d - 1)
        return fchoice(f"1 − {fs(a, d)} = ...", Fraction(d - a, d), [Fraction(a, d)], f"1 = {fs(d, d)}.", f"{fs(d, d)} − {fs(a, d)} = {fs(d - a, d)}.", 4, p_input=0.4)
    add("Tambah Kurang Pecahan (Penyebut Sama)", "Penjumlahan dan pengurangan pecahan berpenyebut sama.", 4, [same_add, same_sub, same_story, same_left, whole_minus])

    # 6 Tambah kurang beda penyebut
    DP = [(2, 4), (2, 3), (3, 6), (4, 8), (2, 6), (3, 4), (5, 10), (2, 5), (4, 12), (3, 9), (6, 12)]

    def pair():
        d1, d2 = R.choice(DP)
        if R.random() < .5:
            d1, d2 = d2, d1
        return d1, d2, Fraction(R.randint(1, d1 - 1), d1), Fraction(R.randint(1, d2 - 1), d2)

    def diff_add():
        d1, d2, x, y = pair(); s = x + y
        wrong = [Fraction(x.numerator + y.numerator, x.denominator + y.denominator)]
        if s >= 1:
            return mk(f"{fr(x)} + {fr(y)} = ... (bentuk campuran bila lebih dari 1)", mixed(s), [mixed(s)] + [mixed(s + Fraction(1, 4)), mixed(s - Fraction(1, 4)), fr(wrong[0])], "Samakan penyebut dulu.", f"{fr(x)} + {fr(y)} = {mixed(s)}.", 'pecahan', 5)
        return fchoice(f"{fr(x)} + {fr(y)} = ...", s, wrong, "Samakan penyebut dulu (cari KPK).", f"{fr(x)} + {fr(y)} = {fr(s)}.", 5, p_input=0.4)

    def diff_sub():
        d1, d2, x, y = pair()
        if x == y:
            return diff_sub()
        if x < y:
            x, y = y, x
        s = x - y
        return fchoice(f"{fr(x)} − {fr(y)} = ...", s, [Fraction(max(x.numerator - y.numerator, 1), abs(x.denominator - y.denominator) or 1)], "Samakan penyebut dulu.", f"{fr(x)} − {fr(y)} = {fr(s)}.", 5, p_input=0.4)

    def diff_story():
        d1, d2, x, y = pair(); nm = name(); s = x + y
        if s >= 1:
            return diff_story()
        return fchoice(f"{nm} mengecat {fr(x)} bagian dinding hari Senin dan {fr(y)} bagian hari Selasa.\nBagian dinding yang sudah dicat ... bagian.", s, [Fraction(x.numerator + y.numerator, x.denominator + y.denominator)], "Samakan penyebut, lalu jumlahkan.", f"{fr(x)} + {fr(y)} = {fr(s)}.", 5)

    def diff_known():
        return fchoice("1/2 + 1/4 = ...", Fraction(3, 4), [Fraction(2, 6), Fraction(1, 3)], "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", 4, p_input=0.3)
    add("Tambah Kurang Pecahan (Penyebut Beda)", "Menyamakan penyebut sebelum menjumlah atau mengurang.", 5, [diff_add, diff_sub, diff_story, diff_known])

    # 7 Pecahan campuran
    def to_mixed():
        d = R.choice([3, 4, 5, 6, 7]); w = R.randint(1, 4)
        r = R.choice([x for x in range(1, d) if gcd(x, d) == 1]); n = w * d + r
        ans = f"{w} {r}/{d}"
        pool = [f"{w + 1} {r}/{d}", f"{w} {d - r}/{d}", f"{r} {w}/{d}" if w < d else f"{w - 1} {r}/{d}", f"{w + 2} {r}/{d}", f"{w} {r}/{d + 1}"]
        wrong = [p for p in dict.fromkeys(pool) if p != ans]
        return mk(f"{fs(n, d)} jika ditulis dalam bentuk campuran adalah ...", ans, [ans] + wrong[:3], f"Bagi {n} dengan {d}: hasil bagi = bilangan bulat, sisa = pembilang.", f"{n} ÷ {d} = {w} sisa {r} → {ans}.", 'pecahan', 5)

    def to_improper():
        d = R.choice([2, 3, 4, 5, 6, 8]); w = R.randint(1, 5); r = R.randint(1, d - 1)
        return num(f"{w} {r}/{d} = ?/{d}  →  pembilangnya adalah ...", w * d + r, [w + r, w * d, w * d + r + d], f"({w} × {d}) + {r}.", f"{w} × {d} + {r} = {w * d + r}.", 'pecahan', 5, p_input=0.3)

    def mixed_add():
        d = R.choice([3, 4, 5, 7]); w1, w2 = R.randint(1, 3), R.randint(1, 3); r1 = R.randint(1, d - 1); r2 = R.randint(1, d - 1 - 0)
        s = Fraction(w1 * d + r1, d) + Fraction(w2 * d + r2, d)
        return mk(f"{w1} {r1}/{d} + {w2} {r2}/{d} = ...", mixed(s), [mixed(s), mixed(s + 1), mixed(s - 1) if s > 1 else mixed(s + 2), mixed(s + Fraction(1, d))], "Jumlahkan bilangan bulat dan pecahannya.", f"Hasilnya {mixed(s)}.", 'pecahan', 6)

    def whole_times():
        d = R.choice([2, 3, 4, 5, 6]); n = R.randint(1, d - 1); k = R.randint(2, 6)
        s = Fraction(k * n, d)
        return mk(f"{k} × {fs(n, d)} = ...", mixed(s), [mixed(s), mixed(s + 1), mixed(s + Fraction(1, d)), mixed(Fraction(n, d * k))], f"{k} × {n} = {k * n}, penyebut tetap {d}.", f"{k * n}/{d} = {mixed(s)}.", 'pecahan', 5)

    def frac_times():
        a, b = R.choice([(1, 2), (1, 3), (2, 3), (3, 4), (1, 4), (2, 5)]); c, d = R.choice([(1, 2), (1, 3), (3, 4), (2, 3), (1, 5)])
        s = Fraction(a, b) * Fraction(c, d)
        return fchoice(f"{fs(a, b)} × {fs(c, d)} = ...", s, [Fraction(a + c, b + d), Fraction(a * c, b + d)], "Kalikan pembilang dengan pembilang, penyebut dengan penyebut.", f"({a}×{c})/({b}×{d}) = {fr(s)}.", 6, p_input=0.4)
    add("Pecahan Campuran & Perkalian", "Bentuk campuran, tambah campuran, dan perkalian pecahan.", 5, [to_mixed, to_improper, mixed_add, whole_times, frac_times])

    # 8 Desimal
    def dec_frac():
        n = R.randint(1, 9)
        return mk(f"Pecahan {fs(n, 10)} jika ditulis sebagai desimal adalah ...", dec(n / 10), [dec(n / 10), dec(n), dec(n / 100), dec(n / 10 + 1)], "Per sepuluh berarti satu angka di belakang koma.", f"{fs(n, 10)} = {dec(n / 10)}.", 'desimal', 4)

    def dec_place():
        a, b = R.randint(1, 9), R.randint(1, 9)
        return num(f"Pada bilangan {a},{b}, angka {b} berada pada tempat ... (jawab: persepuluhan = 1/10)", f"1/10", [], "", "", 'desimal', 4) if False else mk(f"Pada bilangan {dec(a + b / 10)}, nilai angka {b} adalah ...", fs(b, 10), [fs(b, 10), fs(b, 100), str(b), fs(b, 1000)], "Angka pertama di belakang koma adalah persepuluhan.", f"Nilainya {fs(b, 10)}.", 'desimal', 4)

    def dec_cmp():
        a, b = R.sample(range(11, 99), 2); x, y = a / 10, b / 10
        return choice(f"{dec(x)} ... {dec(y)}", '>' if x > y else '<', ['>', '<', '='], "Bandingkan bilangan bulat dulu, lalu angka di belakang koma.", f"{dec(x)} {'>' if x > y else '<'} {dec(y)}.", 'desimal', 4)

    def dec_big():
        xs = R.sample(range(11, 99), 4); xs = [x / 10 for x in xs]
        return mk("Bilangan desimal yang paling besar adalah ...", dec(max(xs)), [dec(x) for x in xs], "Bandingkan dari bilangan bulat, lalu persepuluhan.", f"{dec(max(xs))} terbesar.", 'desimal', 4)

    def dec_to_frac():
        n = R.choice([1, 3, 7, 9, 11, 13, 17, 19, 21, 23])
        return mk(f"{dec(n / 100)} jika ditulis sebagai pecahan (per seratus) adalah ...", fs(n, 100), [fs(n, 100), fs(n, 10), fs(n * 10, 100) if n * 10 != n else fs(1, 10), fs(n, 1000)], "Dua angka di belakang koma berarti per seratus.", f"{dec(n / 100)} = {fs(n, 100)}.", 'desimal', 5)

    def dec_half():
        pairs = [("1/2", "0,5"), ("1/4", "0,25"), ("3/4", "0,75"), ("1/5", "0,2"), ("2/5", "0,4"), ("3/5", "0,6"), ("1/10", "0,1")]
        f, d = R.choice(pairs)
        return mk(f"{f} = ... (desimal)", d, [d] + [p[1] for p in pairs if p[1] != d][:4], "Ubah penyebut menjadi 10 atau 100.", f"{f} = {d}.", 'desimal', 5)

    def dec_round():
        x = R.randint(1100, 9999) / 1000
        r = round(x + 1e-9, 1)
        return num(f"Bulatkan {dec(x)} ke persepuluhan terdekat. Hasilnya ...", r, [r + 0.1, r - 0.1, int(x)], "Lihat angka di belakang tempat yang dibulatkan: 5 ke atas naik.", f"Hasil pembulatan: {dec(r)}.", 'desimal', 5, lo=0)
    add("Mengenal Desimal", "Pecahan, desimal, nilai tempat, dan membandingkan desimal.", 4, [dec_frac, dec_place, dec_cmp, dec_big, dec_to_frac, dec_half, dec_round])

    # 9 Operasi desimal
    def d_add():
        a, b = R.randint(11, 99), R.randint(11, 99)
        return num(f"{dec(a / 10)} + {dec(b / 10)} = ...", (a + b) / 10, [(a + b) / 10 + 0.1, (a + b) / 10 - 0.1, (a + b) / 100], "Sejajarkan tanda koma, lalu jumlahkan.", f"{dec(a / 10)} + {dec(b / 10)} = {dec((a + b) / 10)}.", 'desimal', 5, p_input=0.4)

    def d_sub():
        a, b = R.randint(50, 150), R.randint(11, 49)
        return num(f"{dec(a / 10)} − {dec(b / 10)} = ...", (a - b) / 10, [(a - b) / 10 + 0.1, (a - b) / 10 - 0.1, (a + b) / 10], "Sejajarkan tanda koma, lalu kurangkan.", f"{dec(a / 10)} − {dec(b / 10)} = {dec((a - b) / 10)}.", 'desimal', 5, p_input=0.4)

    def d_mul():
        a, k = R.randint(11, 59), R.randint(2, 9)
        return num(f"{dec(a / 10)} × {k} = ...", a * k / 10, [a * k / 10 + 1, a * k / 100, a * k], "Kalikan seperti bilangan bulat, lalu beri koma satu angka dari kanan.", f"{a} × {k} = {a * k} → {dec(a * k / 10)}.", 'desimal', 5, p_input=0.4)

    def d_div():
        k = R.randint(2, 9); q = R.randint(11, 59)
        return num(f"{dec(k * q / 10)} ÷ {k} = ...", q / 10, [q / 10 + 0.1, q / 100, q], "Bagi seperti bilangan bulat, koma tetap pada tempatnya.", f"{dec(k * q / 10)} ÷ {k} = {dec(q / 10)}.", 'desimal', 6, p_input=0.4)

    def d_story():
        a, b = R.randint(11, 40), R.randint(11, 40); nm = name()
        return num(f"{nm} membeli {dec(a / 10)} kg apel dan {dec(b / 10)} kg jeruk.\nBerat semua buah ... kg.", (a + b) / 10, [(a + b) / 10 + 0.1, (a + b) / 10 - 0.1], "Jumlahkan kedua berat.", f"{dec(a / 10)} + {dec(b / 10)} = {dec((a + b) / 10)}.", 'desimal', 5)

    def d_money():
        a = R.randint(2, 9) * 5; k = R.randint(2, 6)
        return num(f"Panjang 1 pita {dec(a / 10)} m. {k} pita disambung.\nPanjang seluruhnya ... m.", a * k / 10, [a * k / 10 + 1, a * k / 100], "Banyak pita × panjang tiap pita.", f"{dec(a / 10)} × {k} = {dec(a * k / 10)}.", 'desimal', 5)
    add("Operasi Desimal", "Tambah, kurang, kali, dan bagi bilangan desimal.", 5, [d_add, d_sub, d_mul, d_div, d_story, d_money])

    # 10 Persen
    def pct_frac():
        pairs = [(50, "1/2"), (25, "1/4"), (75, "3/4"), (20, "1/5"), (10, "1/10"), (40, "2/5"), (60, "3/5"), (80, "4/5")]
        p, f = R.choice(pairs)
        return mk(f"{p}% sama dengan pecahan ...", f, [f] + [x[1] for x in pairs if x[1] != f][:4], f"{p}% = {p}/100, lalu sederhanakan.", f"{p}/100 = {f}.", 'persen', 5)

    def frac_pct():
        pairs = [(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (1, 10), (7, 10), (4, 5), (3, 10)]
        n, d = R.choice(pairs); p = n * 100 // d
        return num(f"{fs(n, d)} = ... %", p, [p + 10, p - 10 if p > 10 else p + 5, n * d], "Ubah penyebut menjadi 100.", f"{fs(n, d)} = {p}/100 = {p}%.", 'persen', 5, p_input=0.4)

    def pct_dec():
        p = R.choice([5, 10, 12, 15, 20, 25, 30, 45, 50, 60, 75, 80])
        return mk(f"{p}% sama dengan desimal ...", dec(p / 100), [dec(p / 100), dec(p / 10), dec(p), dec(p / 1000)], "Persen berarti per seratus: geser koma 2 tempat ke kiri.", f"{p}% = {dec(p / 100)}.", 'persen', 6)

    def pct_of():
        p = R.choice([10, 20, 25, 50, 75]); base = R.choice([40, 60, 80, 120, 200, 400])
        v = p * base // 100
        return num(f"{p}% dari {base} adalah ...", v, [v + 10, base - v if base - v != v else v + 5, p], f"{p}/100 × {base}.", f"{p} × {base} ÷ 100 = {v}.", 'persen', 6, p_input=0.4)

    def pct_disc():
        p = R.choice([10, 20, 25, 50]); price = R.choice([20000, 40000, 50000, 80000, 100000])
        v = price * p // 100
        return num(f"Sebuah tas berharga Rp{idn(price)} mendapat diskon {p}%.\nPotongan harganya Rp ...", v, [price - v, v + 1000, v * 2], f"{p}% dari {idn(price)}.", f"{p}% × {idn(price)} = {idn(v)}.", 'persen', 6)

    def pct_pay():
        p = R.choice([10, 20, 25, 50]); price = R.choice([20000, 40000, 50000, 80000, 100000])
        v = price - price * p // 100
        return num(f"Sepatu berharga Rp{idn(price)} didiskon {p}%.\nHarga yang harus dibayar Rp ...", v, [price * p // 100, price + price * p // 100, v + 1000], "Harga − potongan.", f"{idn(price)} − {idn(price * p // 100)} = {idn(v)}.", 'persen', 6)

    def pct_score():
        total = R.choice([20, 25, 40, 50]); got = R.randint(total // 2, total)
        p = got * 100 // total
        if got * 100 % total:
            return pct_score()
        return num(f"{got} dari {total} soal dijawab benar.\nPersentase jawaban benar ... %", p, [p + 10, p - 10, got], f"{got}/{total} × 100%.", f"{got}/{total} = {p}%.", 'persen', 6, p_input=0.4)
    add("Persen", "Persen, pecahan, desimal, diskon, dan persentase.", 6, [pct_frac, frac_pct, pct_dec, pct_of, pct_disc, pct_pay, pct_score])
    return M


# ====================== WILAYAH 4: PENGUKURAN ======================
def region4():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))
    T = 'ukur'

    # 1 Panjang cm-m
    def m_cm():
        k = R.randint(1, 9)
        return num(f"{k} m = ... cm", k * 100, [k * 10, k * 1000, k], "1 m = 100 cm.", f"{k} × 100 = {k * 100}.", T, 2, p_input=0.3)

    def cm_m():
        k = R.randint(1, 9)
        return num(f"{k * 100} cm = ... m", k, [k * 10, k * 100], "100 cm = 1 m.", f"{k * 100} ÷ 100 = {k}.", T, 2, p_input=0.3)

    def pick_unit():
        ob = R.choice([("panjang pensil", "cm", ["m", "km", "kg"]), ("panjang lapangan sepak bola", "m", ["cm", "km", "mm"]),
                       ("jarak kota Jakarta ke Bandung", "km", ["m", "cm", "mm"]), ("tebal uang koin", "mm", ["m", "km", "kg"]),
                       ("tinggi pintu rumah", "m", ["mm", "km", "kg"])])
        return mk(f"Satuan yang paling tepat untuk mengukur {ob[0]} adalah ...", ob[1], [ob[1]] + ob[2], "Bayangkan seberapa panjang benda itu.", f"Satuan yang tepat: {ob[1]}.", T, 2)

    def longer():
        a = R.randint(2, 9) * 10
        return choice(f"Manakah yang lebih panjang: 1 m atau {a} cm?", "1 m" if a < 100 else f"{a} cm", ["1 m", f"{a} cm", "Sama panjang"], "Samakan satuannya: 1 m = 100 cm.", f"1 m = 100 cm, lebih panjang dari {a} cm.", T, 2)

    def m_cm_mix():
        a, b = R.randint(1, 5), R.randint(1, 9) * 10
        return num(f"{a} m {b} cm = ... cm", a * 100 + b, [a * 10 + b, a + b, a * 1000 + b], "Ubah meter ke cm dulu.", f"{a} × 100 + {b} = {a * 100 + b}.", T, 2, p_input=0.3)

    def tape():
        nm = name(); a = R.randint(2, 9) * 10; b = R.randint(2, 9) * 10
        return num(f"Tali {nm} panjangnya {a} cm. Ia menyambung dengan tali {b} cm.\nPanjang sambungan ... cm.", a + b, [a, b, a + b + 10], "Digabung berarti dijumlahkan.", f"{a} + {b} = {a + b}.", T, 2)
    add("Panjang: cm dan m", "Mengukur dan mengonversi panjang dalam cm, m.", 2, [m_cm, cm_m, pick_unit, longer, m_cm_mix, tape])

    # 2 Berat g-kg
    def kg_g():
        k = R.randint(1, 9)
        return num(f"{k} kg = ... g", k * 1000, [k * 100, k * 10, k * 10000], "1 kg = 1.000 g.", f"{k} × 1.000 = {idn(k * 1000)}.", T, 3, p_input=0.3)

    def g_kg():
        k = R.randint(1, 9)
        return num(f"{idn(k * 1000)} g = ... kg", k, [k * 10, k * 100], "1.000 g = 1 kg.", f"{idn(k * 1000)} ÷ 1.000 = {k}.", T, 3, p_input=0.3)

    def ons_g():
        k = R.randint(2, 9)
        return num(f"{k} ons = ... g  (1 ons = 100 g)", k * 100, [k * 10, k * 1000], "1 ons = 100 gram.", f"{k} × 100 = {k * 100}.", T, 3, p_input=0.3)

    def kg_ons():
        k = R.randint(1, 5)
        return num(f"{k} kg = ... ons", k * 10, [k * 100, k], "1 kg = 10 ons.", f"{k} × 10 = {k * 10}.", T, 3)

    def heavier():
        a = R.choice([300, 500, 800, 900, 1200, 1500])
        ans = "1 kg" if a < 1000 else f"{idn(a)} g"
        return choice(f"Manakah yang lebih berat: 1 kg atau {idn(a)} g?", ans, ["1 kg", f"{idn(a)} g", "Sama berat"], "Samakan satuan dulu: 1 kg = 1.000 g.", f"1 kg = 1.000 g.", T, 3)

    def mix_g():
        a, b = R.randint(1, 4), R.randint(1, 9) * 100
        return num(f"{a} kg {b} g = ... g", a * 1000 + b, [a * 100 + b, a + b, a * 10000 + b], "Ubah kg ke g dulu.", f"{a} × 1.000 + {b} = {idn(a * 1000 + b)}.", T, 3, p_input=0.3)

    def buy():
        nm = name(); a = R.randint(1, 3); b = R.randint(1, 9) * 100
        return num(f"{nm} membeli {a} kg beras dan {b} g gula.\nBerat belanjaan {nm} ... g.", a * 1000 + b, [a * 100 + b, a + b], "Ubah semua ke gram.", f"{idn(a * 1000)} + {b} = {idn(a * 1000 + b)}.", T, 3)
    add("Berat: g dan kg", "Mengukur dan mengonversi berat benda.", 3, [kg_g, g_kg, ons_g, kg_ons, heavier, mix_g, buy])

    # 3 Membaca jam
    def read_clock():
        h = R.randint(1, 12); m = R.choice([0, 15, 30, 45]); idx = m // 5
        opts = [f"{h}.{m:02d}", f"{h % 12 + 1}.{m:02d}", f"{h}.{(m + 15) % 60:02d}", f"{(h + 10) % 12 + 1}.{m:02d}"]
        return mk(f"Jarum pendek menunjuk angka {h}, jarum panjang menunjuk angka {idx if idx else 12}.\nJam berapakah itu?", f"{h}.{m:02d}", opts, "Jarum panjang di 12 = tepat; di 3 = lewat 15 menit; di 6 = lewat 30; di 9 = lewat 45.", f"Pukul {h}.{m:02d}.", T, 1)

    def half():
        h = R.randint(1, 11)
        return num(f"Pukul {h}.30 juga disebut setengah ... (tulis angkanya)", h + 1, [h, h - 1 if h > 1 else h + 2], "Setengah berarti separuh jalan menuju jam berikutnya.", f"{h}.30 = setengah {h + 1}.", T, 2)

    def after_h():
        h = R.randint(1, 8); k = R.randint(1, 3)
        return num(f"{k} jam setelah pukul {h}.00 adalah pukul ... (tulis angkanya saja, jam)", h + k, [h, h + k + 1, h + k - 1], f"{h} + {k}.", f"{h} + {k} = {h + k}.", T, 2)

    def min_hour():
        k = R.randint(1, 4)
        return num(f"{k} jam = ... menit", k * 60, [k * 10, k * 100, k * 30], "1 jam = 60 menit.", f"{k} × 60 = {k * 60}.", T, 2, p_input=0.3)

    def day_hour():
        k = R.randint(1, 4)
        return num(f"{k} hari = ... jam", k * 24, [k * 12, k * 60, k * 30], "1 hari = 24 jam.", f"{k} × 24 = {k * 24}.", T, 2, p_input=0.3)

    def week():
        k = R.randint(2, 5)
        return num(f"{k} minggu = ... hari", k * 7, [k * 5, k * 30, k * 10], "1 minggu = 7 hari.", f"{k} × 7 = {k * 7}.", T, 2, p_input=0.3)

    def months():
        return choice("Satu tahun ada ... bulan.", "12", ["10", "11", "13", "24"], "Hitung nama bulan dari Januari sampai Desember.", "1 tahun = 12 bulan.", T, 2)
    add("Membaca Jam & Kalender", "Membaca jam dan hubungan satuan waktu.", 2, [read_clock, half, after_h, min_hour, day_hour, week, months])

    # 4 Durasi
    def dur():
        h1 = R.randint(6, 10); m1 = R.choice([0, 15, 30, 45]); d = R.choice([30, 45, 60, 75, 90, 105, 120])
        t2 = h1 * 60 + m1 + d; h2, m2 = divmod(t2, 60)
        return num(f"Film dimulai pukul {h1}.{m1:02d} dan selesai pukul {h2}.{m2:02d}.\nLama film ... menit.", d, [d + 15, d - 15 if d > 15 else d + 30, d + 30], "Hitung selisih waktu mulai dan selesai.", f"Selisihnya {d} menit.", T, 3)

    def hm_min():
        h, m = R.randint(1, 3), R.choice([10, 15, 20, 30, 40, 45])
        return num(f"{h} jam {m} menit = ... menit", h * 60 + m, [h * 10 + m, h + m, h * 100 + m], "Ubah jam ke menit dulu.", f"{h} × 60 + {m} = {h * 60 + m}.", T, 4, p_input=0.3)

    def min_sec():
        k = R.randint(2, 9)
        return num(f"{k} menit = ... detik", k * 60, [k * 10, k * 100], "1 menit = 60 detik.", f"{k} × 60 = {k * 60}.", T, 3, p_input=0.3)

    def arrive():
        h = R.randint(5, 9); m = R.choice([0, 15, 30, 45]); d = R.choice([15, 30, 45, 60])
        t2 = h * 60 + m + d; h2, m2 = divmod(t2, 60)
        return mk(f"Dina berangkat sekolah pukul {h}.{m:02d} dan perjalanan memakan {d} menit.\nDina tiba pukul ...", f"{h2}.{m2:02d}", [f"{h2}.{m2:02d}", f"{h2}.{(m2 + 15) % 60:02d}", f"{h2 + 1}.{m2:02d}", f"{h}.{(m + d) % 60:02d}" if (m + d) % 60 != m2 or h != h2 else f"{h2 - 1}.{m2:02d}"], "Tambahkan lamanya perjalanan ke waktu berangkat.", f"Tiba pukul {h2}.{m2:02d}.", T, 4)

    def year_dec():
        k = R.randint(2, 6)
        return num(f"{k} windu = ... tahun  (1 windu = 8 tahun)", k * 8, [k * 10, k * 12], "1 windu = 8 tahun.", f"{k} × 8 = {k * 8}.", T, 4)

    def lustrum():
        k = R.randint(2, 6)
        return num(f"{k} dasawarsa = ... tahun  (1 dasawarsa = 10 tahun)", k * 10, [k * 5, k * 8], "1 dasawarsa = 10 tahun.", f"{k} × 10 = {k * 10}.", T, 4)

    def sec_total():
        m, s = R.randint(1, 5), R.choice([10, 15, 20, 30, 45])
        return num(f"{m} menit {s} detik = ... detik", m * 60 + s, [m * 10 + s, m + s], "Ubah menit ke detik dulu.", f"{m} × 60 + {s} = {m * 60 + s}.", T, 4, p_input=0.3)
    add("Durasi & Satuan Waktu", "Menghitung lama waktu dan mengonversi satuan waktu.", 3, [dur, hm_min, min_sec, arrive, year_dec, lustrum, sec_total])

    # 5 Panjang bertingkat
    def km_m():
        k = R.randint(1, 9)
        return num(f"{k} km = ... m", k * 1000, [k * 100, k * 10], "1 km = 1.000 m.", f"{k} × 1.000 = {idn(k * 1000)}.", T, 4, p_input=0.3)

    def m_km():
        k = R.randint(1, 9)
        return num(f"{idn(k * 1000)} m = ... km", k, [k * 10, k * 100], "1.000 m = 1 km.", f"{idn(k * 1000)} ÷ 1.000 = {k}.", T, 4, p_input=0.3)

    def cm_mm():
        k = R.randint(2, 30)
        return num(f"{k} cm = ... mm", k * 10, [k * 100, k], "1 cm = 10 mm.", f"{k} × 10 = {k * 10}.", T, 4, p_input=0.3)

    def dec_km():
        a = R.randint(11, 99)
        return num(f"{dec(a / 10)} km = ... m", a * 100, [a * 10, a * 1000], "1 km = 1.000 m.", f"{dec(a / 10)} × 1.000 = {idn(a * 100)}.", T, 5, p_input=0.3)

    def hm_dam():
        k = R.randint(2, 9)
        return num(f"{k} hm = ... m  (1 hm = 100 m)", k * 100, [k * 10, k * 1000], "Tangga satuan: km, hm, dam, m — tiap turun 1 tangga dikali 10.", f"{k} × 100 = {k * 100}.", T, 4)

    def km_m_mix():
        a, b = R.randint(1, 5), R.randint(1, 9) * 100
        return num(f"{a} km {b} m = ... m", a * 1000 + b, [a * 100 + b, a + b], "Ubah km ke m dulu.", f"{idn(a * 1000)} + {b} = {idn(a * 1000 + b)}.", T, 4, p_input=0.3)

    def run_story():
        nm = name(); a = R.randint(2, 6); b = R.randint(2, 9) * 100
        return num(f"{nm} berlari {a} km pada hari Senin dan {b} m pada hari Selasa.\nJarak seluruhnya ... m.", a * 1000 + b, [a * 100 + b, a + b], "Ubah semua ke meter.", f"{idn(a * 1000)} + {b} = {idn(a * 1000 + b)}.", T, 5)
    add("Panjang: Tangga Satuan", "Tangga satuan panjang dari km sampai mm.", 4, [km_m, m_km, cm_mm, dec_km, hm_dam, km_m_mix, run_story])

    # 6 Berat bertingkat
    def ton_kg():
        k = R.randint(1, 9)
        return num(f"{k} ton = ... kg", k * 1000, [k * 100, k * 10], "1 ton = 1.000 kg.", f"{k} × 1.000 = {idn(k * 1000)}.", T, 5, p_input=0.3)

    def kw_kg():
        k = R.randint(2, 9)
        return num(f"{k} kuintal = ... kg  (1 kuintal = 100 kg)", k * 100, [k * 10, k * 1000], "1 kuintal = 100 kg.", f"{k} × 100 = {k * 100}.", T, 5, p_input=0.3)

    def dec_kg():
        a = R.randint(11, 99)
        return num(f"{dec(a / 10)} kg = ... g", a * 100, [a * 10, a * 1000], "1 kg = 1.000 g.", f"{dec(a / 10)} × 1.000 = {idn(a * 100)}.", T, 5, p_input=0.3)

    def truck():
        t = R.randint(2, 5); used = R.randint(2, 9) * 100
        return num(f"Sebuah truk membawa {t} ton beras. Sebanyak {idn(used)} kg sudah diturunkan.\nBeras yang masih di truk ... kg.", t * 1000 - used, [t * 1000 + used, t * 100 - used if t * 100 > used else used + 100], "Ubah ton ke kg, lalu kurangkan.", f"{idn(t * 1000)} − {idn(used)} = {idn(t * 1000 - used)}.", T, 5)

    def g_mg():
        k = R.randint(2, 9)
        return num(f"{k} g = ... mg  (1 g = 1.000 mg)", k * 1000, [k * 100, k * 10], "1 g = 1.000 mg.", f"{k} × 1.000 = {idn(k * 1000)}.", T, 5)

    def sacks():
        nm = name(); k = R.randint(3, 8); w = R.choice([25, 50, 5, 10])
        return num(f"{nm} membeli {k} karung beras. Berat tiap karung {w} kg.\nBerat semuanya ... kg.", k * w, [k + w, k * w + w], "Banyak karung × berat tiap karung.", f"{k} × {w} = {k * w}.", T, 5)

    def kg_pack():
        k = R.randint(2, 5); w = R.choice([250, 500]); n = k * 1000 // w
        return num(f"Gula {k} kg dibungkus plastik, tiap bungkus {w} g.\nBanyak bungkus ... buah.", n, [n + 1, n - 1, k], "Ubah kg ke g, lalu bagi.", f"{idn(k * 1000)} ÷ {w} = {n}.", T, 5)
    add("Berat: Ton, Kuintal, Kg", "Satuan berat besar dan kecil.", 5, [ton_kg, kw_kg, dec_kg, truck, g_mg, sacks, kg_pack])

    # 7 Volume cairan
    def l_ml():
        k = R.randint(1, 9)
        return num(f"{k} L = ... mL", k * 1000, [k * 100, k * 10], "1 L = 1.000 mL.", f"{k} × 1.000 = {idn(k * 1000)}.", T, 4, p_input=0.3)

    def ml_l():
        k = R.randint(1, 9)
        return num(f"{idn(k * 1000)} mL = ... L", k, [k * 10, k * 100], "1.000 mL = 1 L.", f"{idn(k * 1000)} ÷ 1.000 = {k}.", T, 4, p_input=0.3)

    def bottles():
        nm = name(); k = R.randint(3, 8); v = R.choice([200, 250, 300, 500, 600])
        return num(f"{nm} mengisi {k} botol. Tiap botol berisi {v} mL air.\nBanyak air seluruhnya ... mL.", k * v, [k + v, k * v + v], "Banyak botol × isi tiap botol.", f"{k} × {v} = {idn(k * v)}.", T, 4)

    def l_ml_mix():
        a, b = R.randint(1, 5), R.randint(1, 9) * 100
        return num(f"{a} L {b} mL = ... mL", a * 1000 + b, [a * 100 + b, a + b], "Ubah liter ke mL dulu.", f"{idn(a * 1000)} + {b} = {idn(a * 1000 + b)}.", T, 4, p_input=0.3)

    def cm3_l():
        k = R.randint(1, 9)
        return num(f"{idn(k * 1000)} cm³ = ... L", k, [k * 10, k * 100], "1 L = 1.000 cm³.", f"{idn(k * 1000)} ÷ 1.000 = {k}.", T, 5)

    def dm3():
        k = R.randint(2, 9)
        return num(f"{k} dm³ = ... L", k, [k * 10, k * 100], "1 dm³ = 1 L.", f"{k} dm³ = {k} L.", T, 5)

    def pour():
        nm = name(); a = R.randint(2, 6); b = R.randint(2, 9) * 100
        return num(f"Teko berisi {a} L air. {nm} menuangkan {b} mL ke gelas.\nSisa air di teko ... mL.", a * 1000 - b, [a * 1000 + b, a * 100 - b if a * 100 > b else b + 100], "Ubah liter ke mL, lalu kurangkan.", f"{idn(a * 1000)} − {b} = {idn(a * 1000 - b)}.", T, 5)
    add("Volume Cairan: L dan mL", "Satuan liter, mL, dan hubungannya dengan cm³.", 4, [l_ml, ml_l, bottles, l_ml_mix, cm3_l, dm3, pour])

    # 8 Volume bangun ruang
    def cube_v():
        s = R.randint(2, 10)
        return num(f"Volume kubus dengan rusuk {s} cm adalah ... cm³", s ** 3, [s * s, 3 * s, s ** 3 + s], "Volume kubus = rusuk × rusuk × rusuk.", f"{s} × {s} × {s} = {s ** 3}.", T, 5, p_input=0.3)

    def box_v():
        p, l, t = R.randint(3, 12), R.randint(2, 9), R.randint(2, 8)
        return num(f"Balok berukuran panjang {p} cm, lebar {l} cm, tinggi {t} cm.\nVolumenya ... cm³", p * l * t, [p + l + t, p * l, p * l * t + p], "Volume balok = p × l × t.", f"{p} × {l} × {t} = {p * l * t}.", T, 5, p_input=0.3)

    def box_l():
        p, l, t = R.choice([(10, 10, 10), (20, 10, 10), (20, 20, 10), (25, 20, 10), (50, 20, 10), (30, 20, 10), (40, 25, 10)])
        v = p * l * t // 1000
        return num(f"Bak air berukuran {p} cm × {l} cm × {t} cm.\nBanyak air yang muat ... L", v, [v + 1, v * 10, p * l * t], "Hitung volume dalam cm³, lalu bagi 1.000 untuk jadi liter.", f"{idn(p * l * t)} cm³ = {v} L.", T, 5)

    def find_h():
        p, l, t = R.randint(3, 10), R.randint(2, 8), R.randint(2, 9)
        return num(f"Volume balok {p * l * t} cm³. Panjangnya {p} cm dan lebarnya {l} cm.\nTinggi balok ... cm", t, [t + 1, p + l, t * 2], "t = volume ÷ (p × l).", f"{p * l * t} ÷ {p * l} = {t}.", T, 6, p_input=0.3)

    def side_from_v():
        s = R.randint(2, 9)
        return num(f"Volume sebuah kubus {s ** 3} cm³. Panjang rusuknya ... cm", s, [s + 1, s * s, s ** 3 // 3 if s ** 3 % 3 == 0 else s + 2], "Cari bilangan yang dipangkatkan tiga hasilnya sama.", f"{s}³ = {s ** 3}.", T, 6, p_input=0.3)

    def dice_story():
        nm = name(); k = R.randint(2, 6)
        return num(f"{nm} menyusun kubus satuan menjadi balok dengan alas {k} × {k} dan tinggi 3.\nBanyak kubus satuan yang dipakai ... buah.", k * k * 3, [k * k, k * 3, k * k * 3 + k], "Volume = banyak kubus satuan.", f"{k} × {k} × 3 = {k * k * 3}.", T, 5)
    add("Volume Kubus & Balok", "Volume kubus dan balok, serta hubungan cm³ dengan liter.", 5, [cube_v, box_v, box_l, find_h, side_from_v, dice_story])

    # 9 Kecepatan & debit
    def speed():
        v = R.randint(3, 12) * 10; t = R.randint(2, 5)
        return num(f"Mobil menempuh {v * t} km dalam {t} jam.\nKecepatannya ... km/jam", v, [v + 10, v * t, v - 10], "Kecepatan = jarak ÷ waktu.", f"{v * t} ÷ {t} = {v}.", T, 5, p_input=0.3)

    def dist():
        v = R.randint(3, 10) * 10; t = R.randint(2, 5)
        return num(f"Motor melaju {v} km/jam selama {t} jam.\nJarak yang ditempuh ... km", v * t, [v + t, v * t + v, v * t - v], "Jarak = kecepatan × waktu.", f"{v} × {t} = {v * t}.", T, 5, p_input=0.3)

    def time_():
        v = R.randint(3, 10) * 10; t = R.randint(2, 6)
        return num(f"Bus berjalan {v} km/jam dan menempuh jarak {v * t} km.\nWaktu perjalanan ... jam", t, [t + 1, v, t * 2], "Waktu = jarak ÷ kecepatan.", f"{v * t} ÷ {v} = {t}.", T, 5, p_input=0.3)

    def debit():
        q = R.randint(2, 10) * 5; t = R.randint(2, 8)
        return num(f"Keran mengalirkan {q} liter air tiap menit.\nDalam {t} menit air yang keluar ... liter", q * t, [q + t, q * t + q], "Debit × waktu.", f"{q} × {t} = {q * t}.", T, 6)

    def debit2():
        q = R.randint(2, 10) * 5; t = R.randint(2, 8)
        return num(f"Sebuah pompa mengisi {q * t} liter air dalam {t} menit.\nDebitnya ... liter/menit", q, [q + 5, q * t], "Debit = volume ÷ waktu.", f"{q * t} ÷ {t} = {q}.", T, 6, p_input=0.3)

    def walk():
        v = R.choice([3, 4, 5, 6]); t = R.randint(2, 4); nm = name()
        return num(f"{nm} berjalan kaki dengan kecepatan {v} km/jam selama {t} jam.\nJarak yang ditempuh ... km", v * t, [v + t, v * t + v], "Jarak = kecepatan × waktu.", f"{v} × {t} = {v * t}.", T, 5)

    def ms():
        k = R.randint(2, 9)
        return num(f"Kecepatan {k * 36} km/jam sama dengan ... m/detik  (bagi dengan 3,6)", k * 10, [k * 36, k * 3, k * 100], "km/jam ÷ 3,6 = m/detik.", f"{k * 36} ÷ 3,6 = {k * 10}.", T, 6)
    add("Kecepatan & Debit", "Kecepatan, jarak, waktu, dan debit air.", 6, [speed, dist, time_, debit, debit2, walk, ms])

    # 10 Campuran pengukuran
    def pita():
        m = R.randint(2, 5); c = R.choice([20, 25, 40, 50]); n = m * 100 // c; nm = name()
        return num(f"{nm} punya pita {m} m. Pita dipotong-potong, tiap potong {c} cm.\nBanyak potongan ... buah.", n, [n + 1, n - 1, m * c], "Ubah m ke cm, lalu bagi.", f"{m * 100} ÷ {c} = {n}.", T, 5)

    def tot_g():
        a = R.randint(11, 29); b = R.randint(2, 9) * 100
        return num(f"Ibu membeli {dec(a / 10)} kg gula dan {b} g tepung.\nTotal beratnya ... g", a * 100 + b, [a * 10 + b, a + b], "Ubah semuanya ke gram.", f"{idn(a * 100)} + {b} = {idn(a * 100 + b)}.", T, 6)

    def trip():
        v = R.choice([40, 50, 60]); t = R.choice([2, 3, 4]); nm = name()
        return num(f"{nm} naik mobil dengan kecepatan {v} km/jam. Jarak rumah nenek {v * t} km.\nPerjalanan memakan waktu ... jam", t, [t + 1, v], "Waktu = jarak ÷ kecepatan.", f"{v * t} ÷ {v} = {t}.", T, 6)

    def water():
        a = R.randint(2, 6); b = R.randint(2, 6) * 100; k = R.randint(2, 4)
        return num(f"Sebuah ember berisi {a} L air. {k} gelas air ({b // k if b % k == 0 else b} mL tiap gelas) dituangkan ke dalamnya.\nSekarang air di ember ... mL", a * 1000 + k * (b // k if b % k == 0 else b), [a * 1000, a * 100 + k * (b // k if b % k == 0 else b)], "Ubah L ke mL lalu jumlahkan.", "Jumlahkan semua dalam mL.", T, 6)

    def clock_dist():
        v = R.choice([30, 45, 60]); t = R.randint(1, 3); nm = name(); m = R.choice([0, 30])
        mins = t * 60 + m; dist = v * mins // 60
        if (v * mins) % 60:
            return clock_dist()
        return num(f"{nm} bersepeda dengan kecepatan {v} km/jam selama {t} jam {m} menit.\nJarak yang ditempuh ... km", dist, [v * t, dist + 10], "Ubah waktu ke jam (30 menit = 0,5 jam).", f"{v} × {mins / 60:g} = {dist}.", T, 6)

    def area_garden():
        a = R.randint(3, 9); b = R.randint(2, 8)
        return num(f"Taman berbentuk persegi panjang {a} m × {b} m. Tiap 1 m² ditanami 4 bunga.\nBanyak bunga ... buah", a * b * 4, [a * b, (a + b) * 4], "Hitung luas taman dulu.", f"{a} × {b} × 4 = {a * b * 4}.", T, 5)
    add("Soal Campuran Pengukuran", "Soal cerita yang memadukan panjang, berat, waktu, dan volume.", 6, [pita, tot_g, trip, water, clock_dist, area_garden])
    return M
