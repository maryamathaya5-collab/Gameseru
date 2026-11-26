"""Membuat supabase/03_seed_content.sql (60 misi, soal misi, Boss Battle, tantangan harian).
Jalankan:  python3 tools/gen_seed.py
Semua kunci jawaban dihitung oleh kode (bukan diketik manual) dan divalidasi.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_lib import *
import gen_r12, gen_r34, gen_r56

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'supabase', '03_seed_content.sql')
REGIONS = [gen_r12.region1, gen_r12.region2, gen_r34.region3, gen_r34.region4, gen_r56.region5, gen_r56.region6]
PER_MISSION = 10
BOSS_POOL = 24


# ---------------------------------------------------------------- harian
def cepat_templates(g):
    T = []
    if g == 1:
        def a():
            x = R.randint(1, 12); y = R.randint(1, 20 - x)
            return num(f"{x} + {y} = ...", x + y, [x + y + 1, x + y - 1], "", f"{x} + {y} = {x + y}.", 'hitung', 1, p_input=.3)

        def b():
            x = R.randint(5, 20); y = R.randint(1, x - 1)
            return num(f"{x} − {y} = ...", x - y, [x - y + 1, x - y - 1], "", f"{x} − {y} = {x - y}.", 'hitung', 1, p_input=.3)

        def c():
            x = R.randint(1, 10)
            return num(f"{x} + {x} = ...", 2 * x, [2 * x + 1, 2 * x - 1, x], "", f"{x} + {x} = {2 * x}.", 'hitung', 1, p_input=.3)

        def d():
            x = R.randint(1, 9)
            return num(f"{x} + ... = 10", 10 - x, [x, 10 - x + 1, 10 - x - 1 if 10 - x > 1 else 4], "", f"10 − {x} = {10 - x}.", 'hitung', 1, p_input=.3)
        T = [a, b, c, d]
    elif g == 2:
        def a():
            x, y = R.randint(11, 60), R.randint(11, 39)
            return num(f"{x} + {y} = ...", x + y, [x + y + 10, x + y - 10, x + y + 1], "", f"{x} + {y} = {x + y}.", 'hitung', 2, p_input=.3)

        def b():
            x = R.randint(40, 99); y = R.randint(11, x - 5)
            return num(f"{x} − {y} = ...", x - y, [x - y + 10, x - y - 10, x - y + 1], "", f"{x} − {y} = {x - y}.", 'hitung', 2, p_input=.3)

        def c():
            k = R.choice([2, 5, 10]); m = R.randint(2, 10)
            return num(f"{k} × {m} = ...", k * m, [k * m + k, k * m - k, k + m], "", f"{k} × {m} = {k * m}.", 'hitung', 2, p_input=.3)

        def d():
            x = R.randint(2, 20) * 2
            return num(f"Setengah dari {x} adalah ...", x // 2, [x // 2 + 1, x // 2 - 1, x * 2], "", f"{x} ÷ 2 = {x // 2}.", 'hitung', 2, p_input=.3)
        T = [a, b, c, d]
    elif g == 3:
        def a():
            x, y = R.randint(2, 10), R.randint(2, 10)
            return num(f"{x} × {y} = ...", x * y, [x * y + x, x * y - y, x * y + 1], "", f"{x} × {y} = {x * y}.", 'hitung', 3, p_input=.3)

        def b():
            x, y = R.randint(2, 10), R.randint(2, 10)
            return num(f"{x * y} ÷ {x} = ...", y, [y + 1, y - 1, x], "", f"{x} × {y} = {x * y}.", 'hitung', 3, p_input=.3)

        def c():
            x, y = R.randint(120, 500), R.randint(110, 400)
            return num(f"{x} + {y} = ...", x + y, [x + y + 10, x + y - 10, x + y + 100], "", f"{x} + {y} = {x + y}.", 'hitung', 3, p_input=.3)

        def d():
            x = R.randint(500, 900); y = R.randint(110, 400)
            return num(f"{x} − {y} = ...", x - y, [x - y + 10, x - y - 10, x - y + 100], "", f"{x} − {y} = {x - y}.", 'hitung', 3, p_input=.3)
        T = [a, b, c, d]
    elif g == 4:
        def a():
            x, y = R.randint(12, 60), R.randint(2, 9)
            return num(f"{x} × {y} = ...", x * y, [x * y + 10, x * y - 10, x * y + y], "", f"{x} × {y} = {x * y}.", 'hitung', 4, p_input=.3)

        def b():
            y, q = R.randint(2, 9), R.randint(11, 40)
            return num(f"{y * q} ÷ {y} = ...", q, [q + 1, q - 1, q + 10], "", f"{y} × {q} = {y * q}.", 'hitung', 4, p_input=.3)

        def c():
            x, y = R.randint(1200, 5000), R.randint(500, 4000)
            return num(f"{idn(x)} + {idn(y)} = ...", x + y, [x + y + 100, x + y - 100, x + y + 1000], "", f"{idn(x)} + {idn(y)} = {idn(x + y)}.", 'hitung', 4, p_input=.3)

        def d():
            n = R.randint(1000, 9999)
            return num(f"Bulatkan {idn(n)} ke ratusan terdekat: ...", rhu(n, 100), [n // 100 * 100, (n // 100 + 1) * 100, rhu(n, 1000)], "", f"Hasilnya {idn(rhu(n, 100))}.", 'hitung', 4, p_input=.2)
        T = [a, b, c, d]
    elif g == 5:
        def a():
            x, y = R.randint(11, 25), R.randint(11, 25)
            return num(f"{x} × {y} = ...", x * y, [x * y + 10, x * y - 10, x * y + x], "", f"{x} × {y} = {x * y}.", 'hitung', 5, p_input=.4)

        def b():
            x, y = R.randint(11, 99), R.randint(11, 99)
            return num(f"{dec(x / 10)} + {dec(y / 10)} = ...", (x + y) / 10, [(x + y) / 10 + .1, (x + y) / 10 - .1, (x + y) / 100], "", "", 'hitung', 5, p_input=.3)

        def c():
            d_, k = R.choice([2, 3, 4, 5, 10]), R.randint(2, 9)
            n = R.randint(1, d_ - 1)
            return num(f"{n}/{d_} dari {d_ * k} = ...", n * k, [n * k + k, d_ * k - n * k if d_ * k - n * k != n * k else n * k + 1, k], "", f"{d_ * k} ÷ {d_} × {n} = {n * k}.", 'hitung', 5, p_input=.3)

        def d():
            p = R.choice([10, 50]); b_ = R.choice([20, 40, 60, 80, 120, 200])
            return num(f"{p}% dari {b_} = ...", p * b_ // 100, [p * b_ // 100 + 5, b_ - p * b_ // 100 if b_ - p * b_ // 100 != p * b_ // 100 else b_, p], "", f"{p}% × {b_} = {p * b_ // 100}.", 'hitung', 5, p_input=.3)
        T = [a, b, c, d]
    else:
        def a():
            p = R.choice([10, 20, 25, 50, 75]); b_ = R.choice([40, 60, 80, 120, 200, 400])
            return num(f"{p}% dari {b_} = ...", p * b_ // 100, [p * b_ // 100 + 10, b_ - p * b_ // 100 if b_ - p * b_ // 100 != p * b_ // 100 else b_ + 1, p], "", f"{p}% × {b_} = {p * b_ // 100}.", 'hitung', 6, p_input=.3)

        def b():
            n = R.randint(3, 16)
            return num(f"{n}² = ...", n * n, [n * 2, n * n + n, n * n - n], "", f"{n} × {n} = {n * n}.", 'hitung', 6, p_input=.3)

        def c():
            x, y, z = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9)
            return num(f"{x} + {y} × {z} = ...", x + y * z, [(x + y) * z, x + y + z, x * y + z], "", f"{y} × {z} = {y * z}; + {x} = {x + y * z}.", 'hitung', 6, p_input=.3)

        def d():
            x, y = R.randint(-9, 9), R.randint(-9, 9)
            Y = f"({y})" if y < 0 else str(y)
            return num(f"{x} + {Y} = ...", x + y, [x - y, -(x + y), x + y + 2], "", f"{x} + {Y} = {x + y}.", 'hitung', 6, p_input=.3, lo=None)

        def e():
            n = R.randint(3, 15)
            return num(f"√{n * n} = ...", n, [n + 1, n - 1, n * 2], "", f"{n} × {n} = {n * n}.", 'hitung', 6, p_input=.3)
        T = [a, b, c, d, e]
    return T


def logika_templates(g, r6):
    idx = {1: [2], 2: [2, 0], 3: [0, 3, 4], 4: [3, 4, 1], 5: [1, 4, 3], 6: [8, 9, 1]}[g]
    out = []
    for i in idx:
        out += r6[i]['tpls']
    return out


def cerita_templates(g, r4, r3, r6):
    def s_add():
        n = name(); t, _ = thing(); a = R.randint(2, 10); b = R.randint(1, 20 - a)
        return num(f"{n} punya {a} {t}. Ia diberi {b} {t} lagi.\nSekarang {n} punya ... {t}.", a + b, [a, b, a + b + 1], "Digabung berarti ditambah.", f"{a} + {b} = {a + b}.", 'cerita', 1)

    def s_sub():
        n = name(); t, _ = thing(); a = R.randint(6, 20); b = R.randint(1, a - 1)
        return num(f"{n} punya {a} {t}. Ia memakan {b} {t}.\nSisa {t} {n} ... buah.", a - b, [a + b, a - b + 1], "Dimakan berarti berkurang.", f"{a} − {b} = {a - b}.", 'cerita', 1)

    def s_two():
        n = name(); t, _ = thing(); a = R.randint(2, 6)
        return num(f"{n} punya {a} kantong. Tiap kantong berisi 2 {t}.\nSemuanya ada ... {t}.", a * 2, [a + 2, a * 2 + 1], "Hitung loncat dua-dua.", f"{a} × 2 = {a * 2}.", 'cerita', 2)

    def s_add2():
        n = name(); t, _ = thing(); a = R.randint(20, 60); b = R.randint(11, 39)
        return num(f"{n} memiliki {a} {t}. Ibu memberinya {b} {t} lagi.\nSekarang {n} punya ... {t}.", a + b, [a + b + 10, a + b - 10], "Gabungkan dengan penjumlahan.", f"{a} + {b} = {a + b}.", 'cerita', 2)

    def s_sub2():
        n = name(); t, _ = thing(); a = R.randint(50, 99); b = R.randint(11, 39)
        return num(f"Ada {a} {t} di rak. {n} mengambil {b} {t}.\nSisa {t} di rak ... buah.", a - b, [a + b, a - b + 10], "Diambil berarti dikurangi.", f"{a} − {b} = {a - b}.", 'cerita', 2)
    if g == 1:
        return [s_add, s_sub]
    if g == 2:
        return [s_two, s_add2, s_sub2, s_add, s_sub]
    if g == 3:
        return r6[5]['tpls']
    if g == 4:
        return r6[6]['tpls']
    if g == 5:
        return r6[7]['tpls'] + [r4[9]['tpls'][i] for i in (0, 1, 5)] + [r3[8]['tpls'][i] for i in (4, 5)]
    return r6[7]['tpls'] + r4[9]['tpls'] + [r3[9]['tpls'][i] for i in (4, 5, 6)]


# ---------------------------------------------------------------- SQL
def sql(s):
    return "'" + str(s).replace("'", "''") + "'"


def qrow(kind, q, order, mission_id=None, region_id=None, category=None, grade=None):
    opts = 'null' if q['options'] is None else sql(json.dumps(q['options'], ensure_ascii=False)) + '::jsonb'
    return "(" + ", ".join([
        sql(kind), 'null' if mission_id is None else str(mission_id), 'null' if region_id is None else str(region_id),
        'null' if category is None else sql(category), str(grade if grade is not None else q['grade']),
        sql('choice' if q['options'] is not None else 'input'), sql(q['prompt']), opts, sql(q['answer']),
        sql(q['hint']) if q['hint'] else 'null', sql(q['expl']) if q['expl'] else 'null', sql(q['topic']), str(order)]) + ")"


COLS = "(kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order)"


def main():
    regions = [fn() for fn in REGIONS]
    out = ["-- =====================================================================",
           "--  MATHQUEST DEHA — Konten: 60 misi, soal misi, Boss Battle, tantangan harian",
           "--  DIHASILKAN OTOMATIS oleh tools/gen_seed.py (kunci jawaban dihitung kode).",
           "--  Jalankan KETIGA, setelah 01_schema.sql dan 02_seed_static.sql. Aman diulang.",
           "-- ====================================================================="]
    stats = dict(missions=0, mission_q=0, boss_q=0, cepat=0, logika=0, cerita=0)
    allq = []

    for ri, ms in enumerate(regions, start=1):
        assert len(ms) == 10, f"wilayah {ri} harus 10 misi"
        out.append(f"\n-- ===== Wilayah {ri} =====")
        for mi, m in enumerate(ms, start=1):
            mid = ri * 100 + mi
            out.append(f"insert into public.missions (id, region_id, number, title, description, grade) values "
                       f"({mid}, {ri}, {mi}, {sql(m['title'])}, {sql(m['desc'])}, {m['grade']}) on conflict (id) do nothing;")
            qs = build(m['tpls'], PER_MISSION, m['title'])
            rows = []
            for k, q in enumerate(qs, start=1):
                validate(q, m['title'])
                rows.append(qrow('mission', q, k, mission_id=mid))
                allq.append(q)
            out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")
            stats['missions'] += 1; stats['mission_q'] += len(qs)
        # Boss: kumpulan soal dari 5 misi terakhir (lebih sulit); tiap pertarungan mengambil 10 acak
        hard = [t for m in ms[5:] for t in m['tpls']]
        bq = build(hard, BOSS_POOL, f"boss {ri}")
        rows = []
        for k, q in enumerate(bq, start=1):
            validate(q, f"boss{ri}")
            rows.append(qrow('boss', q, k, region_id=ri))
            allq.append(q)
        out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")
        stats['boss_q'] += len(bq)

    # harian
    r3, r4, r6 = regions[2], regions[3], regions[5]
    out.append("\n-- ===== Tantangan harian =====")
    for cat, per in (('cepat', 30), ('logika', 15), ('cerita', 15)):
        rows = []
        for g in range(1, 7):
            if cat == 'cepat':
                tp = cepat_templates(g)
            elif cat == 'logika':
                tp = logika_templates(g, r6)
            else:
                tp = cerita_templates(g, r4, r3, r6)
            qs = build(tp, per, f"harian {cat} kelas {g}")
            for k, q in enumerate(qs, start=1):
                q = dict(q); q['grade'] = g
                if cat == 'logika':
                    q['topic'] = 'logika'
                if cat == 'cerita':
                    q['topic'] = 'cerita'
                validate(q, f"harian {cat}")
                rows.append(qrow('daily', q, k, category=cat, grade=g))
                allq.append(q)
                stats[cat] += 1
        out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")

    out.append("\n-- Selesai.")
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write("\n".join(out) + "\n")
    print(json.dumps(stats), "| total soal:", len(allq), "| file:", os.path.normpath(OUT))


if __name__ == '__main__':
    main()
