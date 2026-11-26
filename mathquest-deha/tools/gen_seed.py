"""Membuat database/03_seed_content.sql untuk KELAS 1:
   4 wilayah x 10 misi, soal tiap misi, Boss Battle, dan tantangan harian.
Jalankan:  python3 tools/gen_seed.py
Semua kunci jawaban dihitung oleh kode lalu diperiksa ulang secara terpisah (verify_arith).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_lib import R, build, validate, mk
import g1_common as C
import g1_a, g1_b

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'database', '03_seed_content.sql')
REGIONS = [g1_a.region1, g1_a.region2, g1_b.region3, g1_b.region4]
BOSS_POOL = 24


def per_mission(mi):
    return 6 if mi <= 5 else 8        # misi awal 6 soal, misi akhir 8 soal (rentang 5–10)


# ---------------------------------------------------------------- harian
def cepat_templates():
    def a():
        x = R.randint(1, 12); y = R.randint(1, 20 - x)
        return C.ch(f"{x} + {y} = ...", x + y, "", f"{x} + {y} = {x + y}.", 'hitung', cap=20, p_input=.25)

    def b():
        x = R.randint(5, 20); y = R.randint(1, x - 1)
        return C.ch(f"{x} − {y} = ...", x - y, "", f"{x} − {y} = {x - y}.", 'hitung', cap=20, p_input=.25)

    def c():
        x = R.randint(1, 10)
        return C.ch(f"{x} + {x} = ...", 2 * x, "", f"{x} + {x} = {2 * x}.", 'hitung', cap=20, p_input=.25)

    def d():
        x = R.randint(1, 9)
        return C.ch(f"{x} + ... = 10", 10 - x, "", f"{x} + {10 - x} = 10.", 'hitung', cap=10, p_input=.25)

    def e():
        x = R.randint(1, 9); y = R.randint(1, 10 - x)
        return C.ch(f"{x} + {y} = ...", x + y, "", f"{x} + {y} = {x + y}.", 'hitung', cap=10, p_input=.25)
    return [a, b, c, d, e]


def logika_templates(r2, r3):
    # teka-teki logika: pola, benda berbeda, kelompok, teka-teki benda & bilangan
    idx2 = [0, 1, 6, 9]
    idx3 = [0, 1, 6]
    out = []
    for i in idx2:
        out += r2[i]['tpls']
    for i in idx3:
        out += r3[i]['tpls']
    return out


def cerita_templates(r4):
    out = []
    for i in (0, 1, 2, 3, 4, 5, 6, 7):
        out += r4[i]['tpls']
    return out


# ---------------------------------------------------------------- pemeriksaan jawaban independen
def verify_arith(q):
    """Hitung ulang soal aritmetika polos dari teks; kembalikan True/False/None (tak dapat diperiksa)."""
    p = q['prompt'].strip()
    m = re.fullmatch(r"(\d+) ([+−]) (\d+) = \.\.\.", p)
    if m:
        a, op, b = int(m[1]), m[2], int(m[3])
        return str(a + b if op == '+' else a - b) == q['answer']
    m = re.fullmatch(r"(\d+) ([+−]) \.\.\. = (\d+)", p)
    if m:
        a, op, s = int(m[1]), m[2], int(m[3])
        return str(s - a if op == '+' else a - s) == q['answer']
    m = re.fullmatch(r"(\d+) ([+−]) ❓ = (\d+)", p)
    if m:
        a, op, s = int(m[1]), m[2], int(m[3])
        return str(s - a if op == '+' else a - s) == q['answer']
    m = re.fullmatch(r"❓ ([+−]) (\d+) = (\d+)", p)
    if m:
        op, b, s = m[1], int(m[2]), int(m[3])
        return str(s - b if op == '+' else s + b) == q['answer']
    m = re.fullmatch(r"Benar atau salah\?\n(\d+) ([+−]) (\d+) = (\d+)", p)
    if m:
        a, op, b, s = int(m[1]), m[2], int(m[3]), int(m[4])
        return (q['answer'] == 'Benar') == ((a + b if op == '+' else a - b) == s)
    m = re.fullmatch(r"Benar atau salah\?\n(\d+) ([<>]) (\d+)", p)
    if m:
        a, op, b = int(m[1]), m[2], int(m[3])
        return (q['answer'] == 'Benar') == ((a > b) if op == '>' else (a < b))
    m = re.fullmatch(r"(\d+) \.\.\. (\d+)\nTanda yang tepat adalah \.\.\.", p)
    if m:
        a, b = int(m[1]), int(m[2])
        return q['answer'] == ('>' if a > b else '<' if a < b else '=')
    return None


def check_unique_correct(q):
    """Pilihan ganda: tepat satu pilihan yang sama dengan kunci."""
    if q['options'] is None:
        return True
    return q['options'].count(q['answer']) == 1


# ---------------------------------------------------------------- SQL
def sql(s):
    return "'" + str(s).replace("'", "''") + "'"


def qrow(kind, q, order, mission_id=None, region_id=None, category=None, grade=1):
    opts = 'null' if q['options'] is None else sql(json.dumps(q['options'], ensure_ascii=False)) + '::jsonb'
    return "(" + ", ".join([
        sql(kind), 'null' if mission_id is None else str(mission_id), 'null' if region_id is None else str(region_id),
        'null' if category is None else sql(category), str(grade),
        sql('choice' if q['options'] is not None else 'input'), sql(q['prompt']), opts, sql(q['answer']),
        sql(q['hint']) if q['hint'] else 'null', sql(q['expl']) if q['expl'] else 'null', sql(q['topic']), str(order)]) + ")"


COLS = "(kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order)"


def main():
    regions = [fn() for fn in REGIONS]
    out = ["-- =====================================================================",
           "--  MATHQUEST DEHA (KELAS 1) — 4 wilayah x 10 misi, soal misi, Boss Battle, tantangan harian",
           "--  DIHASILKAN OTOMATIS oleh tools/gen_seed.py (kunci jawaban dihitung & diperiksa kode).",
           "--  Jalankan KETIGA, setelah 01_schema.sql dan 02_seed_static.sql.",
           "-- ====================================================================="]
    stats = dict(missions=0, mission_q=0, boss_q=0, cepat=0, logika=0, cerita=0)
    allq = []
    verified = 0

    def keep(q, label):
        nonlocal verified
        validate(q, label)
        assert check_unique_correct(q), ("pilihan ganda ambigu", label, q)
        v = verify_arith(q)
        if v is False:
            raise AssertionError(f"JAWABAN SALAH: {label}: {q['prompt']!r} => {q['answer']!r}")
        if v:
            verified += 1
        allq.append(q)

    for ri, ms in enumerate(regions, start=1):
        assert len(ms) == 10, f"wilayah {ri} harus 10 misi"
        out.append(f"\n-- ===== Wilayah {ri} =====")
        for mi, m in enumerate(ms, start=1):
            mid = ri * 100 + mi
            out.append(f"insert into public.missions (id, region_id, number, title, description, grade) values "
                       f"({mid}, {ri}, {mi}, {sql(m['title'])}, {sql(m['desc'])}, 1) on conflict (id) do nothing;")
            qs = build(m['tpls'], per_mission(mi), m['title'])
            rows = []
            for k, q in enumerate(qs, start=1):
                keep(q, m['title'])
                rows.append(qrow('mission', q, k, mission_id=mid))
            out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")
            stats['missions'] += 1; stats['mission_q'] += len(qs)
        # Boss: kumpulan soal dari 5 misi terakhir (lebih sulit); tiap pertarungan mengambil 10 acak
        hard = [t for m in ms[5:] for t in m['tpls']]
        bq = build(hard, BOSS_POOL, f"boss {ri}")
        rows = []
        for k, q in enumerate(bq, start=1):
            keep(q, f"boss{ri}")
            rows.append(qrow('boss', q, k, region_id=ri))
        out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")
        stats['boss_q'] += len(bq)

    r2, r3, r4 = regions[1], regions[2], regions[3]
    out.append("\n-- ===== Tantangan harian (kelas 1) =====")
    for cat, per, tp in (('cepat', 40, cepat_templates()), ('logika', 24, logika_templates(r2, r3)), ('cerita', 24, cerita_templates(r4))):
        qs = build(tp, per, f"harian {cat}")
        rows = []
        for k, q in enumerate(qs, start=1):
            q = dict(q)
            if cat in ('logika', 'cerita'):
                q['topic'] = cat
            keep(q, f"harian {cat}")
            rows.append(qrow('daily', q, k, category=cat, grade=1))
            stats[cat] += 1
        out.append(f"insert into public.questions {COLS} values\n  " + ",\n  ".join(rows) + "\non conflict do nothing;")

    out.append("\n-- Selesai.")
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write("\n".join(out) + "\n")
    print(json.dumps(stats), "| total soal:", len(allq), "| diperiksa ulang otomatis:", verified, "| file:", os.path.normpath(OUT))


if __name__ == '__main__':
    main()
