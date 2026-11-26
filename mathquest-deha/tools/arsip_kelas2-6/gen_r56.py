"""Wilayah 5 (Lembah Geometri) dan 6 (Istana Logika)."""
from fractions import Fraction
from math import gcd, ceil
from gen_lib import *

G = 'geometri'


def region5():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))

    SIDES = [("segitiga", 3), ("persegi", 4), ("persegi panjang", 4), ("jajar genjang", 4), ("belah ketupat", 4),
             ("layang-layang", 4), ("trapesium", 4), ("segi lima", 5), ("segi enam", 6), ("segi delapan", 8)]

    # 1 Bangun datar dasar
    def sides():
        nm, n = R.choice(SIDES)
        others = [str(x) for x in (3, 4, 5, 6, 8, 2, 7) if x != n]
        R.shuffle(others)
        return mk(f"Banyak sisi pada {nm} adalah ...", str(n), [str(n)] + others[:3], "Hitung ruas garis yang membentuk tepi bangun.", f"{nm.capitalize()} punya {n} sisi.", G, 1)

    def corners():
        nm, n = R.choice(SIDES)
        others = [str(x) for x in (3, 4, 5, 6, 8, 2, 7) if x != n]
        R.shuffle(others)
        return mk(f"Banyak sudut pada {nm} adalah ...", str(n), [str(n)] + others[:3], "Banyak sudut sama dengan banyak sisinya.", f"{nm.capitalize()} punya {n} sudut.", G, 1)

    def object_shape():
        ob = R.choice([("roda sepeda", "lingkaran"), ("ubin lantai berbentuk kotak sama sisi", "persegi"), ("papan tulis", "persegi panjang"),
                       ("rambu lalu lintas hati-hati (tepi segi tiga)", "segitiga"), ("uang koin", "lingkaran"), ("layang-layang mainan", "layang-layang"),
                       ("jendela kelas", "persegi panjang"), ("potongan pizza", "segitiga")])
        return mk(f"Bentuk dari {ob[0]} adalah ...", ob[1], [ob[1], "lingkaran", "persegi", "segitiga", "persegi panjang"], "Bayangkan bentuk benda itu dari atas.", f"Bentuknya {ob[1]}.", G, 1)

    def identify():
        ob = R.choice([("Bangun datar yang punya 3 sisi dan 3 sudut", "segitiga"), ("Bangun datar yang keempat sisinya sama panjang dan keempat sudutnya siku-siku", "persegi"),
                       ("Bangun datar yang punya 2 pasang sisi sejajar dan 4 sudut siku-siku, dengan sisi berhadapan sama panjang", "persegi panjang"),
                       ("Bangun datar yang tidak punya sudut dan sisi lurus", "lingkaran")])
        return mk(f"{ob[0]} disebut ...", ob[1], [ob[1], "lingkaran", "persegi", "segitiga", "persegi panjang"], "Cocokkan ciri-ciri dengan nama bangunnya.", f"Itu adalah {ob[1]}.", G, 2)

    def ciri_persegi():
        return choice("Bangun datar yang memiliki 4 sisi sama panjang dan 4 sudut siku-siku adalah ...", "persegi", ["persegi panjang", "segitiga", "trapesium"], "Semua sisinya sama panjang.", "Itu persegi.", G, 2)
    add("Mengenal Bangun Datar", "Mengenali bangun datar, sisi, dan sudutnya.", 1, [sides, corners, object_shape, identify, ciri_persegi])

    # 2 Sifat bangun datar
    SIM = [("persegi", 4), ("persegi panjang", 2), ("segitiga sama sisi", 3), ("belah ketupat", 2), ("layang-layang", 1), ("jajar genjang", 0), ("trapesium sama kaki", 1), ("segi enam beraturan", 6), ("segitiga sama kaki", 1)]

    def sim():
        nm, n = R.choice(SIM)
        return mk(f"Banyak sumbu simetri lipat pada {nm} adalah ...", str(n), [str(n)] + [str(x) for x in range(0, 8) if x != n][:4], "Lipat bangun hingga kedua sisinya tepat menutupi.", f"{nm.capitalize()} punya {n} sumbu simetri lipat.", G, 4)

    def parallel():
        nm, n = R.choice([("jajar genjang", 2), ("persegi", 2), ("persegi panjang", 2), ("trapesium", 1), ("belah ketupat", 2), ("segitiga", 0)])
        return mk(f"Banyak pasang sisi sejajar pada {nm} adalah ...", str(n), [str(n)] + [str(x) for x in range(0, 5) if x != n][:4], "Sisi sejajar tidak akan pernah bertemu.", f"{nm.capitalize()} punya {n} pasang sisi sejajar.", G, 4)

    def diag():
        nm, n = R.choice([("persegi", 2), ("persegi panjang", 2), ("segi lima", 5), ("segi enam", 9), ("segitiga", 0)])
        return mk(f"Banyak diagonal pada {nm} adalah ...", str(n), [str(n)] + [str(x) for x in range(0, 10) if x != n][:4], "Diagonal menghubungkan dua titik sudut yang tidak bersebelahan.", f"{nm.capitalize()} punya {n} diagonal.", G, 5)

    def rotate():
        nm, n = R.choice([("persegi", 4), ("persegi panjang", 2), ("segitiga sama sisi", 3), ("belah ketupat", 2), ("lingkaran", 0)])
        if n == 0:
            return diag()
        return mk(f"Banyak lipatan simetri putar (orde) pada {nm} adalah ...", str(n), [str(n)] + [str(x) for x in range(1, 7) if x != n][:4], "Putar bangun 360°, hitung berapa kali ia tampak sama.", f"{nm.capitalize()} memiliki orde {n}.", G, 6)

    def special():
        ob = R.choice([("Bangun yang diagonalnya saling tegak lurus dan keempat sisinya sama panjang (bukan persegi)", "belah ketupat"),
                       ("Bangun yang tepat satu pasang sisinya sejajar", "trapesium"), ("Bangun yang dua pasang sisi berdekatan sama panjang", "layang-layang"),
                       ("Bangun yang sisi berhadapannya sejajar dan sama panjang tetapi sudutnya tidak siku-siku", "jajar genjang")])
        return mk(f"{ob[0]} adalah ...", ob[1], [ob[1], "persegi", "persegi panjang", "segitiga", "belah ketupat" if ob[1] != "belah ketupat" else "trapesium"], "Cocokkan dengan ciri khasnya.", f"Itu {ob[1]}.", G, 4)
    add("Sifat Bangun Datar", "Simetri, sisi sejajar, dan ciri khusus bangun datar.", 4, [sim, parallel, diag, rotate, special])

    # 3 Bangun ruang
    SOLIDS = [("kubus", 6, 12, 8), ("balok", 6, 12, 8), ("limas segiempat", 5, 8, 5), ("prisma segitiga", 5, 9, 6), ("limas segitiga", 4, 6, 4)]

    def faces():
        nm, f, e, v = R.choice(SOLIDS)
        return mk(f"Banyak sisi (bidang) pada {nm} adalah ...", str(f), [str(f)] + [str(x) for x in (4, 5, 6, 8, 12) if x != f][:4], "Hitung semua bidang datar yang membatasinya.", f"{nm.capitalize()} punya {f} sisi.", G, 3)

    def edges():
        nm, f, e, v = R.choice(SOLIDS)
        return mk(f"Banyak rusuk pada {nm} adalah ...", str(e), [str(e)] + [str(x) for x in (6, 8, 9, 12, 5) if x != e][:4], "Rusuk adalah pertemuan dua sisi.", f"{nm.capitalize()} punya {e} rusuk.", G, 3)

    def verts():
        nm, f, e, v = R.choice(SOLIDS)
        return mk(f"Banyak titik sudut pada {nm} adalah ...", str(v), [str(v)] + [str(x) for x in (4, 5, 6, 8, 12) if x != v][:4], "Titik sudut adalah pertemuan rusuk-rusuk.", f"{nm.capitalize()} punya {v} titik sudut.", G, 3)

    def obj():
        ob = R.choice([("dadu", "kubus"), ("kardus sepatu", "balok"), ("bola kasti", "bola"), ("kaleng susu", "tabung"), ("topi ulang tahun", "kerucut"),
                       ("piramida Mesir", "limas segiempat"), ("lemari es", "balok"), ("kelereng", "bola")])
        others = [x for x in ["kubus", "balok", "bola", "tabung", "kerucut"] if x != ob[1]]
        R.shuffle(others)
        return mk(f"{ob[0].capitalize()} berbentuk ...", ob[1], [ob[1]] + others[:3], "Bayangkan bentuk benda itu dalam tiga dimensi.", f"{ob[0].capitalize()} berbentuk {ob[1]}.", G, 2)

    def curved():
        nm, n = R.choice([("tabung", 3), ("kerucut", 2), ("bola", 1)])
        return mk(f"Banyak sisi pada {nm} adalah ...", str(n), [str(n), "0", "4", "5", "6"], "Hitung alas, tutup, dan selimutnya.", f"{nm.capitalize()} punya {n} sisi.", G, 4)

    def euler():
        nm, f, e, v = R.choice(SOLIDS)
        return num(f"Sebuah {nm} punya {f} sisi dan {v} titik sudut. Banyak rusuknya (V + F − E = 2) adalah ...", e, [e + 1, e - 1, f + v], "Gunakan rumus Euler: titik + sisi − rusuk = 2.", f"{v} + {f} − E = 2 → E = {e}.", G, 6)
    add("Mengenal Bangun Ruang", "Sisi, rusuk, titik sudut, dan benda sekitar.", 3, [faces, edges, verts, obj, curved, euler])

    # 4 Keliling
    def perim_sq():
        s = R.randint(3, 15)
        return num(f"Keliling persegi dengan sisi {s} cm adalah ... cm", 4 * s, [s * s, 2 * s, 4 * s + s], "Keliling persegi = 4 × sisi.", f"4 × {s} = {4 * s}.", G, 3, p_input=0.3)

    def perim_rect():
        p, l = R.randint(5, 20), R.randint(2, 9)
        return num(f"Keliling persegi panjang dengan panjang {p} cm dan lebar {l} cm adalah ... cm", 2 * (p + l), [p * l, p + l, 2 * p + l], "Keliling = 2 × (panjang + lebar).", f"2 × ({p} + {l}) = {2 * (p + l)}.", G, 3, p_input=0.3)

    def perim_tri():
        a, b, c = R.randint(3, 12), R.randint(3, 12), R.randint(3, 12)
        return num(f"Segitiga bersisi {a} cm, {b} cm, dan {c} cm. Kelilingnya ... cm", a + b + c, [a + b, a * b * c, a + b + c + 1], "Jumlahkan ketiga sisinya.", f"{a} + {b} + {c} = {a + b + c}.", G, 3, p_input=0.3)

    def side_from_p():
        s = R.randint(3, 20)
        return num(f"Keliling sebuah persegi {4 * s} cm. Panjang sisinya ... cm", s, [s + 1, 2 * s, 4 * s - s * 2], "Sisi = keliling ÷ 4.", f"{4 * s} ÷ 4 = {s}.", G, 3, p_input=0.3)

    def fence():
        nm = name(); p, l = R.randint(8, 25), R.randint(4, 12)
        return num(f"Kebun {nm} berbentuk persegi panjang {p} m × {l} m. Kebun akan dipagari satu putaran.\nPanjang pagar ... m", 2 * (p + l), [p * l, p + l], "Pagar mengelilingi kebun, jadi gunakan keliling.", f"2 × ({p} + {l}) = {2 * (p + l)}.", G, 4)

    def find_l():
        p, l = R.randint(8, 20), R.randint(3, 7)
        return num(f"Keliling persegi panjang {2 * (p + l)} cm dan panjangnya {p} cm.\nLebarnya ... cm", l, [l + 1, p - l, 2 * l], "Lebar = (keliling ÷ 2) − panjang.", f"{2 * (p + l)} ÷ 2 − {p} = {l}.", G, 5, p_input=0.3)
    add("Keliling Bangun Datar", "Keliling persegi, persegi panjang, dan segitiga.", 3, [perim_sq, perim_rect, perim_tri, side_from_p, fence, find_l])

    # 5 Luas persegi & persegi panjang
    def area_sq():
        s = R.randint(3, 15)
        return num(f"Luas persegi dengan sisi {s} cm adalah ... cm²", s * s, [4 * s, 2 * s, s * s + s], "Luas persegi = sisi × sisi.", f"{s} × {s} = {s * s}.", G, 3, p_input=0.3)

    def area_rect():
        p, l = R.randint(4, 20), R.randint(2, 12)
        return num(f"Luas persegi panjang dengan panjang {p} cm dan lebar {l} cm adalah ... cm²", p * l, [2 * (p + l), p + l, p * l + p], "Luas = panjang × lebar.", f"{p} × {l} = {p * l}.", G, 3, p_input=0.3)

    def side_from_area():
        s = R.randint(3, 15)
        return num(f"Luas sebuah persegi {s * s} cm². Panjang sisinya ... cm", s, [s + 1, s * s // 2 if s * s % 2 == 0 else s + 2, 4 * s], "Cari bilangan yang jika dikuadratkan sama dengan luasnya.", f"{s} × {s} = {s * s}.", G, 4, p_input=0.3)

    def tiles():
        nm = name(); p, l = R.randint(4, 10), R.randint(3, 8)
        return num(f"Lantai {nm} berukuran {p} m × {l} m. Setiap 1 m² dipasangi 1 ubin.\nBanyak ubin ... buah", p * l, [2 * (p + l), p + l], "Banyak ubin = luas lantai.", f"{p} × {l} = {p * l}.", G, 4)

    def find_w():
        p, l = R.randint(5, 15), R.randint(3, 9)
        return num(f"Luas persegi panjang {p * l} cm². Panjangnya {p} cm. Lebarnya ... cm", l, [l + 1, p - l, p + l], "Lebar = luas ÷ panjang.", f"{p * l} ÷ {p} = {l}.", G, 4, p_input=0.3)

    def paint():
        nm = name(); s = R.randint(3, 9); c = R.choice([2000, 5000, 10000])
        return num(f"{nm} mengecat dinding berbentuk persegi dengan sisi {s} m. Biaya cat Rp{idn(c)} per m².\nBiaya seluruhnya Rp ...", s * s * c, [4 * s * c, s * c], "Luas × biaya per m².", f"{s * s} × {idn(c)} = {idn(s * s * c)}.", G, 5)
    add("Luas Persegi & Persegi Panjang", "Menghitung luas dan mencari sisi yang hilang.", 3, [area_sq, area_rect, side_from_area, tiles, find_w, paint])

    # 6 Luas segitiga & jajar genjang
    def area_tri():
        a = R.randint(2, 12) * 2; t = R.randint(3, 12)
        return num(f"Luas segitiga dengan alas {a} cm dan tinggi {t} cm adalah ... cm²", a * t // 2, [a * t, a + t, a * t // 2 + a], "Luas segitiga = ½ × alas × tinggi.", f"½ × {a} × {t} = {a * t // 2}.", G, 4, p_input=0.3)

    def area_pg():
        a, t = R.randint(4, 15), R.randint(3, 10)
        return num(f"Luas jajar genjang dengan alas {a} cm dan tinggi {t} cm adalah ... cm²", a * t, [a * t // 2 if a * t % 2 == 0 else a + t, a + t, 2 * (a + t)], "Luas jajar genjang = alas × tinggi.", f"{a} × {t} = {a * t}.", G, 5, p_input=0.3)

    def tri_h():
        a = R.randint(3, 10) * 2; t = R.randint(3, 10)
        return num(f"Luas segitiga {a * t // 2} cm² dan alasnya {a} cm. Tingginya ... cm", t, [t + 1, t * 2, a], "Tinggi = (2 × luas) ÷ alas.", f"2 × {a * t // 2} ÷ {a} = {t}.", G, 5, p_input=0.3)

    def tri_story():
        nm = name(); a = R.randint(3, 9) * 2; t = R.randint(4, 10)
        return num(f"Bendera {nm} berbentuk segitiga dengan alas {a} cm dan tinggi {t} cm.\nLuas kain bendera ... cm²", a * t // 2, [a * t, a + t], "½ × alas × tinggi.", f"½ × {a} × {t} = {a * t // 2}.", G, 5)

    def sq_vs_tri():
        s = R.randint(2, 8) * 2
        return num(f"Sebuah persegi bersisi {s} cm dipotong menurut diagonalnya menjadi 2 segitiga sama besar.\nLuas tiap segitiga ... cm²", s * s // 2, [s * s, s * 2, s], "Luas persegi dibagi dua.", f"{s * s} ÷ 2 = {s * s // 2}.", G, 5)

    def pg_h():
        a, t = R.randint(4, 12), R.randint(3, 9)
        return num(f"Luas jajar genjang {a * t} cm² dan alasnya {a} cm. Tingginya ... cm", t, [t + 1, a - t if a != 2 * t else t + 2, t * 2], "Tinggi = luas ÷ alas.", f"{a * t} ÷ {a} = {t}.", G, 5, p_input=0.3)
    add("Luas Segitiga & Jajar Genjang", "Luas dan sisi yang hilang pada segitiga dan jajar genjang.", 5, [area_tri, area_pg, tri_h, tri_story, sq_vs_tri, pg_h])

    # 7 Trapesium dll
    def area_trap():
        a, b, t = R.randint(3, 12), R.randint(3, 12), R.randint(2, 10)
        if (a + b) * t % 2:
            t += 1
        return num(f"Trapesium dengan sisi sejajar {a} cm dan {b} cm, tinggi {t} cm.\nLuasnya ... cm²", (a + b) * t // 2, [(a + b) * t, a * b * t // 2 if a * b * t % 2 == 0 else a + b + t, (a + b) * t // 2 + t], "Luas = ½ × (jumlah sisi sejajar) × tinggi.", f"½ × ({a} + {b}) × {t} = {(a + b) * t // 2}.", G, 5, p_input=0.3)

    def area_rhomb():
        d1, d2 = R.randint(3, 12) * 2, R.randint(3, 12)
        return num(f"Belah ketupat dengan diagonal {d1} cm dan {d2} cm.\nLuasnya ... cm²", d1 * d2 // 2, [d1 * d2, d1 + d2, d1 * d2 // 2 + d2], "Luas = ½ × diagonal 1 × diagonal 2.", f"½ × {d1} × {d2} = {d1 * d2 // 2}.", G, 5, p_input=0.3)

    def area_kite():
        d1, d2 = R.randint(3, 12), R.randint(3, 12) * 2
        return num(f"Layang-layang dengan diagonal {d1} cm dan {d2} cm.\nLuasnya ... cm²", d1 * d2 // 2, [d1 * d2, d1 + d2], "Luas = ½ × diagonal 1 × diagonal 2.", f"½ × {d1} × {d2} = {d1 * d2 // 2}.", G, 5, p_input=0.3)

    def rhomb_perim():
        s = R.randint(3, 15)
        return num(f"Belah ketupat memiliki sisi {s} cm. Kelilingnya ... cm", 4 * s, [2 * s, s * s, 4 * s + s], "Keempat sisinya sama panjang.", f"4 × {s} = {4 * s}.", G, 5, p_input=0.3)

    def trap_h():
        a, b, t = R.randint(3, 10), R.randint(3, 10), R.randint(2, 8)
        if (a + b) * t % 2:
            t += 1
        return num(f"Luas trapesium {(a + b) * t // 2} cm². Sisi sejajarnya {a} cm dan {b} cm.\nTingginya ... cm", t, [t + 1, t * 2, a + b], "Tinggi = (2 × luas) ÷ (jumlah sisi sejajar).", f"2 × {(a + b) * t // 2} ÷ {a + b} = {t}.", G, 6, p_input=0.3)

    def composite():
        a, b, c = R.randint(4, 9), R.randint(3, 8), R.randint(2, 4)
        return num(f"Bangun gabungan terdiri dari persegi panjang {a} cm × {b} cm dan persegi bersisi {c} cm yang menempel.\nLuas seluruhnya ... cm²", a * b + c * c, [a * b, a * b * c, a * b + c], "Jumlahkan luas kedua bangun.", f"{a * b} + {c * c} = {a * b + c * c}.", G, 6)
    add("Luas Trapesium, Belah Ketupat, Layang-layang", "Rumus luas bangun datar lainnya.", 5, [area_trap, area_rhomb, area_kite, rhomb_perim, trap_h, composite])

    # 8 Lingkaran
    def circ227():
        r = R.choice([7, 14, 21, 28, 35])
        return num(f"Keliling lingkaran berjari-jari {r} cm adalah ... cm  (π = 22/7)", 44 * r // 7, [22 * r // 7, 154 * r // 7 if r == 7 else 2 * r, 44 * r // 7 + 7], "K = 2 × π × r.", f"2 × 22/7 × {r} = {44 * r // 7}.", G, 6, p_input=0.3)

    def area227():
        r = R.choice([7, 14, 21])
        return num(f"Luas lingkaran berjari-jari {r} cm adalah ... cm²  (π = 22/7)", 22 * r * r // 7, [44 * r // 7, 22 * r // 7 * 2 + 1, 22 * r * r // 7 + r], "L = π × r × r.", f"22/7 × {r} × {r} = {22 * r * r // 7}.", G, 6, p_input=0.3)

    def circ314():
        r = R.choice([5, 10, 20, 30])
        return num(f"Keliling lingkaran berjari-jari {r} cm adalah ... cm  (π = 3,14)", round(6.28 * r, 2), [3.14 * r, round(6.28 * r, 2) + 10, r * r * 3.14], "K = 2 × π × r.", f"2 × 3,14 × {r} = {dec(6.28 * r)}.", G, 6, p_input=0.3)

    def area314():
        r = R.choice([5, 10, 20, 30])
        return num(f"Luas lingkaran berjari-jari {r} cm adalah ... cm²  (π = 3,14)", round(3.14 * r * r, 2), [6.28 * r, 3.14 * r, round(3.14 * r * r, 2) + 10], "L = π × r × r.", f"3,14 × {r} × {r} = {dec(3.14 * r * r)}.", G, 6, p_input=0.3)

    def diam():
        r = R.randint(3, 20)
        return num(f"Diameter lingkaran {2 * r} cm. Jari-jarinya ... cm", r, [2 * r + 1, 4 * r, r + 1], "Jari-jari = ½ × diameter.", f"{2 * r} ÷ 2 = {r}.", G, 5, p_input=0.3)

    def circ_d():
        d = R.choice([7, 14, 21, 28])
        return num(f"Keliling lingkaran berdiameter {d} cm adalah ... cm  (π = 22/7)", 22 * d // 7, [44 * d // 7, d * 2, 22 * d // 7 + 7], "K = π × d.", f"22/7 × {d} = {22 * d // 7}.", G, 6, p_input=0.3)

    def wheel():
        nm = name(); d = R.choice([14, 21, 28]); k = R.randint(2, 10)
        return num(f"Roda sepeda {nm} berdiameter {d} cm (π = 22/7). Roda berputar {k} kali.\nJarak yang ditempuh ... cm", 22 * d // 7 * k, [22 * d // 7, d * k, 44 * d // 7 * k], "Jarak = keliling × banyak putaran.", f"{22 * d // 7} × {k} = {22 * d // 7 * k}.", G, 6)
    add("Lingkaran", "Keliling dan luas lingkaran.", 6, [circ227, area227, circ314, area314, diam, circ_d, wheel])

    # 9 Volume & luas permukaan
    def vcube():
        s = R.randint(2, 10)
        return num(f"Volume kubus dengan rusuk {s} cm adalah ... cm³", s ** 3, [s * s, 6 * s * s, 3 * s], "V = rusuk × rusuk × rusuk.", f"{s}³ = {s ** 3}.", G, 5, p_input=0.3)

    def vbox():
        p, l, t = R.randint(3, 12), R.randint(2, 9), R.randint(2, 8)
        return num(f"Volume balok {p} cm × {l} cm × {t} cm adalah ... cm³", p * l * t, [p + l + t, p * l, 2 * (p * l + p * t + l * t)], "V = p × l × t.", f"{p} × {l} × {t} = {p * l * t}.", G, 5, p_input=0.3)

    def scube():
        s = R.randint(2, 9)
        return num(f"Luas permukaan kubus dengan rusuk {s} cm adalah ... cm²", 6 * s * s, [4 * s * s, s ** 3, 6 * s], "Kubus punya 6 sisi persegi yang sama.", f"6 × {s} × {s} = {6 * s * s}.", G, 6, p_input=0.3)

    def sbox():
        p, l, t = R.randint(3, 10), R.randint(2, 8), R.randint(2, 6)
        return num(f"Luas permukaan balok {p} cm × {l} cm × {t} cm adalah ... cm²", 2 * (p * l + p * t + l * t), [p * l * t, 2 * (p + l + t), p * l + p * t + l * t], "L = 2 × (pl + pt + lt).", f"2 × ({p * l} + {p * t} + {l * t}) = {2 * (p * l + p * t + l * t)}.", G, 6, p_input=0.3)

    def vtube():
        r = R.choice([7, 14]); t = R.randint(2, 10)
        return num(f"Volume tabung berjari-jari {r} cm dan tinggi {t} cm adalah ... cm³  (π = 22/7)", 22 * r * r * t // 7, [22 * r * t // 7, 22 * r * r // 7, 44 * r * t // 7], "V = π × r × r × t.", f"22/7 × {r} × {r} × {t} = {22 * r * r * t // 7}.", G, 6, p_input=0.3)

    def vprism():
        a, t, h = R.randint(2, 6) * 2, R.randint(3, 8), R.randint(3, 10)
        return num(f"Prisma segitiga: alas segitiga {a} cm, tinggi segitiga {t} cm, tinggi prisma {h} cm.\nVolumenya ... cm³", a * t * h // 2, [a * t * h, a * t // 2, a + t + h], "V = luas alas × tinggi prisma.", f"½ × {a} × {t} × {h} = {a * t * h // 2}.", G, 6)

    def vpyr():
        s = R.randint(3, 9); t = R.randint(1, 4) * 3
        return num(f"Limas dengan alas persegi bersisi {s} cm dan tinggi {t} cm.\nVolumenya ... cm³", s * s * t // 3, [s * s * t, s * t, s * s], "V = ⅓ × luas alas × tinggi.", f"⅓ × {s * s} × {t} = {s * s * t // 3}.", G, 6)
    add("Volume & Luas Permukaan", "Volume dan luas permukaan bangun ruang.", 6, [vcube, vbox, scube, sbox, vtube, vprism, vpyr])

    # 10 Sudut
    def kind():
        a = R.choice([20, 35, 45, 60, 80, 89, 90, 95, 110, 120, 135, 150, 170, 180])
        k = "siku-siku" if a == 90 else "lancip" if a < 90 else "tumpul" if a < 180 else "lurus"
        return mk(f"Sudut {a}° termasuk sudut ...", k, [k, "lancip", "siku-siku", "tumpul", "lurus"], "Lancip < 90°, siku-siku = 90°, tumpul antara 90° dan 180°, lurus = 180°.", f"{a}° adalah sudut {k}.", G, 4)

    def tri_sum():
        a, b = R.randint(30, 80), R.randint(30, 80)
        return num(f"Dua sudut segitiga besarnya {a}° dan {b}°. Sudut ketiga ... °", 180 - a - b, [90, 180 - a, 360 - a - b], "Jumlah sudut segitiga = 180°.", f"180 − {a} − {b} = {180 - a - b}.", G, 5, p_input=0.3)

    def straight():
        a = R.randint(20, 160)
        return num(f"Dua sudut berpelurus. Satu sudut {a}°. Sudut lainnya ... °", 180 - a, [90 - a if a < 90 else a - 90, 360 - a], "Sudut berpelurus jumlahnya 180°.", f"180 − {a} = {180 - a}.", G, 5, p_input=0.3)

    def complement():
        a = R.randint(10, 80)
        return num(f"Dua sudut berpenyiku. Satu sudut {a}°. Sudut lainnya ... °", 90 - a, [180 - a, a, 90 - a + 10], "Sudut berpenyiku jumlahnya 90°.", f"90 − {a} = {90 - a}.", G, 5, p_input=0.3)

    def poly():
        n = R.choice([4, 5, 6, 8])
        return num(f"Jumlah sudut dalam segi-{n} adalah ... °", (n - 2) * 180, [n * 90, (n - 1) * 180, 360 + 90], "Jumlah sudut = (n − 2) × 180°.", f"({n} − 2) × 180 = {(n - 2) * 180}.", G, 6)

    def clock_angle():
        h = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9])
        a = min(h * 30, 360 - h * 30)
        return num(f"Pada pukul {h}.00, sudut terkecil antara jarum jam dan jarum menit ... °", a, [a + 30, 360 - a if 360 - a != a else a + 60, h * 15], "Setiap jam = 30° (360° ÷ 12).", f"{h} × 30 = {h * 30}° → sudut terkecil {a}°.", G, 6)

    def parallel_ang():
        a = R.randint(40, 140)
        return num(f"Dua garis sejajar dipotong garis lain. Sebuah sudut {a}°. Sudut yang bertolak belakang dengannya ... °", a, [180 - a, 90, 360 - a], "Sudut bertolak belakang besarnya sama.", f"Besarnya tetap {a}°.", G, 6)
    add("Sudut", "Jenis sudut, sudut segitiga, dan jumlah sudut bangun.", 5, [kind, tri_sum, straight, complement, poly, clock_angle, parallel_ang])
    return M


# =================== WILAYAH 6: LOGIKA ===================
L = 'logika'
S = 'cerita'


def region6():
    M = []

    def add(title, desc, grade, tpls):
        M.append(dict(title=title, desc=desc, grade=grade, tpls=tpls))

    # 1 Pola bilangan dasar
    def up():
        s, d = R.randint(1, 20), R.randint(2, 9)
        seq = [s + i * d for i in range(4)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", s + 4 * d, [s + 5 * d, s + 3 * d + 1, s + 4 * d + 1], f"Tiap bilangan bertambah {d}.", f"{seq[-1]} + {d} = {s + 4 * d}.", L, 2)

    def down():
        d = R.randint(2, 9); s = R.randint(5, 12) * d
        seq = [s - i * d for i in range(4)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", s - 4 * d, [s - 5 * d if s - 5 * d > 0 else 1, s - 3 * d, s - 4 * d + 1], f"Tiap bilangan berkurang {d}.", f"{seq[-1]} − {d} = {s - 4 * d}.", L, 2)

    def mid():
        s, d = R.randint(2, 15), R.randint(2, 8)
        seq = [s + i * d for i in range(6)]; k = R.randint(1, 4); ans = seq[k]
        seq_s = [str(x) if i != k else '...' for i, x in enumerate(seq)]
        return num(f"Bilangan yang hilang: {', '.join(seq_s)}", ans, [ans + 1, ans - 1, ans + d], f"Selisih tiap bilangan {d}.", f"Bilangan yang hilang {ans}.", L, 3, p_input=0.3)

    def rule():
        s, d = R.randint(1, 10), R.randint(2, 9)
        seq = [s + i * d for i in range(4)]
        return mk(f"Aturan pola {', '.join(map(str, seq))}, ... adalah ...", f"ditambah {d}", [f"ditambah {d}", f"ditambah {d + 1}", f"dikali {d}", f"dikurang {d}"], "Lihat selisih dua bilangan berurutan.", f"Tiap bilangan ditambah {d}.", L, 3)

    def nth():
        s, d = R.randint(1, 5), R.randint(2, 5); n = R.randint(6, 10)
        return num(f"Pola bilangan dimulai {s}, {s + d}, {s + 2 * d}, ... Bilangan ke-{n} adalah ...", s + (n - 1) * d, [s + n * d, s + (n - 2) * d, s * n], f"Suku ke-n = {s} + (n − 1) × {d}.", f"{s} + {n - 1} × {d} = {s + (n - 1) * d}.", L, 4, p_input=0.3)

    def evenodd():
        s = R.choice([1, 2]); seq = [s + 2 * i for i in range(4)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", s + 8, [s + 7, s + 9, s + 6], "Bilangan genap/ganjil berurutan bertambah 2.", f"{seq[-1]} + 2 = {s + 8}.", L, 2)
    add("Pola Bilangan Dasar", "Pola bilangan naik dan turun.", 2, [up, down, mid, rule, nth, evenodd])

    # 2 Pola lanjutan
    def times():
        s, k = R.choice([1, 2, 3]), R.choice([2, 3])
        seq = [s * k ** i for i in range(4)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", s * k ** 4, [s * k ** 4 + k, seq[-1] + k, s * k ** 3 + 1], f"Tiap bilangan dikali {k}.", f"{seq[-1]} × {k} = {s * k ** 4}.", L, 4)

    def square():
        k = R.randint(1, 4); seq = [(k + i) ** 2 for i in range(4)]; n = (k + 4) ** 2
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", n, [n + 1, n - 2, n + 2 * k], "Ini bilangan kuadrat berurutan.", f"{k + 4}² = {n}.", L, 5)

    def fib():
        a, b = R.randint(1, 4), R.randint(1, 5)
        s = [a, b]
        for _ in range(4):
            s.append(s[-1] + s[-2])
        return num(f"Lanjutkan pola: {', '.join(map(str, s[:5]))}, ...", s[5], [s[5] + 1, s[5] - 1, s[4] + 2], "Tiap bilangan adalah jumlah dua bilangan sebelumnya.", f"{s[3]} + {s[4]} = {s[5]}.", L, 5)

    def alt():
        s, a, b = R.randint(1, 10), R.randint(2, 5), R.randint(1, 4)
        seq = [s]
        for i in range(5):
            seq.append(seq[-1] + (a if i % 2 == 0 else b))
        ans = seq[5] + (a if 5 % 2 == 0 else b)
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", ans, [ans + 1, ans - 1, seq[-1] + a + b], f"Selisihnya bergantian +{a} dan +{b}.", f"Hasilnya {ans}.", L, 5)

    def triang():
        n = R.randint(4, 7); seq = [i * (i + 1) // 2 for i in range(1, n)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", n * (n + 1) // 2, [n * (n + 1) // 2 + 1, seq[-1] + n + 1, seq[-1] * 2], "Selisihnya naik 1 tiap langkah (bilangan segitiga).", f"{seq[-1]} + {n} = {n * (n + 1) // 2}.", L, 5)

    def halve():
        s = R.choice([64, 128, 256, 160, 320]); seq = [s // 2 ** i for i in range(4)]
        return num(f"Lanjutkan pola: {', '.join(map(str, seq))}, ...", s // 16, [s // 16 + 2, seq[-1] - 4, s // 8 - 2], "Tiap bilangan dibagi 2.", f"{seq[-1]} ÷ 2 = {s // 16}.", L, 5)
    add("Pola Bilangan Lanjutan", "Pola kali, kuadrat, Fibonacci, dan pola bertingkat.", 5, [times, square, fib, alt, triang, halve])

    # 3 Pola gambar
    EM = ['🔴', '🔵', '🟢', '🟡', '🟣', '🟠', '⭐', '🌙', '🍎', '🐱', '🐶', '🌸']

    def ab():
        a, b = R.sample(EM, 2); n = R.choice([5, 6, 7])
        seq = [a if i % 2 == 0 else b for i in range(n)]; ans = a if n % 2 == 0 else b
        return mk(f"Lanjutkan pola: {' '.join(seq)} ...", ans, [a, b, R.choice([e for e in EM if e not in (a, b)])], "Pola ini berulang bergantian.", f"Berikutnya {ans}.", L, 1)

    def abc():
        a, b, c = R.sample(EM, 3); n = R.choice([4, 5, 7, 8]); base = [a, b, c]
        seq = [base[i % 3] for i in range(n)]; ans = base[n % 3]
        return mk(f"Lanjutkan pola: {' '.join(seq)} ...", ans, [a, b, c, R.choice([e for e in EM if e not in base])], "Pola ini berulang tiap tiga gambar.", f"Berikutnya {ans}.", L, 1)

    def aab():
        a, b = R.sample(EM, 2); base = [a, a, b]; n = R.choice([4, 5, 7, 8])
        seq = [base[i % 3] for i in range(n)]; ans = base[n % 3]
        return mk(f"Lanjutkan pola: {' '.join(seq)} ...", ans, [a, b, R.choice([e for e in EM if e not in (a, b)])], "Pola ini berulang: dua gambar sama, lalu satu gambar lain.", f"Berikutnya {ans}.", L, 2)

    def letters():
        start = R.randint(0, 8); step = R.choice([1, 2]); letters_ = [chr(65 + start + i * step) for i in range(4)]
        ans = chr(65 + start + 4 * step)
        wr = [chr(ord(ans) + 1), chr(ord(ans) - 1), chr(ord(ans) + 2)]
        return mk(f"Lanjutkan pola huruf: {', '.join(letters_)}, ...", ans, [ans] + wr, "Lihat loncatan huruf pada abjad.", f"Berikutnya {ans}.", L, 2)

    def nth_item():
        base = R.sample(EM, 3); n = R.randint(7, 15)
        return mk(f"Pola {' '.join(base)} diulang terus.\nGambar ke-{n} adalah ...", base[(n - 1) % 3], base + [R.choice([e for e in EM if e not in base])], "Hitung berapa kali pola berulang; lihat sisanya.", f"{n} ÷ 3 sisa {n % 3} → {base[(n - 1) % 3]}.", L, 3)

    def growing():
        n = R.randint(3, 6)
        return num(f"Pola batang korek api: 1 persegi = 4 batang, 2 persegi bersebelahan = 7 batang, 3 persegi = 10 batang.\nUntuk {n} persegi dibutuhkan ... batang", 3 * n + 1, [4 * n, 3 * n, 3 * n + 2], "Tiap persegi tambahan butuh 3 batang.", f"3 × {n} + 1 = {3 * n + 1}.", L, 5)
    add("Pola Gambar & Huruf", "Pola gambar, huruf, dan benda yang berulang.", 1, [ab, abc, aab, letters, nth_item, growing])

    # 4 Teka-teki bilangan
    def puzzle1():
        t = R.randint(3, 20); k = R.randint(2, 5); c = R.randint(1, 10)
        return num(f"Aku sebuah bilangan. Jika dikali {k} lalu ditambah {c}, hasilnya {t * k + c}.\nAku adalah ...", t, [t + 1, t - 1 if t > 1 else t + 2, t * k], "Balik langkahnya: kurangi, lalu bagi.", f"({t * k + c} − {c}) ÷ {k} = {t}.", L, 4, p_input=0.3)

    def puzzle2():
        a = R.randint(10, 40); d = R.randint(2, 10)
        if (a + d) % 2:
            a += 1
        x, y = (a + d) // 2, (a - d) // 2
        return num(f"Jumlah dua bilangan adalah {a} dan selisihnya {d}.\nBilangan yang lebih besar adalah ...", x, [y, x + 1, a - d], "Bilangan besar = (jumlah + selisih) ÷ 2.", f"({a} + {d}) ÷ 2 = {x}.", L, 5, p_input=0.3)

    def puzzle3():
        t = R.randint(5, 40)
        return num(f"Aku bilangan. Jika {t} ditambah aku, hasilnya {t * 3}.\nAku adalah ...", t * 2, [t * 3, t, t * 2 + 1], "Kurangi hasil dengan bilangan yang diketahui.", f"{t * 3} − {t} = {t * 2}.", L, 3, p_input=0.3)

    def puzzle4():
        cands = [n for n in range(11, 100) if n % 3 == 0 and n % 5 == 0] + [n for n in range(11, 100) if n % 4 == 0 and n % 6 == 0]
        n = R.choice(cands); a, b = (3, 5) if n % 15 == 0 else (4, 6)
        cnt = [m for m in range(11, 100) if m % a == 0 and m % b == 0 and m % 2 == n % 2]
        # jadikan jawaban unik: bilangan dua angka kelipatan a dan b, tambahkan petunjuk "terbesar"
        ans = max(m for m in range(11, 100) if m % a == 0 and m % b == 0)
        return num(f"Aku bilangan dua angka terbesar yang habis dibagi {a} dan {b}.\nAku adalah ...", ans, [ans - a, ans - b, a * b], f"Cari kelipatan persekutuan {a} dan {b} yang paling besar di bawah 100.", f"KPK {a} dan {b} = {a * b // gcd(a, b)}. Terbesar di bawah 100: {ans}.", L, 5, p_input=0.3)

    def puzzle5():
        t, u = R.randint(2, 9), R.randint(1, 9)
        n = 10 * t + u
        return num(f"Aku bilangan dua angka. Angka puluhanku {t}, angka satuanku {u}.\nJika angkanya dibalik, hasilnya ... (tulis bilangannya)", 10 * u + t, [n, 10 * u, 10 * t + t], "Tukar posisi angka puluhan dan satuan.", f"Dibalik menjadi {10 * u + t}.", L, 3)

    def puzzle6():
        a = R.randint(2, 9)
        return num(f"Jika ◯ + ◯ = {2 * a}, maka ◯ × 3 = ...", 3 * a, [a, 2 * a, 3 * a + 1], f"Cari nilai ◯ dulu: {2 * a} ÷ 2.", f"◯ = {a}; {a} × 3 = {3 * a}.", L, 4)
    add("Teka-teki Bilangan", "Teka-teki: mencari bilangan yang dimaksud.", 3, [puzzle1, puzzle2, puzzle3, puzzle4, puzzle5, puzzle6])

    # 5 Penalaran
    def order3():
        a, b, c = R.sample(NAMES, 3); k = R.choice([("tinggi", "tertinggi"), ("tua", "tertua"), ("cepat berlari", "tercepat"), ("berat", "terberat")])
        return mk(f"{a} lebih {k[0]} daripada {b}. {b} lebih {k[0]} daripada {c}.\nSiapa yang {k[1]}?", a, [a, b, c], "Urutkan ketiga anak dari yang paling hebat.", f"{a} > {b} > {c}, jadi {a} {k[1]}.", L, 3)

    def order3_low():
        a, b, c = R.sample(NAMES, 3); k = R.choice([("tinggi", "terpendek"), ("tua", "termuda"), ("cepat berlari", "terlambat"), ("berat", "teringan")])
        return mk(f"{a} lebih {k[0]} daripada {b}. {b} lebih {k[0]} daripada {c}.\nSiapa yang {k[1]}?", c, [a, b, c], "Urutkan dari yang paling hebat ke paling lemah.", f"{a} > {b} > {c}, jadi {c} {k[1]}.", L, 3)

    def middle():
        a, b, c = R.sample(NAMES, 3)
        return mk(f"{a} lebih tinggi daripada {b}. {c} lebih rendah daripada {b}.\nSiapa yang tingginya di tengah?", b, [a, b, c], "Urutkan: paling tinggi, tengah, paling rendah.", f"{a} > {b} > {c}; yang di tengah {b}.", L, 4)

    def syl():
        ob = R.choice([("Semua kucing punya ekor. Tom adalah kucing.", "Tom punya ekor", ["Tom tidak punya ekor", "Tom adalah anjing", "Tom bisa terbang"]),
                       ("Semua burung punya sayap. Kakatua adalah burung.", "Kakatua punya sayap", ["Kakatua tidak punya sayap", "Kakatua adalah ikan", "Kakatua punya empat kaki"]),
                       ("Semua bilangan genap habis dibagi 2. 24 adalah bilangan genap.", "24 habis dibagi 2", ["24 tidak habis dibagi 2", "24 adalah bilangan ganjil", "24 habis dibagi 5"]),
                       ("Semua siswa kelas 3 membawa buku. Rina siswa kelas 3.", "Rina membawa buku", ["Rina tidak membawa buku", "Rina siswa kelas 6", "Rina membawa kamus"])])
        return mk(f"{ob[0]}\nKesimpulan yang pasti benar adalah ...", ob[1], [ob[1]] + ob[2], "Gunakan hanya informasi yang diberikan.", f"Karena semuanya begitu, maka {ob[1].lower()}.", L, 5)

    def sit():
        names = R.sample(NAMES, 4)
        return mk(f"{names[0]} berdiri di depan {names[1]}. {names[1]} berdiri di depan {names[2]}. {names[2]} berdiri di depan {names[3]}.\nSiapa yang berdiri paling belakang?", names[3], names, "Urutkan dari depan ke belakang.", f"Urutan: {' → '.join(names)}.", L, 4)

    def true_false():
        a, b = R.sample(range(2, 10), 2)
        st = R.choice([(f"{a} + {b} = {b} + {a}", "Benar"), (f"{a} × {b} = {b} × {a}", "Benar"),
                       (f"{a} − {b} = {b} − {a}", "Salah"), (f"{a * b} ÷ {a} = {a}", "Salah" if a != b else "Benar"),
                       (f"{a * 2} adalah bilangan genap", "Benar"), (f"{a * 2 + 1} adalah bilangan genap", "Salah")])
        return choice(f"Pernyataan: {st[0]}. Pernyataan itu ...", st[1], ["Benar", "Salah", "Tidak bisa ditentukan"], "Hitung kedua sisi lalu bandingkan.", "Periksa dengan menghitung.", L, 4)

    def eliminate():
        a, b, c = R.sample(['merah', 'biru', 'hijau'], 3); n1, n2, n3 = R.sample(NAMES, 3)
        return mk(f"{n1}, {n2}, dan {n3} memakai baju berbeda warna: {a}, {b}, {c}. {n1} tidak memakai {a} atau {b}. {n2} tidak memakai {a}.\nBaju {n2} berwarna ...", b, [a, b, c], f"{n1} pasti memakai {c}. Lalu lihat sisa untuk {n2}.", f"{n1} → {c}; {n2} bukan {a}, jadi {b}.", L, 5)
    add("Penalaran & Urutan", "Membandingkan, mengurutkan, dan menarik kesimpulan.", 3, [order3, order3_low, middle, syl, sit, true_false, eliminate])

    # 6 Cerita satu langkah
    def s1():
        n = name(); t, _ = thing(); a = R.randint(10, 80); b = R.randint(5, 60)
        return num(f"{n} punya {a} {t}. Ia membeli {b} {t} lagi.\nJumlah {t} {n} sekarang ... buah.", a + b, [a, b, a + b + 10], "Dibeli lagi berarti bertambah.", f"{a} + {b} = {a + b}.", S, 2)

    def s2():
        n = name(); t, _ = thing(); a = R.randint(30, 99); b = R.randint(5, 29)
        return num(f"{n} punya {a} {t}. {b} {t} diberikan kepada teman.\nSisa {t} {n} ... buah.", a - b, [a + b, a - b + 10], "Diberikan berarti berkurang.", f"{a} − {b} = {a - b}.", S, 2)

    def s3():
        n = name(); t, _ = thing(); k = R.randint(3, 9); a = R.randint(3, 9)
        return num(f"{n} menyusun {k} baris {t}. Tiap baris berisi {a} {t}.\nJumlah {t} ... buah.", k * a, [k + a, k * a + a], "Baris × isi tiap baris.", f"{k} × {a} = {k * a}.", S, 3)

    def s4():
        n = name(); t, _ = thing(); k = R.randint(3, 9); a = R.randint(3, 9)
        return num(f"{n} membagi {k * a} {t} sama banyak ke {k} kotak.\nIsi tiap kotak ... buah.", a, [a + 1, k, k * a - k], "Dibagi rata berarti dibagi.", f"{k * a} ÷ {k} = {a}.", S, 3)

    def s5():
        n = name(); p = R.choice([2000, 3000, 5000, 7500, 12000]); k = R.randint(2, 6)
        return num(f"Satu buku tulis harganya Rp{idn(p)}. {n} membeli {k} buku.\nTotal harga Rp ...", p * k, [p + k, p * k + 1000], "Harga satuan × banyak.", f"{idn(p)} × {k} = {idn(p * k)}.", S, 3)

    def s6():
        n = name(); pay = R.choice([10000, 20000, 50000]); p = R.randint(2, 9) * 1000 + R.choice([0, 500])
        return num(f"{n} membeli es krim Rp{idn(p)} dan membayar dengan uang Rp{idn(pay)}.\nKembaliannya Rp ...", pay - p, [pay + p, pay - p + 1000], "Uang bayar − harga.", f"{idn(pay)} − {idn(p)} = {idn(pay - p)}.", S, 3)
    add("Soal Cerita 1 Langkah", "Soal cerita sehari-hari satu langkah hitung.", 3, [s1, s2, s3, s4, s5, s6])

    # 7 Cerita dua langkah
    def t1():
        n = name(); k = R.randint(2, 6); p = R.randint(2, 9) * 1000; pay = ((k * p) // 10000 + 1) * 10000
        return num(f"{n} membeli {k} pensil warna seharga Rp{idn(p)} per kotak, dibayar dengan Rp{idn(pay)}.\nKembaliannya Rp ...", pay - k * p, [k * p, pay - p, pay + k * p], "Hitung total harga dulu, lalu kembalian.", f"{k} × {idn(p)} = {idn(k * p)}; {idn(pay)} − {idn(k * p)} = {idn(pay - k * p)}.", S, 4)

    def t2():
        n = name(); a = R.randint(3, 9); b = R.randint(3, 9); c = R.randint(2, 9)
        return num(f"Ada {a} kotak berisi {b} kue. {n} memakan {c} kue.\nSisa kue ... buah.", a * b - c, [a * b + c, a + b - c], "Hitung seluruh kue dulu, lalu kurangi.", f"{a} × {b} = {a * b}; {a * b} − {c} = {a * b - c}.", S, 4)

    def t3():
        n = name(); a = R.randint(20, 60); b = R.randint(10, 30); c = R.randint(5, 15)
        return num(f"Pagi hari {n} menjual {a} roti, siang {b} roti, lalu ada {c} roti dikembalikan pembeli.\nRoti yang terjual bersih ... buah.", a + b - c, [a + b + c, a + b], "Tambah penjualan, kurangi pengembalian.", f"{a} + {b} − {c} = {a + b - c}.", S, 4)

    def t4():
        n = name(); k = R.randint(3, 6); a = R.randint(3, 8); b = R.randint(2, 5)
        return num(f"{n} membeli {k} pak stiker. Tiap pak berisi {a} stiker. Ia membagikan {b} stiker ke tiap teman ({k} teman).\nSisa stiker ... buah.", k * a - k * b if k * a >= k * b else 0, [k * a, k * a + k * b], "Hitung total, lalu kurangi yang dibagikan.", "Total − dibagikan.", S, 5) if a > b else t4()

    def t5():
        n = name(); a = R.choice([4, 5, 6, 8]); b = R.randint(5, 12)
        return num(f"Satu mobil memuat {a} orang. {n} dan {a * b - 2} temannya akan berangkat.\nBanyak mobil yang dibutuhkan ... buah", b, [b + 1, b - 1, a], "Hitung semua orang, bagi kapasitas mobil.", f"{a * b - 1} orang… tambah dirinya = {a * b - 1}; dibulatkan ke atas {b}.", S, 5) if False else num(f"Satu mobil memuat {a} orang. Ada {a * b} orang yang akan berangkat.\nBanyak mobil yang dibutuhkan ... buah", b, [b + 1, b - 1, a], "Orang total ÷ kapasitas.", f"{a * b} ÷ {a} = {b}.", S, 4)

    def t6():
        n = name(); a = R.randint(2, 5); b = R.randint(2, 5) * 1000; c = R.randint(1, 4) * 1000
        return num(f"{n} menabung Rp{idn(b)} tiap minggu selama {a} minggu, lalu membeli buku Rp{idn(c)}.\nSisa tabungan Rp ...", a * b - c if a * b > c else 0, [a * b, a * b + c], "Total tabungan dulu, lalu kurangi belanja.", "Tabungan − belanja.", S, 5) if a * b > c else t6()
    add("Soal Cerita 2 Langkah", "Soal cerita yang membutuhkan dua langkah hitung.", 4, [t1, t2, t3, t4, t5, t6])

    # 8 Umur & perbandingan
    def age1():
        n = name(); a = R.randint(5, 12); k = R.randint(3, 5)
        return num(f"Umur ayah {k} kali umur {n}. Umur {n} {a} tahun.\nUmur ayah ... tahun.", a * k, [a + k, a * k + a], "Umur ayah = k × umur anak.", f"{k} × {a} = {a * k}.", S, 5)

    def age2():
        n = name(); a = R.randint(6, 12); d = R.randint(20, 30); y = R.randint(2, 10)
        return num(f"Umur ibu {a + d} tahun, umur {n} {a} tahun.\n{y} tahun lagi, selisih umur mereka ... tahun.", d, [d + y, d - y], "Selisih umur selalu tetap.", f"{a + d} − {a} = {d}.", S, 6)

    def age3():
        n = name(); a = R.randint(6, 12); y = R.randint(3, 10)
        return num(f"Umur {n} sekarang {a} tahun.\n{y} tahun lagi umur {n} ... tahun.", a + y, [a - y if a > y else a, a * y], "Tahun mendatang berarti ditambah.", f"{a} + {y} = {a + y}.", S, 4)

    def ratio1():
        a, b = R.choice([(1, 2), (2, 3), (3, 4), (1, 3), (2, 5), (3, 5)]); k = R.randint(3, 10); n1, n2 = two_names()
        return num(f"Kelereng {n1} dan {n2} berbanding {a} : {b}. Jumlah kelereng mereka {(a + b) * k}.\nKelereng {n1} ... butir.", a * k, [b * k, k, (a + b) * k - a], "Bagi jumlah dengan total bagian, lalu kalikan.", f"{(a + b) * k} ÷ {a + b} × {a} = {a * k}.", S, 6, p_input=0.3)

    def ratio2():
        n = name(); a, b = R.choice([(1, 3), (2, 3), (1, 4), (3, 5)]); k = R.randint(3, 9)
        return num(f"Perbandingan banyak kucing dan ayam di kandang {n} adalah {a} : {b}. Banyak kucing {a * k}.\nBanyak ayam ... ekor.", b * k, [a * k + b, b * k + 1, a * b * k], "Cari nilai 1 bagian dulu.", f"1 bagian = {k}; ayam = {b} × {k} = {b * k}.", S, 6, p_input=0.3)

    def avg():
        a, b, c = R.randint(6, 10), R.randint(6, 10), R.randint(6, 10)
        total = a + b + c
        if total % 3:
            c += 3 - total % 3
            if c > 12:
                c -= 3
            total = a + b + c
        if total % 3:
            return avg()
        return num(f"Nilai ulangan tiga mata pelajaran: {a}, {b}, dan {c}.\nRata-ratanya ...", total // 3, [total // 3 + 1, total // 3 - 1, total], "Rata-rata = jumlah ÷ banyak data.", f"({a} + {b} + {c}) ÷ 3 = {total // 3}.", S, 6, p_input=0.3)

    def twice():
        n1, n2 = two_names(); a = R.randint(5, 30)
        return num(f"Uang {n1} dua kali uang {n2}. Uang {n2} Rp{idn(a * 1000)}.\nJumlah uang keduanya Rp ...", a * 3000, [a * 2000, a * 1000], "Uang total = 3 × uang yang lebih sedikit.", f"{idn(a * 1000)} + {idn(a * 2000)} = {idn(a * 3000)}.", S, 6)
    add("Umur & Perbandingan", "Soal umur, perbandingan, dan rata-rata.", 5, [age1, age2, age3, ratio1, ratio2, avg, twice])

    # 9 Peluang & kombinatorika
    def prob_dice():
        k = R.choice([("genap", 3), ("ganjil", 3), ("lebih dari 4", 2), ("kurang dari 3", 2), ("angka 6", 1)])
        a = Fraction(k[1], 6)
        return mk(f"Sebuah dadu dilempar sekali. Peluang muncul mata dadu {k[0]} adalah ...", fr(a), [fr(a), "1/6", "1/2", "1/3", "2/3", "5/6"], "Peluang = kejadian yang diinginkan ÷ semua kejadian (6).", f"{k[1]}/6 = {fr(a)}.", L, 6)

    def prob_ball():
        r, b = R.randint(1, 5), R.randint(1, 5)
        a = Fraction(r, r + b)
        return mk(f"Dalam kantong ada {r} kelereng merah dan {b} kelereng biru. Sebuah diambil tanpa melihat.\nPeluang terambil merah adalah ...", fr(a), [fr(a), fr(Fraction(b, r + b)), fr(Fraction(r, r + b + 1)), fr(Fraction(r + b, r))], "Merah ÷ seluruh kelereng.", f"{r}/{r + b} = {fr(a)}.", L, 6)

    def comb1():
        a, b = R.randint(2, 5), R.randint(2, 4)
        return num(f"Ayu punya {a} baju dan {b} celana.\nBanyak pasangan pakaian berbeda ... pasang", a * b, [a + b, a * b + 1, a * b - 1], "Kalikan banyak pilihan baju dan celana.", f"{a} × {b} = {a * b}.", L, 5)

    def hs():
        n = R.randint(3, 7)
        return num(f"Ada {n} anak. Tiap anak berjabat tangan sekali dengan setiap anak lain.\nBanyak jabat tangan ... kali", n * (n - 1) // 2, [n * n, n * (n - 1), n + 1], "Jabat tangan A-B dan B-A dihitung satu kali.", f"{n} × {n - 1} ÷ 2 = {n * (n - 1) // 2}.", L, 6)

    def arr():
        n = R.choice([3, 4]);
        f = 1
        for i in range(2, n + 1):
            f *= i
        return num(f"Ada {n} anak berbaris dalam satu barisan. Banyak urutan baris yang mungkin ... cara", f, [n * 2, n * n, f + 1], f"Hitung {n} × ... × 1.", f"{n}! = {f}.", L, 6)

    def coin():
        k = R.randint(2, 4)
        return num(f"Sebuah koin dilempar {k} kali. Banyak kemungkinan hasil yang berbeda ... macam", 2 ** k, [2 * k, k * k, 2 ** k + 1], "Tiap lemparan punya 2 hasil, kalikan.", f"2^{k} = {2 ** k}.", L, 6)

    def sock():
        a = R.randint(2, 5)
        return num(f"Ada {a} kaus kaki merah dan {a} biru bercampur dalam gelap.\nMinimal berapa kaus kaki yang diambil agar pasti ada sepasang warna sama? ... buah", 3, [2, a, a + 1] if a + 1 != 3 else [2, a, 4], "Ada dua warna; ambil satu lebih dari jumlah warna.", "Pada pengambilan ke-3 pasti ada yang sewarna.", L, 6)
    add("Peluang & Cara Berhitung", "Peluang sederhana dan banyak cara.", 6, [prob_dice, prob_ball, comb1, hs, arr, coin, sock])

    # 10 Campuran penalaran
    def well():
        h, u, d = R.choice([(10, 3, 2), (12, 4, 3), (8, 3, 1), (7, 2, 1), (15, 5, 3)])
        days = ceil((h - u) / (u - d)) + 1
        return num(f"Seekor katak jatuh ke sumur sedalam {h} m. Tiap hari ia naik {u} m, tiap malam turun {d} m.\nHari ke berapa katak keluar? Hari ke-...", days, [days + 1, days - 1, h - u], "Pada hari terakhir katak langsung keluar tanpa turun lagi.", f"Hari ke-{days}.", L, 6)

    def squares():
        n = R.randint(2, 4); tot = sum(i * i for i in range(1, n + 1))
        return num(f"Banyak persegi (semua ukuran) pada papan {n} × {n} adalah ...", tot, [n * n, tot + 1, tot - 1], f"Hitung 1×1, 2×2, ... sampai {n}×{n}.", f"Jumlah kuadrat 1 sampai {n} = {tot}.", L, 6)

    def mag():
        a, b = R.randint(3, 9), R.randint(2, 8)
        return num(f"Jika ▲ + ■ = {a + b} dan ▲ − ■ = {a - b}, maka ▲ = ...", a, [b, a + b, a - b], "Jumlahkan kedua persamaan, lalu bagi 2.", f"({a + b} + {a - b}) ÷ 2 = {a}.", L, 6, p_input=0.3)

    def balance():
        a = R.randint(2, 6); b = R.randint(2, 6)
        return num(f"Timbangan: 1 apel = {a} kg dan 1 melon = {b} apel.\nBerat 1 melon ... kg", a * b, [a + b, a * b + a], "Berat melon = banyak apel × berat apel.", f"{b} × {a} = {a * b}.", L, 5)

    def clock_ring():
        a, b = R.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 6)])
        l = a * b // gcd(a, b)
        return num(f"Lampu A berkedip tiap {a} detik, lampu B tiap {b} detik. Keduanya berkedip bersama pada detik ke-0.\nKedip bersama berikutnya pada detik ke-...", l, [a * b if a * b != l else l + 1, l + a, a + b], "Cari KPK dari kedua bilangan.", f"KPK {a} dan {b} = {l}.", L, 6)

    def handshake_stairs():
        n = R.randint(5, 9)
        return num(f"Seekor semut naik tangga {n} anak tangga. Sekali langkah ia dapat naik 1 atau 2 anak tangga.\nBanyak cara ia mencapai puncak (mulai: 1 anak tangga=1 cara, 2 anak tangga=2 cara) ... cara", [1, 1, 2, 3, 5, 8, 13, 21, 34, 55][n], [[1, 1, 2, 3, 5, 8, 13, 21, 34, 55][n] + 1, [1, 1, 2, 3, 5, 8, 13, 21, 34, 55][n] - 1, n * 2], "Banyak cara ke tangga n = jumlah cara ke n−1 dan n−2.", "Pola Fibonacci.", L, 6)

    def logic_pick():
        a, b = R.sample(NAMES, 2); x = R.randint(2, 9)
        return mk(f"{a} berkata: \"Bilangan itu lebih dari {x} dan kurang dari {x + 3}.\" Bilangan bulat yang mungkin ...", f"{x + 1} atau {x + 2}", [f"{x + 1} atau {x + 2}", f"{x} atau {x + 3}", f"{x + 3}", f"{x}"], "Perhatikan batas 'lebih dari' dan 'kurang dari'.", f"Bilangannya {x + 1} atau {x + 2}.", L, 5)
    add("Penalaran Campuran", "Teka-teki dan penalaran tingkat lanjut.", 6, [well, squares, mag, balance, clock_ring, handshake_stairs, logic_pick])
    return M
