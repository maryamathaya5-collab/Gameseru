-- =====================================================================
--  MATHQUEST DEHA (KELAS 1) — Data awal statis (aturan, level, wilayah, badge, toko)
--  Jalankan KEDUA, setelah 01_schema.sql.
-- =====================================================================

-- Kode pendaftaran guru. WAJIB diganti (bisa lewat Dasbor Guru > Kelas & Siswa).
insert into public.app_settings (key, value) values ('teacher_code', 'GURU-DEHA-2026')
on conflict (key) do nothing;

insert into public.game_rules (key, value, label) values
  ('correct_points',    10,  'Poin jawaban benar'),
  ('nohint_bonus',       5,  'Bonus poin menjawab benar tanpa bantuan'),
  ('mission_points',    50,  'Poin menyelesaikan 1 misi (bawaan)'),
  ('region_points',    200,  'Poin menyelesaikan 1 wilayah'),
  ('daily_points',      30,  'Poin menyelesaikan misi harian (3 tantangan)'),
  ('boss_points',      100,  'Poin mengalahkan Boss Battle'),
  ('coins_mission',      5,  'Koin menyelesaikan 1 misi (bawaan)'),
  ('coins_5missions',   15,  'Bonus koin setiap kelipatan 5 misi selesai'),
  ('coins_region',      30,  'Koin menyelesaikan 1 wilayah'),
  ('coins_daily',        5,  'Koin menyelesaikan misi harian'),
  ('coins_boss',        20,  'Koin mengalahkan Boss Battle'),
  ('star3_pct',         90,  'Batas % benar untuk 3 bintang'),
  ('star2_pct',         70,  'Batas % benar untuk 2 bintang'),
  ('star1_pct',         50,  'Batas % benar untuk 1 bintang (misi selesai)'),
  ('boss_pass_pct',     60,  'Batas % benar untuk lulus Boss Battle'),
  ('boss_seconds',     600,  'Waktu Boss Battle (detik)'),
  ('cepat_pass_pct',    60,  'Batas % benar tantangan Hitung Cepat')
on conflict (key) do nothing;

insert into public.levels (level, name, min_xp, emoji) values
  (1, 'Pemula Angka',      0, '🌱'),
  (2, 'Penjelajah Angka',  100, '🧭'),
  (3, 'Pemburu Pola',      250, '🔍'),
  (4, 'Ahli Hitung',       500, '🧮'),
  (5, 'Master Logika',     800, '🧠'),
  (6, 'Math Champion',    1200, '🏅'),
  (7, 'MathQuest Legend', 1700, '👑')
on conflict (level) do nothing;

insert into public.regions (id, slug, name, emoji, topics, color, sort_order) values
  (1, 'desa',   'Desa Angka',       '🏡', 'Perkenalan matematika: bilangan, tambah, kurang', '#8BD450', 1),
  (2, 'hutan',  'Hutan Logika',     '🌲', 'Logika: membedakan, mengelompokkan, teka-teki',    '#3FA45B', 2),
  (3, 'gunung', 'Gunung Penalaran', '⛰️', 'Penalaran: pola, urutan, bilangan yang hilang',    '#7CC6F2', 3),
  (4, 'istana', 'Istana Cerita',    '🏰', 'Soal cerita: tambah, kurang, dan uang',            '#FFC83D', 4)
on conflict (id) do nothing;

insert into public.badges (code, name, emoji, description, criteria, threshold, region_id, topic, sort_order) values
  ('number_hunter',    'Number Hunter',    '🔢', 'Selesaikan 10 misi di Desa Angka.',                          'region_missions',  10, 1, null,     1),
  ('speed_calculator', 'Speed Calculator', '⚡', 'Selesaikan 3 tantangan Hitung Cepat harian.',                'daily_cepat',       3, null, null,  2),
  ('logic_master',     'Logic Master',     '🧩', 'Jawab benar 10 teka-teki logika yang berbeda.',              'topic_correct',    10, null, 'logika', 3),
  ('pattern_finder',   'Pattern Finder',   '🔍', 'Selesaikan 5 misi di Gunung Penalaran.',                     'region_missions',   5, 3, null,     4),
  ('story_hero',       'Story Hero',       '📖', 'Kuasai Istana Cerita: semua misi minimal ⭐⭐.',             'region_min_stars',  2, 4, null,     5),
  ('daily_warrior',    'Daily Warrior',    '🔥', 'Bermain 7 hari berturut-turut.',                             'streak',            7, null, null,  6),
  ('math_champion',    'Math Champion',    '🏆', 'Selesaikan satu wilayah petualangan.',                       'regions_done',      1, null, null,  7),
  ('mathquest_legend', 'MathQuest Legend', '👑', 'Taklukkan seluruh empat wilayah!',                           'regions_done',      4, null, null,  8),
  ('boss_1', 'Penakluk Raja Angka',       '🥇', 'Kalahkan Boss Battle di Desa Angka.',        'boss_region', 1, 1, null, 9),
  ('boss_2', 'Penakluk Naga Logika',      '🐉', 'Kalahkan Boss Battle di Hutan Logika.',      'boss_region', 1, 2, null, 10),
  ('boss_3', 'Penakluk Raksasa Pola',     '🗻', 'Kalahkan Boss Battle di Gunung Penalaran.',  'boss_region', 1, 3, null, 11),
  ('boss_4', 'Penakluk Penyihir Cerita',  '🧙', 'Kalahkan Boss Battle di Istana Cerita.',     'boss_region', 1, 4, null, 12),
  ('daily_consistent', 'Harian Konsisten', '📅', 'Selesaikan 3 misi harian lengkap di 5 hari berbeda.',       'daily_full_days',   5, null, null,  13),
  ('star_collector',   'Kolektor Bintang', '🌟', 'Kumpulkan 30 bintang.',                                      'stars_total',      30, null, null,  14)
