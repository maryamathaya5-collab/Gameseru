"""Kelas 1 — Wilayah 1 (Desa Angka: perkenalan matematika) dan Wilayah 2 (Hutan Logika)."""
from g1_common import *


def region1():
    """Desa Angka — Perkenalan Matematika: mengenal bilangan, membandingkan, tambah, kurang."""
    M = []

    def add(title, desc, tpls):
        M.append(dict(title=title, desc=desc, grade=1, tpls=tpls))

    # 1 ---- Menghitung benda
    def count_things():
        nm, e = R.choice(COUNTABLE); n = R.randint(1, 10)
        return ch(f"Ada berapa {nm}?\n{row(e, n)}", n, "Tunjuk gambarnya satu per satu sambil menghitung.", f"Ada {n} {nm}.", cap=10)

    def count_two():
        (n1, e1), (n2, e2) = R.sample(COUNTABLE, 2); a, b = R.randint(1, 6), R.randint(1, 6)
        k = R.choice([0, 1]); nm, ans = (n1, a) if k == 0 else (n2, b)
        return ch(f"{row(e1, a)}\n{row(e2, b)}\nAda berapa {nm}?", ans, "Hitung hanya gambar yang ditanyakan.", f"Ada {ans} {nm}.", cap=10)

    def word2digit():
        n = R.randint(1, 10)
        return pk(f"Angka berapa yang artinya \"{NUM_WORDS[n]}\"?", n, [x for x in range(1, 11)], "Baca kata lalu cari angkanya.", f"{NUM_WORDS[n].capitalize()} ditulis {n}.", n_opts=3)

    def digit2word():
        n = R.randint(1, 10)
        return pk(f"Angka {n} dibaca ...", NUM_WORDS[n], [NUM_WORDS[x] for x in range(1, 11)], "Ucapkan angkanya pelan-pelan.", f"{n} dibaca {NUM_WORDS[n]}.", n_opts=3)
    add("Menghitung Benda", "Menghitung banyak benda 1–10 dan membaca angka.", [count_things, count_things, count_two, word2digit, digit2word])

    # 2 ---- Mengenal bilangan 1–10
    def after():
        a = R.randint(1, 9)
        return ch(f"Setelah angka {a} adalah angka ...", a + 1, f"Hitung maju satu dari {a}.", f"{a}, {a + 1}.", cap=10)

    def before():
        a = R.randint(2, 10)
        return ch(f"Sebelum angka {a} adalah angka ...", a - 1, f"Hitung mundur satu dari {a}.", f"{a - 1}, {a}.", cap=10)

    def between():
        a = R.randint(1, 8)
        return ch(f"Angka di antara {a} dan {a + 2} adalah ...", a + 1, "Cari angka yang ada di tengah.", f"{a}, {a + 1}, {a + 2}.", cap=10)

    def missing_seq():
        s = R.randint(1, 6); k = R.randint(1, 3)
        seq = [str(s + i) for i in range(5)]; ans = s + k; seq[k] = '❓'
        return ch("Isi yang kosong:\n" + ', '.join(seq), ans, "Angkanya naik satu-satu.", f"Yang hilang adalah {ans}.", cap=10)
    add("Mengenal Bilangan 1–10", "Angka sebelum, sesudah, dan di antara.", [after, before, between, missing_seq, word2digit, digit2word])

    # 3 ---- Membandingkan
    def more_group():
        (n1, e1), (n2, e2) = R.sample(COUNTABLE, 2)
        a = R.randint(1, 8); b = R.randint(1, 8)
        ga, gb = row(e1, a), row(e2, b)
        ans = ga if a > b else gb if b > a else 'Sama banyak'
        return pk(f"Mana yang lebih banyak?\n{ga}\n{gb}", ans, [ga, gb, 'Sama banyak'], "Hitung kedua kelompok, lalu bandingkan.", f"{a} dan {b}.", n_opts=3) if a != b else ch(f"Ada berapa {n1}?\n{ga}", a, cap=10)

    def bigger():
        a, b = R.sample(range(1, 21), 2)
        return pk(f"Mana angka yang lebih besar?", max(a, b), [a, b, 'Sama besar'], "Angka yang lebih besar punya nilai lebih banyak.", f"{max(a, b)} lebih besar dari {min(a, b)}.", n_opts=3)

    def smaller():
        a, b = R.sample(range(1, 21), 2)
        return pk(f"Mana angka yang lebih kecil?", min(a, b), [a, b, 'Sama besar'], "Angka yang lebih kecil nilainya lebih sedikit.", f"{min(a, b)} lebih kecil dari {max(a, b)}.", n_opts=3)

    def sign():
        a, b = R.randint(1, 15), R.randint(1, 15)
        ans = '>' if a > b else '<' if a < b else '='
        return pk(f"{a} ... {b}\nTanda yang tepat adalah ...", ans, ['<', '>', '='], "Mulut tanda > atau < menghadap ke angka yang lebih besar.", f"{a} {ans} {b}.", n_opts=3)

    def biggest3():
        xs = R.sample(range(1, 21), 3)
        return pk(f"Angka terbesar dari {xs[0]}, {xs[1]}, {xs[2]} adalah ...", max(xs), xs, "Bandingkan ketiganya.", f"{max(xs)} yang terbesar.", n_opts=3)
    add("Membandingkan Bilangan", "Lebih banyak, lebih besar, lebih kecil, dan tanda < > =.", [more_group, bigger, smaller, sign, biggest3])

    # 4 ---- Mengurutkan
    def order_up():
        xs = R.sample(range(1, 16), 3); s = sorted(xs)
        ans = ', '.join(map(str, s)); wr = [', '.join(map(str, s[::-1])), ', '.join(map(str, [s[1], s[0], s[2]]))]
        return pk(f"Urutkan dari yang KECIL ke yang BESAR:\n{', '.join(map(str, xs))}", ans, wr, "Mulai dari angka paling kecil.", ans + ".", n_opts=3)

    def order_down():
        xs = R.sample(range(1, 16), 3); s = sorted(xs, reverse=True)
        ans = ', '.join(map(str, s)); wr = [', '.join(map(str, s[::-1])), ', '.join(map(str, [s[0], s[2], s[1]]))]
        return pk(f"Urutkan dari yang BESAR ke yang KECIL:\n{', '.join(map(str, xs))}", ans, wr, "Mulai dari angka paling besar.", ans + ".", n_opts=3)

    def smallest():
        xs = R.sample(range(1, 21), 3)
        return pk(f"Angka paling kecil dari {xs[0]}, {xs[1]}, {xs[2]} adalah ...", min(xs), xs, "Cari angka yang nilainya paling sedikit.", f"{min(xs)} yang terkecil.", n_opts=3)

    def middle():
        xs = R.sample(range(1, 21), 3)
        return pk(f"Angka yang di tengah jika diurutkan dari {xs[0]}, {xs[1]}, {xs[2]} adalah ...", sorted(xs)[1], xs, "Urutkan dulu, lalu lihat yang di tengah.", f"Urutannya {', '.join(map(str, sorted(xs)))}.", n_opts=3)

    def next_in_order():
        s = R.randint(1, 14)
        return ch(f"Lanjutkan: {s}, {s + 1}, {s + 2}, ...", s + 3, "Angkanya naik satu-satu.", f"Setelah {s + 2} adalah {s + 3}.", cap=20)
    add("Mengurutkan Bilangan", "Mengurutkan bilangan dari kecil ke besar dan sebaliknya.", [order_up, order_down, smallest, middle, next_in_order])

    # 5 ---- Bilangan 11–20
    def teen_decomp():
        k = R.randint(1, 9)
        return ch(f"10 dan {k} menjadi ...", 10 + k, "10 ditambah satuan.", f"10 + {k} = {10 + k}.", cap=20)

    def teen_split():
        n = R.randint(11, 19)
        return ch(f"{n} = 10 + ...", n - 10, f"Berapa lagi dari 10 untuk menjadi {n}?", f"{n} = 10 + {n - 10}.", cap=10)

    def count_teen():
        nm, e = R.choice(COUNTABLE); n = R.randint(11, 20)
        return ch(f"Ada berapa {nm}?\n{row(e, n)}", n, "Baris pertama ada 10. Hitung sisanya.", f"10 + {n - 10} = {n}.", cap=20)

    def teen_word():
        n = R.randint(11, 20)
        return pk(f"Angka berapa yang artinya \"{NUM_WORDS[n]}\"?", n, list(range(11, 21)), "Belas artinya 10 lebih.", f"{NUM_WORDS[n].capitalize()} ditulis {n}.", n_opts=3)

    def teen_after():
        a = R.randint(10, 19)
        return ch(f"Setelah angka {a} adalah angka ...", a + 1, f"Hitung maju satu dari {a}.", f"{a}, {a + 1}.", cap=20)

    def teen_before():
        a = R.randint(12, 20)
        return ch(f"Sebelum angka {a} adalah angka ...", a - 1, f"Hitung mundur satu dari {a}.", f"{a - 1}, {a}.", cap=20)
    add("Bilangan 11–20", "Mengenal, membaca, dan menghitung bilangan 11 sampai 20.", [teen_decomp, teen_split, count_teen, teen_word, teen_after, teen_before])

    # 6 ---- Menambah sampai 10
    def add_pic():
        nm, e = R.choice(COUNTABLE); a = R.randint(1, 6); b = R.randint(1, 10 - a)
        return ch(f"{row(e, a)}  ➕  {row(e, b)}\nSemuanya ada ...", a + b, "Gabungkan, lalu hitung semuanya.", f"{a} + {b} = {a + b}.", cap=10)

    def add10():
        a = R.randint(1, 8); b = R.randint(1, 10 - a)
        return ch(f"{a} + {b} = ...", a + b, f"Mulai dari {a}, hitung maju {b}.", f"{a} + {b} = {a + b}.", cap=10, p_input=.15)

    def add10_miss():
        a = R.randint(1, 8); b = R.randint(1, 10 - a)
        return ch(f"{a} + ... = {a + b}", b, f"Berapa yang ditambah ke {a} supaya jadi {a + b}?", f"{a} + {b} = {a + b}.", cap=10)

    def add_zero():
        a = R.randint(1, 10)
        return ch(f"{a} + 0 = ...", a, "Ditambah nol, banyaknya tetap.", f"{a} + 0 = {a}.", cap=10)

    def add_swap():
        a, b = R.sample(range(1, 9), 2)
        return ch(f"{a} + {b} = {b} + ...", a, "Boleh ditukar tempat, hasilnya sama.", f"{a} + {b} = {b} + {a}.", cap=10)
    add("Menambah sampai 10", "Penjumlahan dengan hasil sampai 10.", [add_pic, add10, add10, add10_miss, add_zero, add_swap])

    # 7 ---- Mengurang sampai 10
    def sub_pic():
        nm, e = R.choice(COUNTABLE); a = R.randint(3, 10); b = R.randint(1, a - 1)
        return ch(f"{row(e, a)}\nDiambil {b}. Sisanya ...", a - b, f"{a} − {b}.", f"{a} − {b} = {a - b}.", cap=10)

    def sub10():
        a = R.randint(3, 10); b = R.randint(1, a - 1)
        return ch(f"{a} − {b} = ...", a - b, f"Mulai dari {a}, hitung mundur {b}.", f"{a} − {b} = {a - b}.", cap=10, p_input=.15)

    def sub10_miss():
        a = R.randint(4, 10); b = R.randint(1, a - 1)
        return ch(f"{a} − ... = {a - b}", b, f"Berapa yang diambil dari {a} supaya sisa {a - b}?", f"{a} − {b} = {a - b}.", cap=10)

    def sub_same():
        a = R.randint(1, 10)
        return ch(f"{a} − {a} = ...", 0, "Kalau semua diambil, tidak ada yang tersisa.", f"{a} − {a} = 0.", cap=5)

    def sub_zero():
        a = R.randint(1, 10)
        return ch(f"{a} − 0 = ...", a, "Tidak ada yang diambil.", f"{a} − 0 = {a}.", cap=10)
    add("Mengurang sampai 10", "Pengurangan dari bilangan sampai 10.", [sub_pic, sub10, sub10, sub10_miss, sub_same, sub_zero])

    # 8 ---- Menambah sampai 20
    def add20():
        a = R.randint(3, 15); b = R.randint(2, 20 - a)
        return ch(f"{a} + {b} = ...", a + b, f"Mulai dari {a}, hitung maju {b}.", f"{a} + {b} = {a + b}.", cap=20, p_input=.2)

    def add20_miss():
        a = R.randint(3, 14); b = R.randint(2, 20 - a)
        return ch(f"{a} + ... = {a + b}", b, f"Berapa lagi dari {a} untuk menjadi {a + b}?", f"{a} + {b} = {a + b}.", cap=20)

    def add_ten():
        k = R.randint(1, 10)
        return ch(f"10 + {k} = ...", 10 + k, "10 ditambah satuan.", f"10 + {k} = {10 + k}.", cap=20, p_input=.2)

    def doubles():
        a = R.randint(2, 10)
        return ch(f"{a} + {a} = ...", 2 * a, f"{a} dua kali.", f"{a} + {a} = {2 * a}.", cap=20)

    def bridge():
        a = R.randint(6, 9); b = R.randint(11 - a, 9)
        return ch(f"{a} + {b} = ...", a + b, f"Genapkan dulu {a} jadi 10.", f"{a} + {b} = {a + b}.", cap=20)
    add("Menambah sampai 20", "Penjumlahan dengan hasil sampai 20.", [add20, add20_miss, add_ten, doubles, bridge])

    # 9 ---- Mengurang sampai 20
    def sub20():
        a = R.randint(11, 20); b = R.randint(2, a - 1)
        return ch(f"{a} − {b} = ...", a - b, f"Mulai dari {a}, hitung mundur {b}.", f"{a} − {b} = {a - b}.", cap=20, p_input=.2)

    def sub20_miss():
        a = R.randint(11, 20); b = R.randint(2, a - 1)
        return ch(f"{a} − ... = {a - b}", b, f"Berapa yang diambil dari {a} supaya sisa {a - b}?", f"{a} − {b} = {a - b}.", cap=20)

    def sub_ten():
        a = R.randint(11, 20)
        return ch(f"{a} − 10 = ...", a - 10, "Kurangi 10 dari angka itu.", f"{a} − 10 = {a - 10}.", cap=10)

    def from_twenty():
        b = R.randint(2, 15)
        return ch(f"20 − {b} = ...", 20 - b, "Mulai dari 20, hitung mundur.", f"20 − {b} = {20 - b}.", cap=20, p_input=.2)

    def halves():
        h = R.randint(2, 10)
        return ch(f"{2 * h} − {h} = ...", h, f"Ambil setengahnya.", f"{2 * h} − {h} = {h}.", cap=20)
    add("Mengurang sampai 20", "Pengurangan dari bilangan sampai 20.", [sub20, sub20_miss, sub_ten, from_twenty, halves])

    # 10 --- Teman sepuluh & nol
    def ten_friend():
        a = R.randint(1, 9)
        return ch(f"{a} + ... = 10", 10 - a, f"Berapa lagi dari {a} untuk menjadi 10?", f"{a} + {10 - a} = 10.", cap=10)

    def ten_minus():
        a = R.randint(1, 9)
        return ch(f"10 − {a} = ...", 10 - a, f"Mulai dari 10, hitung mundur {a}.", f"10 − {a} = {10 - a}.", cap=10)

    def ten_pair():
        a = R.randint(1, 9); b = 10 - a
        wrongs = [f"{x} dan {y}" for x, y in [(a, b + 1), (a + 1, b + 1), (a - 1 if a > 1 else a + 2, b), (a + 2, b + 2)] if x + y != 10 and x > 0 and y > 0]
        return pk("Pasangan yang jumlahnya 10 adalah ...", f"{a} dan {b}", wrongs, "Jumlahkan kedua angka.", f"{a} + {b} = 10.", n_opts=3)

    def zero_add():
        a = R.randint(1, 10)
        return ch(f"0 + {a} = ...", a, "Nol tidak menambah apa-apa.", f"0 + {a} = {a}.", cap=10)

    def mix_review():
        if R.random() < .5:
            a = R.randint(2, 9); b = R.randint(1, 10 - a)
            return ch(f"{a} + {b} = ...", a + b, "", f"{a} + {b} = {a + b}.", cap=10)
        a = R.randint(4, 10); b = R.randint(1, a - 1)
        return ch(f"{a} − {b} = ...", a - b, "", f"{a} − {b} = {a - b}.", cap=10)
    add("Teman Sepuluh & Nol", "Pasangan bilangan 10 serta mengenal angka nol.", [ten_friend, ten_minus, ten_pair, zero_add, sub_same, mix_review])
    return M


