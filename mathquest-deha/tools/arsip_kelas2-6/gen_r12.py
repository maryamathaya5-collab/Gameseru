"""Wilayah 1 (Desa Angka) dan 2 (Hutan Perkalian) — level SD kelas 1-2."""
from gen_lib import *


def region1():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))

    # 1. Bilangan 1-20
    def after():
        a = R.randint(1, 19)
        return num(f"Bilangan setelah {a} adalah ...", a + 1, [a - 1, a + 2], f"Hitung maju satu angka dari {a}.", f"{a} + 1 = {a + 1}.")

    def before():
        a = R.randint(2, 20)
        return num(f"Bilangan sebelum {a} adalah ...", a - 1, [a + 1, a - 2], f"Hitung mundur satu angka dari {a}.", f"{a} − 1 = {a - 1}.")

    def biggest():
        xs = R.sample(range(1, 21), 4)
        return mk("Bilangan yang paling besar adalah ...", max(xs), xs, "Bandingkan semua bilangan, cari yang paling besar.", f"{max(xs)} adalah yang terbesar.")

    def smallest():
        xs = R.sample(range(1, 21), 4)
        return mk("Bilangan yang paling kecil adalah ...", min(xs), xs, "Bandingkan semua bilangan, cari yang paling kecil.", f"{min(xs)} adalah yang terkecil.")

    def count():
        n = R.randint(3, 10)
        e = R.choice(['🍎', '⭐', '🐟', '🎈', '🌸', '🐥'])
        return num("Ada berapa banyak gambar ini?\n" + ' '.join([e] * n), n, [n - 1, n + 1], "Hitung satu per satu dengan jarimu.", f"Ada {n} gambar.")

    def seq():
        s = R.randint(1, 14)
        return num(f"Lanjutkan: {s}, {s + 1}, {s + 2}, ...", s + 3, [s + 4, s + 2], "Setiap bilangan bertambah 1.", f"Setelah {s + 2} adalah {s + 3}.")

    def between():
        a = R.randint(1, 18)
        return num(f"Bilangan di antara {a} dan {a + 2} adalah ...", a + 1, [a, a + 2], "Cari bilangan yang ada di tengah-tengah.", f"{a}, {a + 1}, {a + 2} → di tengah adalah {a + 1}.")
    add("Mengenal Bilangan 1–20", "Menghitung, membandingkan, dan mengurutkan bilangan sampai 20.", 1, [after, before, biggest, smallest, count, seq, between])

    # 2. Bilangan sampai 100
    def after2():
        a = R.randint(10, 98)
        return num(f"Bilangan setelah {a} adalah ...", a + 1, [a - 1, a + 10], f"Tambah 1 dari {a}.", f"{a} + 1 = {a + 1}.")

    def before2():
        a = R.randint(11, 99)
        return num(f"Bilangan sebelum {a} adalah ...", a - 1, [a + 1, a - 10], f"Kurang 1 dari {a}.", f"{a} − 1 = {a - 1}.")

    def skip10():
        s = R.randint(1, 5) * 10
        return num(f"Lanjutkan: {s}, {s + 10}, {s + 20}, ...", s + 30, [s + 25, s + 40], "Bilangannya bertambah 10 setiap kali.", f"{s + 20} + 10 = {s + 30}.", grade=2)

    def skip5():
        s = R.randint(1, 5) * 5
        return num(f"Lanjutkan: {s}, {s + 5}, {s + 10}, ...", s + 15, [s + 14, s + 20], "Bilangannya bertambah 5 setiap kali.", f"{s + 10} + 5 = {s + 15}.", grade=2)

    def skip2():
        s = R.randint(1, 8) * 2
        return num(f"Lanjutkan: {s}, {s + 2}, {s + 4}, ...", s + 6, [s + 5, s + 8], "Bilangannya bertambah 2 setiap kali.", f"{s + 4} + 2 = {s + 6}.", grade=2)

    def tens_count():
        t = R.randint(2, 9)
        return num(f"{t} ikat lidi, tiap ikat berisi 10 lidi.\nJumlah lidi ada ... batang.", t * 10, [t, t * 10 + 10, t + 10], "Hitung loncat 10, 20, 30, ...", f"{t} × 10 = {t * 10}.", grade=2)
    add("Bilangan sampai 100", "Membaca, mengurutkan, dan menghitung loncat bilangan sampai 100.", 2, [after2, before2, skip10, skip5, skip2, tens_count])

    # 3. Tambah sampai 20
    def add20():
        a = R.randint(1, 12); b = R.randint(1, 20 - a)
        return num(f"{a} + {b} = ...", a + b, [a + b + 1, a + b - 1, abs(a - b)], f"Mulai dari {a}, lalu hitung maju {b} kali.", f"{a} + {b} = {a + b}.")

    def add20miss():
        a = R.randint(1, 12); b = R.randint(1, 20 - a)
        return num(f"{a} + ... = {a + b}", b, [a + b, a], f"Berapa yang ditambahkan ke {a} agar menjadi {a + b}?", f"{a + b} − {a} = {b}.")

    def add20story():
        n = name(); t, _ = thing(); a = R.randint(2, 10); b = R.randint(1, 20 - a)
        return num(f"{n} punya {a} {t}. Lalu ia diberi {b} {t} lagi.\nSekarang {n} punya ... {t}.", a + b, [a, b], "Digabung, jadi ditambah.", f"{a} + {b} = {a + b}.")

    def add20sum():
        a = R.randint(3, 12); b = R.randint(2, 20 - a)
        return num(f"Jumlah dari {a} dan {b} adalah ...", a + b, [a + b + 1, abs(a - b)], "Jumlah artinya ditambah.", f"{a} + {b} = {a + b}.")

    def doubles():
        a = R.randint(2, 10)
        return num(f"{a} + {a} = ...", a * 2, [a * 2 + 1, a * 2 - 1, a], f"Hitung maju {a} dari {a}.", f"{a} + {a} = {a * 2}.")
    add("Menambah sampai 20", "Penjumlahan bilangan sampai 20, termasuk soal cerita.", 1, [add20, add20miss, add20story, add20sum, doubles])

    # 4. Kurang sampai 20
    def sub20():
        a = R.randint(5, 20); b = R.randint(1, a - 1)
        return num(f"{a} − {b} = ...", a - b, [a - b + 1, a - b - 1, a + b], f"Mulai dari {a}, hitung mundur {b} kali.", f"{a} − {b} = {a - b}.")

    def sub20miss():
        a = R.randint(6, 20); b = R.randint(1, a - 1)
        return num(f"{a} − ... = {a - b}", b, [a - b, a], f"Berapa yang diambil dari {a} sehingga tersisa {a - b}?", f"{a} − {b} = {a - b}.")

    def sub20story():
        n = name(); t, _ = thing(); a = R.randint(6, 20); b = R.randint(1, a - 1)
        return num(f"{n} punya {a} {t}. Ia memberikan {b} {t} kepada temannya.\nSekarang {n} punya ... {t}.", a - b, [a + b, b], "Diberikan berarti berkurang.", f"{a} − {b} = {a - b}.")

    def sub20diff():
        a = R.randint(8, 20); b = R.randint(2, a - 2)
        return num(f"Selisih dari {a} dan {b} adalah ...", a - b, [a + b, a - b + 1], "Selisih artinya dikurangi.", f"{a} − {b} = {a - b}.")

    def sub10():
        a = R.randint(2, 10)
        return num(f"10 − {a} = ...", 10 - a, [a, 10 - a + 1, 10 - a - 1 if 10 - a > 1 else 12], f"Berapa lagi dari {a} untuk sampai 10?", f"10 − {a} = {10 - a}.")
    add("Mengurang sampai 20", "Pengurangan bilangan sampai 20, termasuk soal cerita.", 1, [sub20, sub20miss, sub20story, sub20diff, sub10])

    # 5. Tambah sampai 100
    def add100():
        a = R.randint(11, 85); b = R.randint(11, 100 - a)
        return num(f"{a} + {b} = ...", a + b, [a + b + 10, a + b - 10, a + b + 1], "Tambahkan puluhan dulu, lalu satuan.", f"{a} + {b} = {a + b}.", grade=2, p_input=0.3)

    def add100miss():
        a = R.randint(11, 70); b = R.randint(11, 100 - a)
        return num(f"{a} + ... = {a + b}", b, [a + b, a, b + 10], f"Hitung {a + b} − {a}.", f"{a + b} − {a} = {b}.", grade=2, p_input=0.3)

    def add100story():
        n = name(); t, _ = thing(); a = R.randint(20, 60); b = R.randint(11, 100 - a)
        return num(f"{n} memiliki {a} {t}. Ibu memberinya {b} {t} lagi.\nJumlah {t} {n} sekarang ... buah.", a + b, [a + b + 10, a + b - 10], "Gabungkan dengan penjumlahan.", f"{a} + {b} = {a + b}.", grade=2)

    def add100tens():
        a = R.randint(1, 5) * 10; b = R.randint(1, 5) * 10
        return num(f"{a} + {b} = ...", a + b, [a + b + 10, a + b - 10, a + b + 5], "Tambahkan puluhannya saja.", f"{a // 10} puluh + {b // 10} puluh = {(a + b) // 10} puluh = {a + b}.", grade=2)

    def add100three():
        a, b, c = R.randint(5, 30), R.randint(5, 30), R.randint(5, 30)
        return num(f"{a} + {b} + {c} = ...", a + b + c, [a + b + c + 10, a + b + c - 10], "Jumlahkan dua bilangan dulu, lalu tambah yang ketiga.", f"{a} + {b} = {a + b}; {a + b} + {c} = {a + b + c}.", grade=2, p_input=0.3)
    add("Tambah sampai 100", "Penjumlahan bilangan dua angka, termasuk menyimpan.", 2, [add100, add100miss, add100story, add100tens, add100three])

    # 6. Kurang sampai 100
    def sub100():
        a = R.randint(30, 99); b = R.randint(11, a - 5)
        return num(f"{a} − {b} = ...", a - b, [a - b + 10, a - b - 10, a - b + 1], "Kurangkan puluhan dulu, lalu satuan.", f"{a} − {b} = {a - b}.", grade=2, p_input=0.3)

    def sub100miss():
        a = R.randint(30, 99); b = R.randint(11, a - 5)
        return num(f"{a} − ... = {a - b}", b, [a - b, a, b + 10], f"Hitung {a} − {a - b}.", f"{a} − {a - b} = {b}.", grade=2, p_input=0.3)

    def sub100story():
        n = name(); t, _ = thing(); a = R.randint(40, 99); b = R.randint(11, a - 10)
        return num(f"Ada {a} {t} di keranjang. {n} mengambil {b} {t}.\nSisa {t} di keranjang ... buah.", a - b, [a + b, a - b + 10], "Diambil berarti dikurangi.", f"{a} − {b} = {a - b}.", grade=2)

    def sub100tens():
        a = R.randint(4, 10) * 10; b = R.randint(1, a // 10 - 1) * 10
        return num(f"{a} − {b} = ...", a - b, [a - b + 10, a - b - 10, a + b], "Kurangkan puluhannya saja.", f"{a // 10} puluh − {b // 10} puluh = {(a - b) // 10} puluh = {a - b}.", grade=2)

    def sub100diff():
        a = R.randint(50, 99); b = R.randint(20, a - 10)
        return num(f"Selisih {a} dan {b} adalah ...", a - b, [a + b, a - b - 10], "Kurangi bilangan besar dengan bilangan kecil.", f"{a} − {b} = {a - b}.", grade=2, p_input=0.3)
    add("Kurang sampai 100", "Pengurangan bilangan dua angka, termasuk meminjam.", 2, [sub100, sub100miss, sub100story, sub100tens, sub100diff])

    # 7. Nilai tempat
    def tens():
        n = R.randint(11, 99)
        return num(f"Angka puluhan dari bilangan {n} adalah ...", n // 10, [n % 10, n], "Angka di sebelah kiri adalah puluhan.", f"{n} = {n // 10} puluh + {n % 10} satuan.", grade=1)

    def ones():
        n = R.randint(11, 99)
        return num(f"Angka satuan dari bilangan {n} adalah ...", n % 10, [n // 10, n], "Angka di sebelah kanan adalah satuan.", f"{n} = {n // 10} puluh + {n % 10} satuan.", grade=1)

    def compose():
        t, s = R.randint(1, 9), R.randint(0, 9)
        return num(f"{t} puluh + {s} satuan = ...", 10 * t + s, [t + s, 10 * s + t if 10 * s + t != 10 * t + s else 10 * t + s + 1], "1 puluh sama dengan 10.", f"{t} puluh = {10 * t}, ditambah {s} = {10 * t + s}.", grade=2)

    def expanded():
        n = R.randint(11, 99)
        return num(f"{n // 10 * 10} + {n % 10} = ...", n, [n + 10, n - 10 if n > 10 else n + 11, (n % 10) * 10 + n // 10 if (n % 10) * 10 + n // 10 != n else n + 1], "Gabungkan puluhan dan satuan.", f"{n // 10 * 10} + {n % 10} = {n}.", grade=2, p_input=0.3)

    def decompose():
        n = R.randint(11, 99)
        return num(f"{n} = ... puluh + {n % 10} satuan", n // 10, [n % 10, n // 10 + 1], "Angka kiri menunjukkan banyak puluhan.", f"{n} = {n // 10} puluh + {n % 10} satuan.", grade=2)
    add("Puluhan dan Satuan", "Nilai tempat: puluhan dan satuan.", 2, [tens, ones, compose, expanded, decompose])

    # 8. Ganjil genap
    def evenq():
        ev = R.choice(range(10, 99, 2)); od = R.sample(range(11, 99, 2), 3)
        return mk("Manakah bilangan genap?", ev, od + [ev], "Bilangan genap berakhir 0, 2, 4, 6, atau 8.", f"{ev} berakhir {ev % 10}, jadi genap.", grade=2)

    def oddq():
        od = R.choice(range(11, 99, 2)); ev = R.sample(range(10, 99, 2), 3)
        return mk("Manakah bilangan ganjil?", od, ev + [od], "Bilangan ganjil berakhir 1, 3, 5, 7, atau 9.", f"{od} berakhir {od % 10}, jadi ganjil.", grade=2)

    def next_even():
        a = R.randint(1, 20) * 2
        return num(f"Bilangan genap setelah {a} adalah ...", a + 2, [a + 1, a + 3], "Bilangan genap bertambah 2.", f"{a} + 2 = {a + 2}.", grade=2)

    def next_odd():
        a = R.randint(1, 20) * 2 - 1
        return num(f"Bilangan ganjil setelah {a} adalah ...", a + 2, [a + 1, a + 3], "Bilangan ganjil bertambah 2.", f"{a} + 2 = {a + 2}.", grade=2)

    def parity():
        n = R.randint(1, 50)
        ans = 'Genap' if n % 2 == 0 else 'Ganjil'
        return mk(f"Bilangan {n} termasuk bilangan ...", ans, ['Genap', 'Ganjil', 'Belum tahu'], "Lihat angka satuannya.", f"{n} adalah bilangan {ans.lower()}.", grade=2)
    add("Ganjil dan Genap", "Mengenal bilangan ganjil dan genap.", 2, [evenq, oddq, next_even, next_odd, parity])

    # 9. Membandingkan
    def compare():
        a, b = R.sample(range(10, 100), 2)
        return choice("Manakah bilangan yang lebih besar?", max(a, b), [a, b, 'Sama besar'], "Bandingkan angka puluhannya dulu.", f"{max(a, b)} lebih besar dari {min(a, b)}.", grade=1)

    def compare_small():
        a, b = R.sample(range(10, 100), 2)
        return choice("Manakah bilangan yang lebih kecil?", min(a, b), [a, b, 'Sama besar'], "Bandingkan angka puluhannya dulu.", f"{min(a, b)} lebih kecil dari {max(a, b)}.", grade=1)

    def sign():
        a, b = R.randint(5, 60), R.randint(5, 60)
        if R.random() < .2:
            b = a
        ans = '>' if a > b else '<' if a < b else '='
        return choice(f"Tanda yang tepat: {a} ... {b}", ans, ['>', '<', '='], "> berarti lebih besar, < berarti lebih kecil.", f"{a} {ans} {b}.", grade=1)

    def order_asc():
        xs = sorted(R.sample(range(10, 100), 3))
        wrongs = [f"{xs[2]}, {xs[1]}, {xs[0]}", f"{xs[1]}, {xs[0]}, {xs[2]}", f"{xs[0]}, {xs[2]}, {xs[1]}"]
        sh = xs[:]; R.shuffle(sh)
        return choice(f"Urutan dari yang terkecil: {', '.join(map(str, sh))}", f"{xs[0]}, {xs[1]}, {xs[2]}", wrongs, "Mulai dari bilangan yang paling kecil.", f"Urutannya {xs[0]}, {xs[1]}, {xs[2]}.", grade=2)

    def order_desc():
        xs = sorted(R.sample(range(10, 100), 3), reverse=True)
        wrongs = [f"{xs[2]}, {xs[1]}, {xs[0]}", f"{xs[1]}, {xs[0]}, {xs[2]}", f"{xs[0]}, {xs[2]}, {xs[1]}"]
        sh = xs[:]; R.shuffle(sh)
        return choice(f"Urutan dari yang terbesar: {', '.join(map(str, sh))}", f"{xs[0]}, {xs[1]}, {xs[2]}", wrongs, "Mulai dari bilangan yang paling besar.", f"Urutannya {xs[0]}, {xs[1]}, {xs[2]}.", grade=2)
    add("Membandingkan Bilangan", "Lebih besar, lebih kecil, sama dengan, dan mengurutkan.", 2, [compare, compare_small, sign, order_asc, order_desc])

    # 10. Cerita
    def story_add():
        n = name(); t, _ = thing(); a = R.randint(10, 50); b = R.randint(10, 50)
        return num(f"{n} punya {a} {t}. Adiknya punya {b} {t}.\nJumlah {t} mereka ... buah.", a + b, [a + b + 10, a + b - 10, abs(a - b)], "Gabungkan dengan penjumlahan.", f"{a} + {b} = {a + b}.", grade=2)

    def story_sub():
        n = name(); t, _ = thing(); a = R.randint(40, 99); b = R.randint(10, 39)
        return num(f"{n} punya {a} {t}. Sebanyak {b} {t} dimakan.\nSisa {t} ... buah.", a - b, [a + b, a - b + 10], "Dimakan berarti dikurangi.", f"{a} − {b} = {a - b}.", grade=2)

    def story_more():
        n = name(); t, _ = thing(); a = R.randint(20, 50); b = R.randint(5, 19)
        return num(f"{n} punya {a} {t}. Temannya punya {b} {t} lebih sedikit.\nTeman {n} punya ... {t}.", a - b, [a + b, a - b + 10], "Lebih sedikit berarti dikurangi.", f"{a} − {b} = {a - b}.", grade=2)

    def story_buy():
        n = name(); a = R.randint(2, 9) * 100; b = R.randint(1, 4) * 100
        return num(f"{n} membawa uang Rp{idn(a + b)}. Ia membeli buku seharga Rp{idn(a)}.\nSisa uang {n} Rp... ", b, [a, a + b, b + 100], "Dibelanjakan berarti dikurangi.", f"{idn(a + b)} − {idn(a)} = {idn(b)}.", grade=2)

    def story_total():
        n = name(); a = R.randint(1, 5) * 100; b = R.randint(1, 5) * 100
        return num(f"{n} membeli pensil Rp{idn(a)} dan penghapus Rp{idn(b)}.\nJumlah yang dibayar Rp...", a + b, [a, b, a + b + 100], "Harga digabung, jadi ditambah.", f"{idn(a)} + {idn(b)} = {idn(a + b)}.", grade=2)
    add("Cerita Tambah Kurang", "Soal cerita penjumlahan dan pengurangan dalam kehidupan sehari-hari.", 2, [story_add, story_sub, story_more, story_buy, story_total])
    return M


def times_tpls(tabs, grade):
    def mul():
        a = R.choice(tabs); b = R.randint(1, 10)
        if R.random() < .5 and a != 10:
            a, b = b, a
        return num(f"{a} × {b} = ...", a * b, [a * b + a, a * b - a if a * b - a > 0 else a * b + 2, a + b], f"Hitung loncat: {a} sebanyak {b} kali.", f"{a} × {b} = {a * b}.", grade=grade, p_input=0.2)

    def miss():
        a = R.choice(tabs); b = R.randint(2, 10)
        return num(f"{a} × ... = {a * b}", b, [b + 1, b - 1, a], f"{a * b} ÷ {a} = ?", f"{a} × {b} = {a * b}.", grade=grade, p_input=0.2)

    def story():
        n = name(); t, _ = thing(); k = R.randint(2, 9); a = R.choice(tabs)
        return num(f"{n} punya {k} kantong. Tiap kantong berisi {a} {t}.\nSemua {t} ada ... buah.", k * a, [k + a, k * a + a], "Banyak kantong × isi tiap kantong.", f"{k} × {a} = {k * a}.", grade=grade)

    def repeated():
        a = R.choice(tabs); k = R.randint(3, 6)
        ans = f"{k} × {a}"
        return choice(" + ".join([str(a)] * k) + " sama dengan ...", ans, [f"{k + 1} × {a}", f"{a} × {a}", f"{k} × {k}", f"{a} × {k + 2}"], f"Ada {k} bilangan {a} yang dijumlahkan.", f"{k} kali {a}, ditulis {ans}.", grade=grade)

    def fact():
        a = R.choice(tabs); b = R.randint(2, 10)
        return num(f"Jika {a} × {b} = {a * b}, maka {b} × {a} = ...", a * b, [a * b + 1, a + b], "Urutan perkalian boleh ditukar.", f"{b} × {a} = {a * b}.", grade=grade)
    return [mul, miss, story, repeated, fact]


def region2():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))

    # 1. Loncat hitung
    def skipc():
        d = R.choice([2, 3, 4, 5, 10]); s = d * R.randint(1, 3)
        return num(f"Hitung loncat {d}: {s}, {s + d}, {s + 2 * d}, ...", s + 3 * d, [s + 3 * d + 1, s + 3 * d - 1, s + 4 * d], f"Tambahkan {d} setiap kali.", f"{s + 2 * d} + {d} = {s + 3 * d}.", grade=2)

    def skipmiss():
        d = R.choice([2, 5, 10]); s = d * R.randint(1, 3)
        return num(f"Hitung loncat {d}: {s}, ..., {s + 2 * d}", s + d, [s + d + 1, s + d - 1, s + 2 * d], f"Tambahkan {d} dari {s}.", f"{s} + {d} = {s + d}.", grade=2)

    def hops():
        n = name(); d = R.choice([2, 3, 5]); k = R.randint(3, 5)
        return num(f"Katak melompat {d} langkah setiap lompatan. Ia melompat {k} kali.\nJumlah langkahnya ... langkah.", d * k, [d + k, d * k + d], f"Hitung loncat {d} sebanyak {k} kali.", f"{d} × {k} = {d * k}.", grade=2)

    def pairs():
        k = R.randint(2, 8)
        return num(f"Ada {k} pasang sepatu.\nJumlah sepatu seluruhnya ... buah.", 2 * k, [k, 2 * k + 2, k + 2], "1 pasang berisi 2 sepatu. Hitung loncat 2.", f"{k} × 2 = {2 * k}.", grade=2)

    def legs():
        k = R.randint(2, 7)
        return num(f"Seekor ayam punya 2 kaki. {k} ekor ayam punya ... kaki.", 2 * k, [k, 2 * k + 2, k + 2], "Hitung loncat 2 sebanyak banyak ayam.", f"{k} × 2 = {2 * k}.", grade=2)
    add("Hitung Loncat", "Hitung loncat 2, 3, 4, 5, dan 10.", 2, [skipc, skipmiss, hops, pairs, legs])

    # 2. Penjumlahan berulang
    def rep_sum():
        a = R.randint(2, 5); k = R.randint(3, 5)
        return num(" + ".join([str(a)] * k) + " = ...", a * k, [a * k + 1, a * k - 1, a + k], "Jumlahkan satu per satu.", f"{a} dikali {k} = {a * k}.", grade=2)

    def rep_to_mul():
        a = R.randint(2, 5); k = R.randint(3, 5)
        ans = f"{k} × {a}"
        return choice(" + ".join([str(a)] * k) + " sama dengan ...", ans, [f"{k + 1} × {a}", f"{a} × {a + 1}", f"{k} × {k}"], f"Ada {k} bilangan {a} dijumlahkan.", f"{k} kali {a}, ditulis {ans}.", grade=2)

    def mul_to_rep():
        a = R.randint(2, 5); k = R.randint(3, 5)
        ans = " + ".join([str(a)] * k)
        wrong = [" + ".join([str(a)] * (k + 1)), " + ".join([str(k)] * a), " + ".join([str(a)] * (k - 1))]
        return choice(f"{k} × {a} sama dengan ...", ans, wrong, f"Tulis {a} sebanyak {k} kali.", f"{k} × {a} = {ans}.", grade=2)

    def groups():
        n = name(); t, _ = thing(); g = R.randint(2, 5); k = R.randint(2, 5)
        return num(f"Ada {g} piring. Tiap piring berisi {k} {t}.\nJumlah {t} semuanya ... buah.", g * k, [g + k, g * k + k], "Jumlahkan isi tiap piring berulang-ulang.", f"{g} × {k} = {g * k}.", grade=2)

    def wheels():
        k = R.randint(2, 6)
        return num(f"Satu sepeda punya 2 roda. {k} sepeda punya ... roda.", 2 * k, [k, 2 * k + 2], "Jumlahkan 2 sebanyak jumlah sepeda.", f"{k} × 2 = {2 * k}.", grade=2)
    add("Penjumlahan Berulang", "Perkalian sebagai penjumlahan berulang.", 2, [rep_sum, rep_to_mul, mul_to_rep, groups, wheels])

    add("Perkalian 2", "Menghafal perkalian dua.", 2, times_tpls([2], 2))
    add("Perkalian 3", "Menghafal perkalian tiga.", 2, times_tpls([3], 2))
    add("Perkalian 4", "Menghafal perkalian empat.", 2, times_tpls([4], 2))
    add("Perkalian 5", "Menghafal perkalian lima.", 2, times_tpls([5], 2))
    add("Perkalian 10", "Menghafal perkalian sepuluh.", 2, times_tpls([10], 2))

    # 8. Membagi rata
    def share():
        n = name(); t, _ = thing(); k = R.randint(2, 5); q = R.randint(2, 6)
        return num(f"{n} membagi {k * q} {t} sama banyak kepada {k} teman.\nTiap teman mendapat ... {t}.", q, [k * q - k, q + 1, k], "Dibagi rata berarti pembagian.", f"{k * q} ÷ {k} = {q}.", grade=2)

    def share2():
        q = R.randint(2, 9)
        return num(f"{2 * q} ÷ 2 = ...", q, [q + 1, q - 1, 2 * q], "Bagi dua sama banyak.", f"{q} + {q} = {2 * q}, jadi {2 * q} ÷ 2 = {q}.", grade=2, p_input=0.2)

    def share5():
        q = R.randint(2, 9)
        return num(f"{5 * q} ÷ 5 = ...", q, [q + 1, q - 1, 5], "Ingat perkalian 5.", f"5 × {q} = {5 * q}.", grade=2, p_input=0.2)

    def share10():
        q = R.randint(2, 9)
        return num(f"{10 * q} ÷ 10 = ...", q, [q + 1, q * 10, 10], "Coret satu nol.", f"{10 * q} ÷ 10 = {q}.", grade=2, p_input=0.2)

    def groups_n():
        n = name(); t, _ = thing(); a = R.randint(2, 5); b = R.randint(2, 6)
        return num(f"{n} punya {a * b} {t}. Tiap kantong diisi {a} {t}.\nBanyak kantong yang dibutuhkan ... kantong.", b, [a, b + 1], "Berapa kelompok yang berisi sama banyak?", f"{a * b} ÷ {a} = {b}.", grade=2)
    add("Membagi Rata", "Pembagian sebagai membagi sama rata.", 2, [share, share2, share5, share10, groups_n])

    # 9. Kebalikan
    def fam():
        a = R.randint(2, 5); b = R.randint(2, 9)
        return num(f"Jika {a} × {b} = {a * b}, maka {a * b} ÷ {a} = ...", b, [a, a * b], "Perkalian dan pembagian saling berkebalikan.", f"{a * b} ÷ {a} = {b}.", grade=2)

    def divmiss():
        a = R.randint(2, 5); b = R.randint(2, 9)
        return num(f"{a * b} ÷ ... = {b}", a, [b, a + 1], f"{b} × ... = {a * b}.", f"{a * b} ÷ {a} = {b}.", grade=2, p_input=0.2)

    def divq():
        a = R.choice([2, 3, 4, 5, 10]); b = R.randint(2, 10)
        return num(f"{a * b} ÷ {a} = ...", b, [b + 1, b - 1, a], f"Ingat: {a} × ... = {a * b}.", f"{a} × {b} = {a * b}, jadi {a * b} ÷ {a} = {b}.", grade=2, p_input=0.2)

    def check():
        a = R.randint(2, 5); b = R.randint(2, 9)
        return num(f"Jika {a * b} ÷ {a} = {b}, maka {a} × {b} = ...", a * b, [a + b, a * b + a], "Kalikan kembali untuk mengecek.", f"{a} × {b} = {a * b}.", grade=2)

    def fam2():
        a = R.randint(2, 5); b = R.randint(2, 9)
        ans = f"{a * b} ÷ {b} = {a}"
        return choice(f"Pasangan dari {a} × {b} = {a * b} adalah ...", ans, [f"{a * b} ÷ {a * b} = 1", f"{a} ÷ {b} = {a * b}", f"{a * b} ÷ {a + b} = {a}"], "Hasil kali dibagi salah satu faktornya.", f"{ans}.", grade=2)
    add("Kebalikan Perkalian", "Hubungan perkalian dan pembagian.", 2, [fam, divmiss, divq, check, fam2])

    # 10. Cerita
    def s_mul():
        n = name(); t, _ = thing(); k = R.choice([2, 3, 4, 5, 10]); b = R.randint(2, 6)
        return num(f"{n} membeli {b} bungkus. Tiap bungkus berisi {k} {t}.\nSemua {t} ada ... buah.", k * b, [k + b, k * b + k], "Banyak bungkus × isi tiap bungkus.", f"{b} × {k} = {k * b}.", grade=2)

    def s_div():
        n = name(); t, _ = thing(); k = R.choice([2, 3, 4, 5]); b = R.randint(2, 6)
        return num(f"{n} membagi {k * b} {t} kepada {k} adik sama banyak.\nTiap adik mendapat ... {t}.", b, [k * b - k, b + 1], "Dibagi sama banyak berarti pembagian.", f"{k * b} ÷ {k} = {b}.", grade=2)

    def s_legs():
        k = R.randint(2, 6)
        return num(f"Seekor kucing punya 4 kaki. {k} ekor kucing punya ... kaki.", 4 * k, [k + 4, 4 * k + 4, 2 * k], "Hitung loncat 4.", f"{k} × 4 = {4 * k}.", grade=2)

    def s_money():
        k = R.randint(2, 6); p = R.choice([2, 5, 10]) * 100
        return num(f"Satu permen harganya Rp{idn(p)}. Harga {k} permen Rp...", k * p, [p + k * 100, k * p + p], "Kalikan harga dengan banyak permen.", f"{k} × {idn(p)} = {idn(k * p)}.", grade=2)

    def s_two():
        n = name(); k = R.choice([2, 5]); b = R.randint(2, 5); c = R.randint(1, 5)
        return num(f"{n} punya {b} kantong berisi {k} kelereng. Ia mendapat {c} kelereng lagi.\nJumlah kelereng sekarang ... butir.", k * b + c, [k * b, k * b + c + 1, k + b + c], "Kalikan dulu, lalu tambah.", f"{b} × {k} = {k * b}; {k * b} + {c} = {k * b + c}.", grade=2)
    add("Cerita Kali Bagi", "Soal cerita perkalian dan pembagian.", 2, [s_mul, s_div, s_legs, s_money, s_two])
    return M