on conflict (code) do nothing;

insert into public.shop_items (id, name, category, slot, emoji, price, sort_order) values
  -- Kostum: topi
  ('hat_baret',   'Topi Baret',        'kostum', 'hat', '🧢',  30, 1),
  ('hat_helm',    'Helm Petualang',    'kostum', 'hat', '⛑️',  50, 2),
  ('hat_koboi',   'Topi Koboi',        'kostum', 'hat', '🤠',  60, 3),
  ('hat_sulap',   'Topi Sulap',        'kostum', 'hat', '🎩',  70, 4),
  ('hat_wisuda',  'Topi Wisuda',       'kostum', 'hat', '🎓',  90, 5),
  ('hat_mahkota', 'Mahkota Emas',      'kostum', 'hat', '👑', 150, 6),
  -- Kostum: baju
  ('out_kaos',    'Kaos Angka',        'kostum', 'outfit', '👕', 25, 10),
  ('out_rompi',   'Rompi Penjelajah',  'kostum', 'outfit', '🦺', 50, 11),
  ('out_karate',  'Baju Karate',       'kostum', 'outfit', '🥋', 70, 12),
  ('out_jas',     'Jas Ilmuwan',       'kostum', 'outfit', '🥼', 90, 13),
  ('out_jubah',   'Jubah Petualang',   'kostum', 'outfit', '🧥', 110, 14),
  -- Aksesori karakter
  ('acc_pita',    'Pita Manis',        'aksesori', 'accessory', '🎀',  20, 20),
  ('acc_syal',    'Syal Hangat',       'aksesori', 'accessory', '🧣',  30, 21),
  ('acc_kacamata','Kacamata Keren',    'aksesori', 'accessory', '🕶️', 35, 22),
  ('acc_medali',  'Medali Juara',      'aksesori', 'accessory', '🏅',  60, 23),
  ('acc_permata', 'Permata Ajaib',     'aksesori', 'accessory', '💎',  80, 24),
  -- Perlengkapan petualangan
  ('gear_senter', 'Senter',            'perlengkapan', 'gear', '🔦',  30, 30),
  ('gear_ransel', 'Ransel Petualang',  'perlengkapan', 'gear', '🎒',  40, 31),
  ('gear_peta',   'Peta Harta',        'perlengkapan', 'gear', '🗺️',  45, 32),
  ('gear_kompas', 'Kompas Emas',       'perlengkapan', 'gear', '🧭',  45, 33),
  ('gear_teropong','Teropong',         'perlengkapan', 'gear', '🔭',  55, 34),
  ('gear_pedang', 'Pedang Angka',      'perlengkapan', 'gear', '⚔️', 100, 35),
  ('gear_perisai','Perisai Logika',    'perlengkapan', 'gear', '🛡️', 100, 36),
  ('gear_tongkat','Tongkat Ajaib',     'perlengkapan', 'gear', '🪄', 120, 37),
  -- Hiasan profil (bingkai)
  ('frame_cerah', 'Bingkai Pagi Cerah',  'hiasan', 'frame', '🌤️', 30, 40),
  ('frame_hutan', 'Bingkai Hutan',       'hiasan', 'frame', '🌳', 40, 41),
  ('frame_langit','Bingkai Langit Biru', 'hiasan', 'frame', '☁️', 40, 42),
  ('frame_senja', 'Bingkai Senja',       'hiasan', 'frame', '🌇', 60, 43),
  ('frame_bintang','Bingkai Bintang',    'hiasan', 'frame', '✨', 80, 44)
on conflict (id) do nothing;