# =====================================================================
def region2():
    """Hutan Logika — mengelompokkan, membedakan, membandingkan benda, benar/salah, teka-teki."""
    M = []
    TOPIC = 'logika'

    def add(title, desc, tpls):
        M.append(dict(title=title, desc=desc, grade=1, tpls=tpls))

    def opts_item(it):
        return f"{it[1]} {it[0]}"

    # 1 ---- Mana yang berbeda
    def odd_one():
        c1, c2, c3 = R.sample(list(CATS), 3)
        a = R.choice(CATS[c1]); b = R.choice(CATS[c2]); c = R.choice(CATS[c3]); pos = R.randrange(4)
        seq = [a[1]] * 4; seq[pos] = b[1]
        return pk("Mana yang berbeda?\n" + ' '.join(seq), b[1], [a[1], c[1]], "Cari gambar yang tidak sama dengan yang lain.", f"{b[1]} berbeda dari yang lain.", TOPIC)

    def odd_group():
        c1, c2 = R.sample(list(CATS), 2)
        g = R.sample(CATS[c1], 3); o = R.choice(CATS[c2]); lst = [x[1] for x in g] + [o[1]]; R.shuffle(lst)
        return mk("Mana yang TIDAK termasuk kelompoknya?\n" + ' '.join(lst), o[1], lst, "Tiga gambar sejenis, satu gambar beda jenis.", f"{o[1]} bukan {c1}.".replace('bukan ' + c1, 'beda jenis'), TOPIC, 1)

    def same_as():
        a, b, c = [x[1] for x in R.sample(COUNTABLE, 3)]
        return pk(f"Mana yang sama dengan {a}?", a, [b, c], "Cari gambar yang kembar.", f"{a} sama dengan {a}.", TOPIC)
    add("Mana yang Berbeda?", "Menemukan gambar yang berbeda dan yang sama.", [odd_one, odd_group, same_as])

    # 2 ---- Mengelompokkan
    def which_is():
        c = R.choice(list(CATS)); ans = R.choice(CATS[c])
        others = [R.choice(CATS[k]) for k in R.sample([k for k in CATS if k != c], 2)]
        return pk(f"Mana yang termasuk {c}?", opts_item(ans), [opts_item(o) for o in others], f"Pikirkan benda-benda yang termasuk {c}.", f"{ans[0].capitalize()} termasuk {c}.", TOPIC)

    def category_of():
        c = R.choice(list(CATS)); it = R.choice(CATS[c])
        return pk(f"{it[1]} {it[0].capitalize()} termasuk ...", c, [k for k in CATS if k != c], "Pikirkan kelompok yang cocok.", f"{it[0].capitalize()} termasuk {c}.", TOPIC)

    def odd_group2():
        return odd_group()
    add("Mengelompokkan Benda", "Hewan, buah, kendaraan, pakaian, dan tumbuhan.", [which_is, category_of, odd_group2])

    # 3 ---- Perbandingan sifat benda
    CMP = [
        ("Mana yang lebih besar?", "🐘 gajah", "🐜 semut"), ("Mana yang lebih kecil?", "🐜 semut", "🐘 gajah"),
        ("Mana yang lebih berat?", "🐘 gajah", "🐱 kucing"), ("Mana yang lebih ringan?", "🪶 bulu", "🪨 batu"),
        ("Mana yang lebih tinggi?", "🦒 jerapah", "🐰 kelinci"), ("Mana yang lebih pendek?", "🐰 kelinci", "🦒 jerapah"),
        ("Mana yang lebih panjang?", "🚂 kereta", "🚗 mobil"), ("Mana yang lebih cepat?", "✈️ pesawat", "🐢 kura-kura"),
        ("Mana yang lebih lambat?", "🐢 kura-kura", "🚗 mobil"), ("Mana yang lebih panas?", "☀️ matahari", "🧊 es batu"),
        ("Mana yang lebih dingin?", "🧊 es batu", "🔥 api"), ("Mana yang lebih banyak isinya?", "🪣 ember", "🥛 gelas"),
        ("Mana yang lebih berat?", "🚌 bus", "🚲 sepeda"), ("Mana yang lebih besar?", "🌳 pohon", "🌱 tunas"),
    ]

    def compare_things():
        q, r, w = R.choice(CMP)
        return pk(q, r, [w, 'Sama saja'], "Bayangkan kedua benda itu.", f"{r.split(' ', 1)[1].capitalize()} jawabannya.", TOPIC)
    add("Besar, Kecil, Berat, Ringan", "Membandingkan sifat benda: besar, tinggi, berat, cepat.", [compare_things])

    # 4 ---- Posisi
    POS = ['🐱', '🐶', '🐰', '🐸', '🐥', '🦊', '🐼', '🐷']

    def pos_row():
        es = R.sample(POS, 3); k = R.choice(['kiri', 'kanan', 'tengah'])
        ans = es[0] if k == 'kiri' else es[2] if k == 'kanan' else es[1]
        t = f"Yang paling {k} adalah ..." if k != 'tengah' else "Yang di tengah adalah ..."
        return pk(f"Lihat gambar:\n{' '.join(es)}\n{t}", ans, es, "Kiri ada di sebelah tangan kiri kita.", f"Jawabannya {ans}.", TOPIC)

    def pos_col():
        es = R.sample(POS, 3); k = R.choice(['atas', 'bawah', 'tengah'])
        ans = es[0] if k == 'atas' else es[2] if k == 'bawah' else es[1]
        t = f"Yang paling {k} adalah ..." if k != 'tengah' else "Yang di tengah adalah ..."
        return pk("Lihat gambar:\n" + '\n'.join(es) + f"\n{t}", ans, es, "Atas ada di bagian paling tinggi.", f"Jawabannya {ans}.", TOPIC)

    def pos_next():
        es = R.sample(POS, 4); i = R.randrange(4)
        if i == 0:
            k = R.choice(['kanan']); j = 1
        elif i == 3:
            k = 'kiri'; j = 2
        else:
            k = R.choice(['kiri', 'kanan']); j = i - 1 if k == 'kiri' else i + 1
        return pk(f"{' '.join(es)}\nDi sebelah {k} {es[i]} adalah ...", es[j], [e for e in es if e != es[j] and e != es[i]] + [es[i]], "Lihat gambar yang tepat di samping.", f"Jawabannya {es[j]}.", TOPIC)

    def pos_word():
        X = [("Sepatu dipakai di ...", "kaki", ["tangan", "kepala"]), ("Topi dipakai di ...", "kepala", ["kaki", "tangan"]),
             ("Kita melihat dengan ...", "mata", ["telinga", "hidung"]), ("Kita mendengar dengan ...", "telinga", ["mata", "mulut"]),
             ("Kita makan dengan ...", "mulut", ["telinga", "mata"]), ("Burung terbang di ...", "atas", ["bawah", "dalam tanah"]),
             ("Ikan hidup di ...", "air", ["pohon", "pasir"])]
        q, a, w = R.choice(X)
        return pk(q, a, w, "Pikirkan sehari-hari.", f"Jawabannya {a}.", TOPIC)
    add("Atas, Bawah, Kiri, Kanan", "Menentukan posisi benda dalam gambar.", [pos_row, pos_col, pos_next, pos_word])

    # 5 ---- Bentuk
    SHP = [('lingkaran', '🔵'), ('persegi', '🟦'), ('segitiga', '🔺')]
    OBJ = [('🕐', 'Jam dinding', 'lingkaran'), ('🍪', 'Biskuit bulat', 'lingkaran'), ('⚽', 'Wajah bola', 'lingkaran'),
           ('📕', 'Buku', 'persegi panjang'), ('🚪', 'Pintu', 'persegi panjang'), ('🪟', 'Jendela kotak', 'persegi'),
           ('🍕', 'Potongan pizza', 'segitiga'), ('⛺', 'Tenda', 'segitiga')]
    SNAMES = ['lingkaran', 'persegi', 'segitiga', 'persegi panjang']

    def shape_name():
        n, e = R.choice(SHP)
        return pk(f"Ini bentuk apa?\n{e}", n, [x for x in SNAMES if x != n], "Perhatikan sisi dan sudutnya.", f"Ini {n}.", TOPIC)

    def shape_obj():
        e, o, s = R.choice(OBJ)
        return pk(f"{e} {o} bentuknya seperti ...", s, [x for x in SNAMES if x != s], "Bayangkan bentuk benda itu.", f"{o} berbentuk {s}.", TOPIC)

    def shape_pic():
        n, e = R.choice(SHP)
        return pk(f"Mana yang berbentuk {n}?", e, [x[1] for x in SHP if x[0] != n], "Ingat ciri-ciri bentuknya.", f"{e} adalah {n}.", TOPIC)

    def shape_sides():
        n, a = R.choice([('segitiga', 3), ('persegi', 4), ('persegi panjang', 4), ('lingkaran', 0)])
        return ch(f"{n.capitalize()} mempunyai ... sisi lurus.", a, "Hitung garis lurus pada bentuknya.", f"{n.capitalize()} punya {a} sisi lurus.", TOPIC, cap=5)
    add("Mengenal Bentuk", "Lingkaran, persegi, segitiga, dan persegi panjang.", [shape_name, shape_obj, shape_pic, shape_sides])

    # 6 ---- Benar atau salah
    FACTS = [("Kucing adalah hewan.", 'Benar'), ("Apel adalah hewan.", 'Salah'), ("Matahari terbit di pagi hari.", 'Benar'),
             ("Ikan hidup di pohon.", 'Salah'), ("Es batu itu dingin.", 'Benar'), ("Api itu dingin.", 'Salah'),
             ("Burung bisa terbang.", 'Benar'), ("Batu lebih ringan dari bulu.", 'Salah'), ("Satu minggu ada 7 hari.", 'Benar'),
             ("Bintang terlihat di malam hari.", 'Benar'), ("Mobil berjalan di atas air.", 'Salah'), ("Segitiga punya 3 sisi.", 'Benar'),
             ("Pisang berwarna kuning saat matang.", 'Benar'), ("Gajah lebih kecil dari semut.", 'Salah'), ("Kita memakai topi di kaki.", 'Salah'),
             ("Pesawat terbang di langit.", 'Benar'), ("Sapi bertelur.", 'Salah'), ("Ayam bertelur.", 'Benar')]

    def tf_fact():
        s, a = R.choice(FACTS)
        return mk(f"Benar atau salah?\n{s}", a, ['Benar', 'Salah'], "Pikirkan apakah itu masuk akal.", f"Pernyataannya {a.lower()}.", TOPIC, 1)

    def tf_math():
        if R.random() < .5:
            a = R.randint(1, 9); b = R.randint(1, 10 - a); s = a + b; shown = s if R.random() < .5 else s + R.choice([-1, 1, 2])
            ok = shown == s; stmt = f"{a} + {b} = {shown}"
        else:
            a = R.randint(3, 10); b = R.randint(1, a - 1); s = a - b; shown = s if R.random() < .5 else s + R.choice([-1, 1, 2])
            ok = shown == s; stmt = f"{a} − {b} = {shown}"
        ans = 'Benar' if ok else 'Salah'
        return mk(f"Benar atau salah?\n{stmt}", ans, ['Benar', 'Salah'], "Hitung dulu, lalu cocokkan.", f"{s} adalah hasil yang tepat.", TOPIC, 1)

    def tf_compare():
        a, b = R.sample(range(1, 21), 2); op = R.choice(['>', '<'])
        ok = (a > b) if op == '>' else (a < b)
        return mk(f"Benar atau salah?\n{a} {op} {b}", 'Benar' if ok else 'Salah', ['Benar', 'Salah'], "Mulut tanda menghadap ke angka yang lebih besar.", f"{a} dan {b}.", TOPIC, 1)
    add("Benar atau Salah?", "Menilai pernyataan benar atau salah.", [tf_fact, tf_fact, tf_math, tf_compare])

    # 7 ---- Teka-teki benda
    RID = [("Aku punya dua roda dan dikayuh. Aku adalah ...", "🚲 sepeda"), ("Aku bersinar di siang hari. Aku adalah ...", "☀️ matahari"),
           ("Aku punya belalai panjang. Aku adalah ...", "🐘 gajah"), ("Aku berkokok dan bertelur. Aku adalah ...", "🐔 ayam"),
           ("Aku kuning, manis, dan disukai monyet. Aku adalah ...", "🍌 pisang"), ("Aku bersinar di malam hari. Aku adalah ...", "🌙 bulan"),
           ("Aku dipakai untuk menulis. Aku adalah ...", "✏️ pensil"), ("Aku punya leher yang sangat panjang. Aku adalah ...", "🦒 jerapah"),
           ("Aku hidup di air dan punya sirip. Aku adalah ...", "🐟 ikan"), ("Aku dipakai saat hujan agar tidak basah. Aku adalah ...", "☔ payung"),
           ("Aku membuat tangan hangat saat dingin. Aku adalah ...", "🧤 sarung tangan"), ("Aku bersayap indah dan hinggap di bunga. Aku adalah ...", "🦋 kupu-kupu"),
           ("Aku bulat dan ditendang saat bermain. Aku adalah ...", "⚽ bola"), ("Aku merah, bulat, dan tumbuh di pohon. Aku adalah ...", "🍎 apel"),
           ("Aku punya jarum dan menunjukkan waktu. Aku adalah ...", "🕐 jam"), ("Aku dipakai untuk membaca. Aku punya banyak halaman. Aku adalah ...", "📚 buku")]

    def riddle():
        q, a = R.choice(RID)
        return pk("Teka-teki:\n" + q, a, [x[1] for x in RID], "Bayangkan benda yang cocok dengan cirinya.", f"Jawabannya {a}.", TOPIC, n_opts=3)
    add("Teka-teki Benda", "Menebak benda dari ciri-cirinya.", [riddle])

    # 8 ---- Lawan kata & pasangan
    ANT = [("besar", "kecil"), ("panjang", "pendek"), ("tinggi", "rendah"), ("berat", "ringan"), ("panas", "dingin"), ("siang", "malam"),
           ("atas", "bawah"), ("banyak", "sedikit"), ("naik", "turun"), ("buka", "tutup"), ("cepat", "lambat"), ("kiri", "kanan")]
    PAIRS = [("Sepatu berpasangan dengan ...", "kaus kaki", ["topi", "tas"]), ("Sendok berpasangan dengan ...", "garpu", ["bantal", "buku"]),
             ("Siang berpasangan dengan ...", "malam", ["hujan", "pagi"]), ("Ayah berpasangan dengan ...", "ibu", ["kakak", "adik"])]

    def antonym():
        a, b = R.choice(ANT)
        if R.random() < .5:
            a, b = b, a
        return pk(f"Lawan kata dari \"{a}\" adalah ...", b, [x for p in ANT for x in p if x not in (a, b)], "Lawan kata artinya kebalikan.", f"Lawan {a} adalah {b}.", TOPIC)

    def pair_word():
        q, a, w = R.choice(PAIRS)
        return pk(q, a, w, "Pikirkan pasangan yang biasa dipakai bersama.", f"Jawabannya {a}.", TOPIC)
    add("Lawan Kata & Pasangan", "Kebalikan dan pasangan benda.", [antonym, antonym, pair_word])

    # 9 ---- Urutan kejadian
    CH = [["bangun tidur", "mandi", "sarapan", "berangkat sekolah"], ["menanam biji", "menyiram", "tumbuh tunas", "berbunga"],
          ["makan malam", "menyikat gigi", "tidur"], ["telur", "ulat", "kepompong", "kupu-kupu"],
          ["pulang sekolah", "makan siang", "tidur siang"], ["membuka pintu", "masuk rumah", "menutup pintu"]]
    DAYS = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

    def ev_first():
        c = R.choice(CH); ex = R.sample(c[1:], 2)
        return pk(f"Mana yang terjadi PALING DULU?", c[0], ex, "Pikirkan kejadian yang paling awal.", f"Paling awal adalah {c[0]}.", TOPIC)

    def ev_after():
        c = R.choice(CH); i = R.randrange(len(c) - 1); ex = [x for x in c if x != c[i + 1] and x != c[i]]
        return pk(f"Setelah \"{c[i]}\", yang terjadi adalah ...", c[i + 1], ex, "Pikirkan urutannya.", f"Setelah {c[i]} adalah {c[i + 1]}.", TOPIC)

    def ev_last():
        c = R.choice(CH); ex = R.sample(c[:-1], 2)
        return pk("Mana yang terjadi PALING AKHIR?", c[-1], ex, "Pikirkan kejadian terakhir.", f"Paling akhir adalah {c[-1]}.", TOPIC)

    def day_after():
        i = R.randrange(6)
        return pk(f"Hari setelah {DAYS[i]} adalah ...", DAYS[i + 1], [d for d in DAYS if d not in (DAYS[i + 1], DAYS[i])], "Urutan hari: Senin, Selasa, Rabu, ...", f"Setelah {DAYS[i]} adalah {DAYS[i + 1]}.", TOPIC)

    def day_before():
        i = R.randrange(1, 7)
        return pk(f"Hari sebelum {DAYS[i]} adalah ...", DAYS[i - 1], [d for d in DAYS if d not in (DAYS[i - 1], DAYS[i])], "Hitung mundur satu hari.", f"Sebelum {DAYS[i]} adalah {DAYS[i - 1]}.", TOPIC)
    add("Urutan Kejadian & Hari", "Mengurutkan kejadian dan nama-nama hari.", [ev_first, ev_after, ev_last, day_after, day_before])

    # 10 --- Teka-teki bilangan
    def r_after():
        a = R.randint(1, 18)
        return ch(f"Aku angka setelah {a}. Aku adalah ...", a + 1, f"{a} + 1.", f"{a + 1}.", TOPIC, cap=20)

    def r_before():
        a = R.randint(2, 19)
        return ch(f"Aku angka sebelum {a}. Aku adalah ...", a - 1, f"{a} − 1.", f"{a - 1}.", TOPIC, cap=20)

    def r_between():
        a = R.randint(1, 17)
        return ch(f"Aku lebih besar dari {a} dan lebih kecil dari {a + 2}. Aku adalah ...", a + 1, "Cari angka di tengah.", f"{a + 1}.", TOPIC, cap=20)

    def r_add():
        k = R.randint(1, 8); s = R.randint(k + 1, 15)
        return ch(f"Jika aku ditambah {k}, hasilnya {s}. Aku adalah ...", s - k, f"{s} − {k}.", f"{s - k} + {k} = {s}.", TOPIC, cap=20)

    def r_double():
        h = R.randint(1, 9)
        return ch(f"Aku sama dengan {h} + {h}. Aku adalah ...", 2 * h, "Jumlahkan dua bilangan yang sama.", f"{h} + {h} = {2 * h}.", TOPIC, cap=20)

    def r_sub():
        k = R.randint(1, 8); s = R.randint(1, 10)
        return ch(f"Jika aku dikurangi {k}, hasilnya {s}. Aku adalah ...", s + k, f"{s} + {k}.", f"{s + k} − {k} = {s}.", TOPIC, cap=20)
    add("Teka-teki Bilangan", "Menebak bilangan dari petunjuk.", [r_after, r_before, r_between, r_add, r_double, r_sub])
    return M
