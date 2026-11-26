-- =====================================================================
--  MATHQUEST DEHA (KELAS 1) — 4 wilayah x 10 misi, soal misi, Boss Battle, tantangan harian
--  DIHASILKAN OTOMATIS oleh tools/gen_seed.py (kunci jawaban dihitung & diperiksa kode).
--  Jalankan KETIGA, setelah 01_schema.sql dan 02_seed_static.sql.
-- =====================================================================

-- ===== Wilayah 1 =====
insert into public.missions (id, region_id, number, title, description, grade) values (101, 1, 1, 'Menghitung Benda', 'Menghitung banyak benda 1–10 dan membaca angka.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 101, null, null, 1, 'choice', 'Ada berapa kucing?
🐱 🐱 🐱 🐱 🐱 🐱 🐱', '["6", "7", "8"]'::jsonb, '7', 'Tunjuk gambarnya satu per satu sambil menghitung.', 'Ada 7 kucing.', 'hitung', 1),
  ('mission', 101, null, null, 1, 'choice', 'Angka 4 dibaca ...', '["empat", "sepuluh", "sembilan"]'::jsonb, 'empat', 'Ucapkan angkanya pelan-pelan.', '4 dibaca empat.', 'hitung', 2),
  ('mission', 101, null, null, 1, 'choice', 'Ada berapa anjing?
🐶 🐶 🐶 🐶 🐶 🐶 🐶 🐶 🐶 🐶', '["9", "10", "8"]'::jsonb, '10', 'Tunjuk gambarnya satu per satu sambil menghitung.', 'Ada 10 anjing.', 'hitung', 3),
  ('mission', 101, null, null, 1, 'choice', 'Angka berapa yang artinya "empat"?', '["2", "4", "10"]'::jsonb, '4', 'Baca kata lalu cari angkanya.', 'Empat ditulis 4.', 'hitung', 4),
  ('mission', 101, null, null, 1, 'choice', 'Ada berapa stroberi?
🍓 🍓 🍓 🍓', '["2", "3", "4"]'::jsonb, '4', 'Tunjuk gambarnya satu per satu sambil menghitung.', 'Ada 4 stroberi.', 'hitung', 5),
  ('mission', 101, null, null, 1, 'choice', 'Ada berapa bunga?
🌸 🌸 🌸 🌸', '["6", "2", "4"]'::jsonb, '4', 'Tunjuk gambarnya satu per satu sambil menghitung.', 'Ada 4 bunga.', 'hitung', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (102, 1, 2, 'Mengenal Bilangan 1–10', 'Angka sebelum, sesudah, dan di antara.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 102, null, null, 1, 'choice', 'Angka di antara 7 dan 9 adalah ...', '["7", "8", "6"]'::jsonb, '8', 'Cari angka yang ada di tengah.', '7, 8, 9.', 'hitung', 1),
  ('mission', 102, null, null, 1, 'choice', 'Setelah angka 7 adalah angka ...', '["9", "8", "6"]'::jsonb, '8', 'Hitung maju satu dari 7.', '7, 8.', 'hitung', 2),
  ('mission', 102, null, null, 1, 'choice', 'Angka di antara 6 dan 8 adalah ...', '["7", "5", "6"]'::jsonb, '7', 'Cari angka yang ada di tengah.', '6, 7, 8.', 'hitung', 3),
  ('mission', 102, null, null, 1, 'choice', 'Angka berapa yang artinya "lima"?', '["4", "2", "5"]'::jsonb, '5', 'Baca kata lalu cari angkanya.', 'Lima ditulis 5.', 'hitung', 4),
  ('mission', 102, null, null, 1, 'choice', 'Setelah angka 9 adalah angka ...', '["8", "9", "10"]'::jsonb, '10', 'Hitung maju satu dari 9.', '9, 10.', 'hitung', 5),
  ('mission', 102, null, null, 1, 'choice', 'Angka berapa yang artinya "satu"?', '["2", "1", "6"]'::jsonb, '1', 'Baca kata lalu cari angkanya.', 'Satu ditulis 1.', 'hitung', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (103, 1, 3, 'Membandingkan Bilangan', 'Lebih banyak, lebih besar, lebih kecil, dan tanda < > =.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 103, null, null, 1, 'choice', 'Mana angka yang lebih kecil?', '["12", "2", "Sama besar"]'::jsonb, '2', 'Angka yang lebih kecil nilainya lebih sedikit.', '2 lebih kecil dari 12.', 'hitung', 1),
  ('mission', 103, null, null, 1, 'choice', 'Mana angka yang lebih besar?', '["15", "Sama besar", "4"]'::jsonb, '15', 'Angka yang lebih besar punya nilai lebih banyak.', '15 lebih besar dari 4.', 'hitung', 2),
  ('mission', 103, null, null, 1, 'choice', '2 ... 15
Tanda yang tepat adalah ...', '["<", "=", ">"]'::jsonb, '<', 'Mulut tanda > atau < menghadap ke angka yang lebih besar.', '2 < 15.', 'hitung', 3),
  ('mission', 103, null, null, 1, 'choice', 'Mana yang lebih banyak?
🦆 🦆 🦆
🍎 🍎 🍎 🍎 🍎', '["Sama banyak", "🦆 🦆 🦆", "🍎 🍎 🍎 🍎 🍎"]'::jsonb, '🍎 🍎 🍎 🍎 🍎', 'Hitung kedua kelompok, lalu bandingkan.', '3 dan 5.', 'hitung', 4),
  ('mission', 103, null, null, 1, 'choice', 'Mana yang lebih banyak?
✏️ ✏️ ✏️ ✏️ ✏️ ✏️ ✏️
⭐ ⭐ ⭐ ⭐ ⭐ ⭐', '["Sama banyak", "⭐ ⭐ ⭐ ⭐ ⭐ ⭐", "✏️ ✏️ ✏️ ✏️ ✏️ ✏️ ✏️"]'::jsonb, '✏️ ✏️ ✏️ ✏️ ✏️ ✏️ ✏️', 'Hitung kedua kelompok, lalu bandingkan.', '7 dan 6.', 'hitung', 5),
  ('mission', 103, null, null, 1, 'choice', '15 ... 11
Tanda yang tepat adalah ...', '["<", "=", ">"]'::jsonb, '>', 'Mulut tanda > atau < menghadap ke angka yang lebih besar.', '15 > 11.', 'hitung', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (104, 1, 4, 'Mengurutkan Bilangan', 'Mengurutkan bilangan dari kecil ke besar dan sebaliknya.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 104, null, null, 1, 'choice', 'Angka yang di tengah jika diurutkan dari 13, 10, 5 adalah ...', '["5", "10", "13"]'::jsonb, '10', 'Urutkan dulu, lalu lihat yang di tengah.', 'Urutannya 5, 10, 13.', 'hitung', 1),
  ('mission', 104, null, null, 1, 'choice', 'Urutkan dari yang BESAR ke yang KECIL:
1, 8, 6', '["8, 1, 6", "1, 6, 8", "8, 6, 1"]'::jsonb, '8, 6, 1', 'Mulai dari angka paling besar.', '8, 6, 1.', 'hitung', 2),
  ('mission', 104, null, null, 1, 'choice', 'Angka paling kecil dari 1, 14, 8 adalah ...', '["8", "14", "1"]'::jsonb, '1', 'Cari angka yang nilainya paling sedikit.', '1 yang terkecil.', 'hitung', 3),
  ('mission', 104, null, null, 1, 'choice', 'Urutkan dari yang BESAR ke yang KECIL:
5, 10, 1', '["10, 5, 1", "1, 5, 10", "10, 1, 5"]'::jsonb, '10, 5, 1', 'Mulai dari angka paling besar.', '10, 5, 1.', 'hitung', 4),
  ('mission', 104, null, null, 1, 'choice', 'Angka yang di tengah jika diurutkan dari 11, 7, 17 adalah ...', '["7", "17", "11"]'::jsonb, '11', 'Urutkan dulu, lalu lihat yang di tengah.', 'Urutannya 7, 11, 17.', 'hitung', 5),
  ('mission', 104, null, null, 1, 'choice', 'Angka paling kecil dari 6, 8, 16 adalah ...', '["16", "6", "8"]'::jsonb, '6', 'Cari angka yang nilainya paling sedikit.', '6 yang terkecil.', 'hitung', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (105, 1, 5, 'Bilangan 11–20', 'Mengenal, membaca, dan menghitung bilangan 11 sampai 20.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 105, null, null, 1, 'choice', 'Sebelum angka 16 adalah angka ...', '["13", "17", "15"]'::jsonb, '15', 'Hitung mundur satu dari 16.', '15, 16.', 'hitung', 1),
  ('mission', 105, null, null, 1, 'choice', 'Ada berapa kue?
🧁 🧁 🧁 🧁 🧁 🧁 🧁 🧁 🧁 🧁
🧁 🧁 🧁 🧁 🧁 🧁 🧁', '["17", "16", "15"]'::jsonb, '17', 'Baris pertama ada 10. Hitung sisanya.', '10 + 7 = 17.', 'hitung', 2),
  ('mission', 105, null, null, 1, 'choice', 'Sebelum angka 12 adalah angka ...', '["9", "10", "11"]'::jsonb, '11', 'Hitung mundur satu dari 12.', '11, 12.', 'hitung', 3),
  ('mission', 105, null, null, 1, 'choice', 'Setelah angka 13 adalah angka ...', '["14", "16", "13"]'::jsonb, '14', 'Hitung maju satu dari 13.', '13, 14.', 'hitung', 4),
  ('mission', 105, null, null, 1, 'choice', 'Ada berapa ikan?
🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟
🐟 🐟 🐟 🐟 🐟 🐟 🐟', '["19", "16", "17"]'::jsonb, '17', 'Baris pertama ada 10. Hitung sisanya.', '10 + 7 = 17.', 'hitung', 5),
  ('mission', 105, null, null, 1, 'choice', 'Ada berapa semangka?
🍉 🍉 🍉 🍉 🍉 🍉 🍉 🍉 🍉 🍉
🍉 🍉 🍉 🍉 🍉', '["17", "15", "14"]'::jsonb, '15', 'Baris pertama ada 10. Hitung sisanya.', '10 + 5 = 15.', 'hitung', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (106, 1, 6, 'Menambah sampai 10', 'Penjumlahan dengan hasil sampai 10.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 106, null, null, 1, 'choice', '8 + ... = 9', '["0", "3", "1"]'::jsonb, '1', 'Berapa yang ditambah ke 8 supaya jadi 9?', '8 + 1 = 9.', 'hitung', 1),
  ('mission', 106, null, null, 1, 'choice', '5 + ... = 9', '["4", "3", "2"]'::jsonb, '4', 'Berapa yang ditambah ke 5 supaya jadi 9?', '5 + 4 = 9.', 'hitung', 2),
  ('mission', 106, null, null, 1, 'choice', '4 + ... = 6', '["3", "1", "2"]'::jsonb, '2', 'Berapa yang ditambah ke 4 supaya jadi 6?', '4 + 2 = 6.', 'hitung', 3),
  ('mission', 106, null, null, 1, 'choice', '🦆  ➕  🦆 🦆 🦆
Semuanya ada ...', '["4", "2", "5"]'::jsonb, '4', 'Gabungkan, lalu hitung semuanya.', '1 + 3 = 4.', 'hitung', 4),
  ('mission', 106, null, null, 1, 'choice', '6 + 4 = ...', '["9", "8", "10"]'::jsonb, '10', 'Mulai dari 6, hitung maju 4.', '6 + 4 = 10.', 'hitung', 5),
  ('mission', 106, null, null, 1, 'input', '3 + 6 = ...', null, '9', 'Mulai dari 3, hitung maju 6.', '3 + 6 = 9.', 'hitung', 6),
  ('mission', 106, null, null, 1, 'choice', '📚 📚 📚 📚 📚 📚  ➕  📚
Semuanya ada ...', '["7", "9", "5"]'::jsonb, '7', 'Gabungkan, lalu hitung semuanya.', '6 + 1 = 7.', 'hitung', 7),
  ('mission', 106, null, null, 1, 'input', '3 + 4 = ...', null, '7', 'Mulai dari 3, hitung maju 4.', '3 + 4 = 7.', 'hitung', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (107, 1, 7, 'Mengurang sampai 10', 'Pengurangan dari bilangan sampai 10.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 107, null, null, 1, 'choice', '1 − 0 = ...', '["0", "3", "1"]'::jsonb, '1', 'Tidak ada yang diambil.', '1 − 0 = 1.', 'hitung', 1),
  ('mission', 107, null, null, 1, 'choice', '7 − ... = 1', '["8", "6", "4"]'::jsonb, '6', 'Berapa yang diambil dari 7 supaya sisa 1?', '7 − 6 = 1.', 'hitung', 2),
  ('mission', 107, null, null, 1, 'choice', '4 − 2 = ...', '["1", "2", "3"]'::jsonb, '2', 'Mulai dari 4, hitung mundur 2.', '4 − 2 = 2.', 'hitung', 3),
  ('mission', 107, null, null, 1, 'choice', '6 − 6 = ...', '["2", "0", "1"]'::jsonb, '0', 'Kalau semua diambil, tidak ada yang tersisa.', '6 − 6 = 0.', 'hitung', 4),
  ('mission', 107, null, null, 1, 'choice', '5 − 2 = ...', '["3", "1", "4"]'::jsonb, '3', 'Mulai dari 5, hitung mundur 2.', '5 − 2 = 3.', 'hitung', 5),
  ('mission', 107, null, null, 1, 'choice', '8 − 6 = ...', '["0", "2", "1"]'::jsonb, '2', 'Mulai dari 8, hitung mundur 6.', '8 − 6 = 2.', 'hitung', 6),
  ('mission', 107, null, null, 1, 'choice', '6 − ... = 2', '["4", "2", "3"]'::jsonb, '4', 'Berapa yang diambil dari 6 supaya sisa 2?', '6 − 4 = 2.', 'hitung', 7),
  ('mission', 107, null, null, 1, 'choice', '7 − 6 = ...', '["1", "2", "0"]'::jsonb, '1', 'Mulai dari 7, hitung mundur 6.', '7 − 6 = 1.', 'hitung', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (108, 1, 8, 'Menambah sampai 20', 'Penjumlahan dengan hasil sampai 20.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 108, null, null, 1, 'choice', '9 + 2 = ...', '["10", "12", "11"]'::jsonb, '11', 'Genapkan dulu 9 jadi 10.', '9 + 2 = 11.', 'hitung', 1),
  ('mission', 108, null, null, 1, 'choice', '10 + 8 = ...', '["19", "16", "18"]'::jsonb, '18', '10 ditambah satuan.', '10 + 8 = 18.', 'hitung', 2),
  ('mission', 108, null, null, 1, 'choice', '12 + ... = 20', '["8", "10", "6"]'::jsonb, '8', 'Berapa lagi dari 12 untuk menjadi 20?', '12 + 8 = 20.', 'hitung', 3),
  ('mission', 108, null, null, 1, 'choice', '14 + 6 = ...', '["20", "19", "18"]'::jsonb, '20', 'Mulai dari 14, hitung maju 6.', '14 + 6 = 20.', 'hitung', 4),
  ('mission', 108, null, null, 1, 'input', '6 + 7 = ...', null, '13', 'Mulai dari 6, hitung maju 7.', '6 + 7 = 13.', 'hitung', 5),
  ('mission', 108, null, null, 1, 'choice', '5 + 5 = ...', '["10", "12", "8"]'::jsonb, '10', '5 dua kali.', '5 + 5 = 10.', 'hitung', 6),
  ('mission', 108, null, null, 1, 'choice', '11 + 2 = ...', '["12", "13", "14"]'::jsonb, '13', 'Mulai dari 11, hitung maju 2.', '11 + 2 = 13.', 'hitung', 7),
  ('mission', 108, null, null, 1, 'choice', '9 + 3 = ...', '["14", "12", "10"]'::jsonb, '12', 'Genapkan dulu 9 jadi 10.', '9 + 3 = 12.', 'hitung', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (109, 1, 9, 'Mengurang sampai 20', 'Pengurangan dari bilangan sampai 20.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 109, null, null, 1, 'choice', '8 − 4 = ...', '["3", "6", "4"]'::jsonb, '4', 'Ambil setengahnya.', '8 − 4 = 4.', 'hitung', 1),
  ('mission', 109, null, null, 1, 'choice', '20 − 7 = ...', '["13", "14", "12"]'::jsonb, '13', 'Mulai dari 20, hitung mundur.', '20 − 7 = 13.', 'hitung', 2),
  ('mission', 109, null, null, 1, 'choice', '15 − 12 = ...', '["5", "2", "3"]'::jsonb, '3', 'Mulai dari 15, hitung mundur 12.', '15 − 12 = 3.', 'hitung', 3),
  ('mission', 109, null, null, 1, 'choice', '17 − 16 = ...', '["1", "0", "2"]'::jsonb, '1', 'Mulai dari 17, hitung mundur 16.', '17 − 16 = 1.', 'hitung', 4),
  ('mission', 109, null, null, 1, 'choice', '18 − ... = 13', '["4", "6", "5"]'::jsonb, '5', 'Berapa yang diambil dari 18 supaya sisa 13?', '18 − 5 = 13.', 'hitung', 5),
  ('mission', 109, null, null, 1, 'input', '20 − 12 = ...', null, '8', 'Mulai dari 20, hitung mundur.', '20 − 12 = 8.', 'hitung', 6),
  ('mission', 109, null, null, 1, 'choice', '20 − 14 = ...', '["7", "6", "4"]'::jsonb, '6', 'Mulai dari 20, hitung mundur.', '20 − 14 = 6.', 'hitung', 7),
  ('mission', 109, null, null, 1, 'choice', '15 − 10 = ...', '["6", "3", "5"]'::jsonb, '5', 'Kurangi 10 dari angka itu.', '15 − 10 = 5.', 'hitung', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (110, 1, 10, 'Teman Sepuluh & Nol', 'Pasangan bilangan 10 serta mengenal angka nol.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 110, null, null, 1, 'choice', '9 − 9 = ...', '["2", "1", "0"]'::jsonb, '0', 'Kalau semua diambil, tidak ada yang tersisa.', '9 − 9 = 0.', 'hitung', 1),
  ('mission', 110, null, null, 1, 'choice', '0 + 4 = ...', '["6", "4", "5"]'::jsonb, '4', 'Nol tidak menambah apa-apa.', '0 + 4 = 4.', 'hitung', 2),
  ('mission', 110, null, null, 1, 'choice', '6 − 3 = ...', '["4", "3", "1"]'::jsonb, '3', null, '6 − 3 = 3.', 'hitung', 3),
  ('mission', 110, null, null, 1, 'choice', '8 + ... = 10', '["2", "0", "3"]'::jsonb, '2', 'Berapa lagi dari 8 untuk menjadi 10?', '8 + 2 = 10.', 'hitung', 4),
  ('mission', 110, null, null, 1, 'choice', '8 − 3 = ...', '["6", "4", "5"]'::jsonb, '5', null, '8 − 3 = 5.', 'hitung', 5),
  ('mission', 110, null, null, 1, 'choice', '6 + 3 = ...', '["7", "9", "10"]'::jsonb, '9', null, '6 + 3 = 9.', 'hitung', 6),
  ('mission', 110, null, null, 1, 'choice', '3 + ... = 10', '["5", "6", "7"]'::jsonb, '7', 'Berapa lagi dari 3 untuk menjadi 10?', '3 + 7 = 10.', 'hitung', 7),
  ('mission', 110, null, null, 1, 'choice', '10 − 2 = ...', '["9", "7", "8"]'::jsonb, '8', 'Mulai dari 10, hitung mundur 2.', '10 − 2 = 8.', 'hitung', 8)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('boss', null, 1, null, 1, 'choice', '5 − 3 = ...', '["1", "3", "2"]'::jsonb, '2', null, '5 − 3 = 2.', 'hitung', 1),
  ('boss', null, 1, null, 1, 'choice', '0 + 5 = ...', '["3", "5", "7"]'::jsonb, '5', 'Nol tidak menambah apa-apa.', '0 + 5 = 5.', 'hitung', 2),
  ('boss', null, 1, null, 1, 'choice', '10 − 4 = ...', '["6", "8", "4"]'::jsonb, '6', 'Mulai dari 10, hitung mundur 4.', '10 − 4 = 6.', 'hitung', 3),
  ('boss', null, 1, null, 1, 'choice', '2 + 5 = 5 + ...', '["0", "1", "2"]'::jsonb, '2', 'Boleh ditukar tempat, hasilnya sama.', '2 + 5 = 5 + 2.', 'hitung', 4),
  ('boss', null, 1, null, 1, 'choice', '12 − 6 = ...', '["7", "6", "8"]'::jsonb, '6', 'Ambil setengahnya.', '12 − 6 = 6.', 'hitung', 5),
  ('boss', null, 1, null, 1, 'choice', '2 − 2 = ...', '["1", "2", "0"]'::jsonb, '0', 'Kalau semua diambil, tidak ada yang tersisa.', '2 − 2 = 0.', 'hitung', 6),
  ('boss', null, 1, null, 1, 'choice', '20 − 15 = ...', '["6", "3", "5"]'::jsonb, '5', 'Mulai dari 20, hitung mundur.', '20 − 15 = 5.', 'hitung', 7),
  ('boss', null, 1, null, 1, 'choice', '8 + 4 = 4 + ...', '["8", "10", "7"]'::jsonb, '8', 'Boleh ditukar tempat, hasilnya sama.', '8 + 4 = 4 + 8.', 'hitung', 8),
  ('boss', null, 1, null, 1, 'choice', '8 − 4 = ...', '["5", "4", "2"]'::jsonb, '4', 'Ambil setengahnya.', '8 − 4 = 4.', 'hitung', 9),
  ('boss', null, 1, null, 1, 'choice', '20 − 8 = ...', '["11", "12", "13"]'::jsonb, '12', 'Mulai dari 20, hitung mundur 8.', '20 − 8 = 12.', 'hitung', 10),
  ('boss', null, 1, null, 1, 'choice', '20 − 10 = ...', '["10", "8", "9"]'::jsonb, '10', 'Kurangi 10 dari angka itu.', '20 − 10 = 10.', 'hitung', 11),
  ('boss', null, 1, null, 1, 'choice', '0 + 9 = ...', '["8", "9", "7"]'::jsonb, '9', 'Nol tidak menambah apa-apa.', '0 + 9 = 9.', 'hitung', 12),
  ('boss', null, 1, null, 1, 'choice', '0 + 1 = ...', '["0", "3", "1"]'::jsonb, '1', 'Nol tidak menambah apa-apa.', '0 + 1 = 1.', 'hitung', 13),
  ('boss', null, 1, null, 1, 'choice', '13 − ... = 11', '["2", "3", "1"]'::jsonb, '2', 'Berapa yang diambil dari 13 supaya sisa 11?', '13 − 2 = 11.', 'hitung', 14),
  ('boss', null, 1, null, 1, 'choice', '10 + 5 = ...', '["17", "13", "15"]'::jsonb, '15', '10 ditambah satuan.', '10 + 5 = 15.', 'hitung', 15),
  ('boss', null, 1, null, 1, 'choice', '10 + 10 = ...', '["18", "19", "20"]'::jsonb, '20', '10 dua kali.', '10 + 10 = 20.', 'hitung', 16),
  ('boss', null, 1, null, 1, 'choice', '10 + 0 = ...', '["9", "10", "8"]'::jsonb, '10', 'Ditambah nol, banyaknya tetap.', '10 + 0 = 10.', 'hitung', 17),
  ('boss', null, 1, null, 1, 'choice', '4 − 4 = ...', '["2", "1", "0"]'::jsonb, '0', 'Kalau semua diambil, tidak ada yang tersisa.', '4 − 4 = 0.', 'hitung', 18),
  ('boss', null, 1, null, 1, 'choice', '4 + 2 = 2 + ...', '["6", "3", "4"]'::jsonb, '4', 'Boleh ditukar tempat, hasilnya sama.', '4 + 2 = 2 + 4.', 'hitung', 19),
  ('boss', null, 1, null, 1, 'choice', '10 + 4 = ...', '["14", "13", "15"]'::jsonb, '14', '10 ditambah satuan.', '10 + 4 = 14.', 'hitung', 20),
  ('boss', null, 1, null, 1, 'choice', '10 − 3 = ...', '["6", "7", "5"]'::jsonb, '7', 'Mulai dari 10, hitung mundur 3.', '10 − 3 = 7.', 'hitung', 21),
  ('boss', null, 1, null, 1, 'input', '13 + 2 = ...', null, '15', 'Mulai dari 13, hitung maju 2.', '13 + 2 = 15.', 'hitung', 22),
  ('boss', null, 1, null, 1, 'choice', '0 + 8 = ...', '["9", "8", "6"]'::jsonb, '8', 'Nol tidak menambah apa-apa.', '0 + 8 = 8.', 'hitung', 23),
  ('boss', null, 1, null, 1, 'choice', '5 − 4 = ...', '["1", "3", "0"]'::jsonb, '1', 'Mulai dari 5, hitung mundur 4.', '5 − 4 = 1.', 'hitung', 24)
on conflict do nothing;

-- ===== Wilayah 2 =====
insert into public.missions (id, region_id, number, title, description, grade) values (201, 2, 1, 'Mana yang Berbeda?', 'Menemukan gambar yang berbeda dan yang sama.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 201, null, null, 1, 'choice', 'Mana yang berbeda?
🚢 🚢 🚢 🌳', '["🚢", "🌳", "🐰"]'::jsonb, '🌳', 'Cari gambar yang tidak sama dengan yang lain.', '🌳 berbeda dari yang lain.', 'logika', 1),
  ('mission', 201, null, null, 1, 'choice', 'Mana yang berbeda?
🐱 🐱 🚂 🐱', '["🐱", "🌳", "🚂"]'::jsonb, '🚂', 'Cari gambar yang tidak sama dengan yang lain.', '🚂 berbeda dari yang lain.', 'logika', 2),
  ('mission', 201, null, null, 1, 'choice', 'Mana yang TIDAK termasuk kelompoknya?
🌵 🌳 🍄 🧥', '["🌳", "🌵", "🧥", "🍄"]'::jsonb, '🧥', 'Tiga gambar sejenis, satu gambar beda jenis.', '🧥 beda jenis.', 'logika', 3),
  ('mission', 201, null, null, 1, 'choice', 'Mana yang berbeda?
🦆 🦆 🦆 🧢', '["🌸", "🧢", "🦆"]'::jsonb, '🧢', 'Cari gambar yang tidak sama dengan yang lain.', '🧢 berbeda dari yang lain.', 'logika', 4),
  ('mission', 201, null, null, 1, 'choice', 'Mana yang TIDAK termasuk kelompoknya?
🍓 🚌 🚢 🚂', '["🍓", "🚌", "🚂", "🚢"]'::jsonb, '🍓', 'Tiga gambar sejenis, satu gambar beda jenis.', '🍓 beda jenis.', 'logika', 5),
  ('mission', 201, null, null, 1, 'choice', 'Mana yang sama dengan 🐟?', '["🦆", "🐱", "🐟"]'::jsonb, '🐟', 'Cari gambar yang kembar.', '🐟 sama dengan 🐟.', 'logika', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (202, 2, 2, 'Mengelompokkan Benda', 'Hewan, buah, kendaraan, pakaian, dan tumbuhan.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 202, null, null, 1, 'choice', 'Mana yang termasuk pakaian?', '["🧢 topi", "🚗 mobil", "🐟 ikan"]'::jsonb, '🧢 topi', 'Pikirkan benda-benda yang termasuk pakaian.', 'Topi termasuk pakaian.', 'logika', 1),
  ('mission', 202, null, null, 1, 'choice', 'Mana yang TIDAK termasuk kelompoknya?
👟 🍎 👕 🧦', '["🍎", "👟", "👕", "🧦"]'::jsonb, '🍎', 'Tiga gambar sejenis, satu gambar beda jenis.', '🍎 beda jenis.', 'logika', 2),
  ('mission', 202, null, null, 1, 'choice', 'Mana yang TIDAK termasuk kelompoknya?
🚗 🚂 ✈️ 🐟', '["🚗", "🐟", "🚂", "✈️"]'::jsonb, '🐟', 'Tiga gambar sejenis, satu gambar beda jenis.', '🐟 beda jenis.', 'logika', 3),
  ('mission', 202, null, null, 1, 'choice', 'Mana yang termasuk buah?', '["👕 baju", "🚲 sepeda", "🍇 anggur"]'::jsonb, '🍇 anggur', 'Pikirkan benda-benda yang termasuk buah.', 'Anggur termasuk buah.', 'logika', 4),
  ('mission', 202, null, null, 1, 'choice', '🐶 Anjing termasuk ...', '["tumbuhan", "pakaian", "hewan"]'::jsonb, 'hewan', 'Pikirkan kelompok yang cocok.', 'Anjing termasuk hewan.', 'logika', 5),
  ('mission', 202, null, null, 1, 'choice', '🍄 Jamur termasuk ...', '["hewan", "buah", "tumbuhan"]'::jsonb, 'tumbuhan', 'Pikirkan kelompok yang cocok.', 'Jamur termasuk tumbuhan.', 'logika', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (203, 2, 3, 'Besar, Kecil, Berat, Ringan', 'Membandingkan sifat benda: besar, tinggi, berat, cepat.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih ringan?', '["🪶 bulu", "🪨 batu", "Sama saja"]'::jsonb, '🪶 bulu', 'Bayangkan kedua benda itu.', 'Bulu jawabannya.', 'logika', 1),
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih banyak isinya?', '["🥛 gelas", "Sama saja", "🪣 ember"]'::jsonb, '🪣 ember', 'Bayangkan kedua benda itu.', 'Ember jawabannya.', 'logika', 2),
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih lambat?', '["Sama saja", "🐢 kura-kura", "🚗 mobil"]'::jsonb, '🐢 kura-kura', 'Bayangkan kedua benda itu.', 'Kura-kura jawabannya.', 'logika', 3),
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih berat?', '["🐱 kucing", "Sama saja", "🐘 gajah"]'::jsonb, '🐘 gajah', 'Bayangkan kedua benda itu.', 'Gajah jawabannya.', 'logika', 4),
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih pendek?', '["🐰 kelinci", "🦒 jerapah", "Sama saja"]'::jsonb, '🐰 kelinci', 'Bayangkan kedua benda itu.', 'Kelinci jawabannya.', 'logika', 5),
  ('mission', 203, null, null, 1, 'choice', 'Mana yang lebih dingin?', '["🔥 api", "Sama saja", "🧊 es batu"]'::jsonb, '🧊 es batu', 'Bayangkan kedua benda itu.', 'Es batu jawabannya.', 'logika', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (204, 2, 4, 'Atas, Bawah, Kiri, Kanan', 'Menentukan posisi benda dalam gambar.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 204, null, null, 1, 'choice', 'Burung terbang di ...', '["dalam tanah", "atas", "bawah"]'::jsonb, 'atas', 'Pikirkan sehari-hari.', 'Jawabannya atas.', 'logika', 1),
  ('mission', 204, null, null, 1, 'choice', 'Lihat gambar:
🐼 🐸 🐱
Yang di tengah adalah ...', '["🐼", "🐸", "🐱"]'::jsonb, '🐸', 'Kiri ada di sebelah tangan kiri kita.', 'Jawabannya 🐸.', 'logika', 2),
  ('mission', 204, null, null, 1, 'choice', '🦊 🐸 🐰 🐱
Di sebelah kiri 🐱 adalah ...', '["🐱", "🐰", "🦊"]'::jsonb, '🐰', 'Lihat gambar yang tepat di samping.', 'Jawabannya 🐰.', 'logika', 3),
  ('mission', 204, null, null, 1, 'choice', 'Lihat gambar:
🐷 🐱 🐸
Yang paling kanan adalah ...', '["🐷", "🐸", "🐱"]'::jsonb, '🐸', 'Kiri ada di sebelah tangan kiri kita.', 'Jawabannya 🐸.', 'logika', 4),
  ('mission', 204, null, null, 1, 'choice', 'Lihat gambar:
🐸 🐼 🐥
Yang di tengah adalah ...', '["🐼", "🐸", "🐥"]'::jsonb, '🐼', 'Kiri ada di sebelah tangan kiri kita.', 'Jawabannya 🐼.', 'logika', 5),
  ('mission', 204, null, null, 1, 'choice', '🐥 🐷 🐰 🐸
Di sebelah kanan 🐥 adalah ...', '["🐷", "🐥", "🐰"]'::jsonb, '🐷', 'Lihat gambar yang tepat di samping.', 'Jawabannya 🐷.', 'logika', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (205, 2, 5, 'Mengenal Bentuk', 'Lingkaran, persegi, segitiga, dan persegi panjang.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 205, null, null, 1, 'choice', 'Mana yang berbentuk segitiga?', '["🟦", "🔺", "🔵"]'::jsonb, '🔺', 'Ingat ciri-ciri bentuknya.', '🔺 adalah segitiga.', 'logika', 1),
  ('mission', 205, null, null, 1, 'choice', 'Mana yang berbentuk lingkaran?', '["🟦", "🔵", "🔺"]'::jsonb, '🔵', 'Ingat ciri-ciri bentuknya.', '🔵 adalah lingkaran.', 'logika', 2),
  ('mission', 205, null, null, 1, 'choice', 'Ini bentuk apa?
🟦', '["segitiga", "lingkaran", "persegi"]'::jsonb, 'persegi', 'Perhatikan sisi dan sudutnya.', 'Ini persegi.', 'logika', 3),
  ('mission', 205, null, null, 1, 'choice', '🍕 Potongan pizza bentuknya seperti ...', '["persegi panjang", "lingkaran", "segitiga"]'::jsonb, 'segitiga', 'Bayangkan bentuk benda itu.', 'Potongan pizza berbentuk segitiga.', 'logika', 4),
  ('mission', 205, null, null, 1, 'choice', 'Segitiga mempunyai ... sisi lurus.', '["3", "4", "1"]'::jsonb, '3', 'Hitung garis lurus pada bentuknya.', 'Segitiga punya 3 sisi lurus.', 'logika', 5),
  ('mission', 205, null, null, 1, 'choice', 'Ini bentuk apa?
🔵', '["segitiga", "persegi", "lingkaran"]'::jsonb, 'lingkaran', 'Perhatikan sisi dan sudutnya.', 'Ini lingkaran.', 'logika', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (206, 2, 6, 'Benar atau Salah?', 'Menilai pernyataan benar atau salah.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
17 < 8', '["Benar", "Salah"]'::jsonb, 'Salah', 'Mulut tanda menghadap ke angka yang lebih besar.', '17 dan 8.', 'logika', 1),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
4 > 14', '["Salah", "Benar"]'::jsonb, 'Salah', 'Mulut tanda menghadap ke angka yang lebih besar.', '4 dan 14.', 'logika', 2),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
13 > 11', '["Benar", "Salah"]'::jsonb, 'Benar', 'Mulut tanda menghadap ke angka yang lebih besar.', '13 dan 11.', 'logika', 3),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
Apel adalah hewan.', '["Salah", "Benar"]'::jsonb, 'Salah', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya salah.', 'logika', 4),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
Es batu itu dingin.', '["Salah", "Benar"]'::jsonb, 'Benar', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya benar.', 'logika', 5),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
9 − 4 = 5', '["Salah", "Benar"]'::jsonb, 'Benar', 'Hitung dulu, lalu cocokkan.', '5 adalah hasil yang tepat.', 'logika', 6),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
Segitiga punya 3 sisi.', '["Salah", "Benar"]'::jsonb, 'Benar', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya benar.', 'logika', 7),
  ('mission', 206, null, null, 1, 'choice', 'Benar atau salah?
Bintang terlihat di malam hari.', '["Salah", "Benar"]'::jsonb, 'Benar', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya benar.', 'logika', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (207, 2, 7, 'Teka-teki Benda', 'Menebak benda dari ciri-cirinya.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku kuning, manis, dan disukai monyet. Aku adalah ...', '["🍌 pisang", "🐔 ayam", "🐘 gajah"]'::jsonb, '🍌 pisang', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🍌 pisang.', 'logika', 1),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku hidup di air dan punya sirip. Aku adalah ...', '["🐔 ayam", "🕐 jam", "🐟 ikan"]'::jsonb, '🐟 ikan', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🐟 ikan.', 'logika', 2),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku bersinar di siang hari. Aku adalah ...', '["🐘 gajah", "☀️ matahari", "🐟 ikan"]'::jsonb, '☀️ matahari', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya ☀️ matahari.', 'logika', 3),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku punya jarum dan menunjukkan waktu. Aku adalah ...', '["⚽ bola", "🕐 jam", "🌙 bulan"]'::jsonb, '🕐 jam', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🕐 jam.', 'logika', 4),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku bersayap indah dan hinggap di bunga. Aku adalah ...', '["🚲 sepeda", "🦋 kupu-kupu", "🍌 pisang"]'::jsonb, '🦋 kupu-kupu', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🦋 kupu-kupu.', 'logika', 5),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku berkokok dan bertelur. Aku adalah ...', '["📚 buku", "🐔 ayam", "☀️ matahari"]'::jsonb, '🐔 ayam', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🐔 ayam.', 'logika', 6),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku merah, bulat, dan tumbuh di pohon. Aku adalah ...', '["🍌 pisang", "🦒 jerapah", "🍎 apel"]'::jsonb, '🍎 apel', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya 🍎 apel.', 'logika', 7),
  ('mission', 207, null, null, 1, 'choice', 'Teka-teki:
Aku bulat dan ditendang saat bermain. Aku adalah ...', '["🐔 ayam", "⚽ bola", "🚲 sepeda"]'::jsonb, '⚽ bola', 'Bayangkan benda yang cocok dengan cirinya.', 'Jawabannya ⚽ bola.', 'logika', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (208, 2, 8, 'Lawan Kata & Pasangan', 'Kebalikan dan pasangan benda.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "tutup" adalah ...', '["siang", "buka", "bawah"]'::jsonb, 'buka', 'Lawan kata artinya kebalikan.', 'Lawan tutup adalah buka.', 'logika', 1),
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "besar" adalah ...', '["panas", "siang", "kecil"]'::jsonb, 'kecil', 'Lawan kata artinya kebalikan.', 'Lawan besar adalah kecil.', 'logika', 2),
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "berat" adalah ...', '["ringan", "turun", "dingin"]'::jsonb, 'ringan', 'Lawan kata artinya kebalikan.', 'Lawan berat adalah ringan.', 'logika', 3),
  ('mission', 208, null, null, 1, 'choice', 'Sepatu berpasangan dengan ...', '["topi", "tas", "kaus kaki"]'::jsonb, 'kaus kaki', 'Pikirkan pasangan yang biasa dipakai bersama.', 'Jawabannya kaus kaki.', 'logika', 4),
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "ringan" adalah ...', '["pendek", "siang", "berat"]'::jsonb, 'berat', 'Lawan kata artinya kebalikan.', 'Lawan ringan adalah berat.', 'logika', 5),
  ('mission', 208, null, null, 1, 'choice', 'Sendok berpasangan dengan ...', '["buku", "garpu", "bantal"]'::jsonb, 'garpu', 'Pikirkan pasangan yang biasa dipakai bersama.', 'Jawabannya garpu.', 'logika', 6),
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "malam" adalah ...', '["siang", "kanan", "tutup"]'::jsonb, 'siang', 'Lawan kata artinya kebalikan.', 'Lawan malam adalah siang.', 'logika', 7),
  ('mission', 208, null, null, 1, 'choice', 'Lawan kata dari "buka" adalah ...', '["atas", "tutup", "besar"]'::jsonb, 'tutup', 'Lawan kata artinya kebalikan.', 'Lawan buka adalah tutup.', 'logika', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (209, 2, 9, 'Urutan Kejadian & Hari', 'Mengurutkan kejadian dan nama-nama hari.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 209, null, null, 1, 'choice', 'Hari sebelum Sabtu adalah ...', '["Senin", "Selasa", "Jumat"]'::jsonb, 'Jumat', 'Hitung mundur satu hari.', 'Sebelum Sabtu adalah Jumat.', 'logika', 1),
  ('mission', 209, null, null, 1, 'choice', 'Hari sebelum Selasa adalah ...', '["Sabtu", "Kamis", "Senin"]'::jsonb, 'Senin', 'Hitung mundur satu hari.', 'Sebelum Selasa adalah Senin.', 'logika', 2),
  ('mission', 209, null, null, 1, 'choice', 'Hari sebelum Rabu adalah ...', '["Jumat", "Selasa", "Minggu"]'::jsonb, 'Selasa', 'Hitung mundur satu hari.', 'Sebelum Rabu adalah Selasa.', 'logika', 3),
  ('mission', 209, null, null, 1, 'choice', 'Setelah "menanam biji", yang terjadi adalah ...', '["berbunga", "tumbuh tunas", "menyiram"]'::jsonb, 'menyiram', 'Pikirkan urutannya.', 'Setelah menanam biji adalah menyiram.', 'logika', 4),
  ('mission', 209, null, null, 1, 'choice', 'Mana yang terjadi PALING AKHIR?', '["tidur siang", "pulang sekolah", "makan siang"]'::jsonb, 'tidur siang', 'Pikirkan kejadian terakhir.', 'Paling akhir adalah tidur siang.', 'logika', 5),
  ('mission', 209, null, null, 1, 'choice', 'Hari setelah Senin adalah ...', '["Sabtu", "Kamis", "Selasa"]'::jsonb, 'Selasa', 'Urutan hari: Senin, Selasa, Rabu, ...', 'Setelah Senin adalah Selasa.', 'logika', 6),
  ('mission', 209, null, null, 1, 'choice', 'Mana yang terjadi PALING DULU?', '["telur", "kupu-kupu", "kepompong"]'::jsonb, 'telur', 'Pikirkan kejadian yang paling awal.', 'Paling awal adalah telur.', 'logika', 7),
  ('mission', 209, null, null, 1, 'choice', 'Hari setelah Sabtu adalah ...', '["Senin", "Minggu", "Selasa"]'::jsonb, 'Minggu', 'Urutan hari: Senin, Selasa, Rabu, ...', 'Setelah Sabtu adalah Minggu.', 'logika', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (210, 2, 10, 'Teka-teki Bilangan', 'Menebak bilangan dari petunjuk.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 210, null, null, 1, 'choice', 'Jika aku dikurangi 6, hasilnya 6. Aku adalah ...', '["12", "11", "14"]'::jsonb, '12', '6 + 6.', '12 − 6 = 6.', 'logika', 1),
  ('mission', 210, null, null, 1, 'choice', 'Aku lebih besar dari 12 dan lebih kecil dari 14. Aku adalah ...', '["15", "13", "12"]'::jsonb, '13', 'Cari angka di tengah.', '13.', 'logika', 2),
  ('mission', 210, null, null, 1, 'choice', 'Jika aku dikurangi 5, hasilnya 6. Aku adalah ...', '["9", "13", "11"]'::jsonb, '11', '6 + 5.', '11 − 5 = 6.', 'logika', 3),
  ('mission', 210, null, null, 1, 'choice', 'Aku angka sebelum 2. Aku adalah ...', '["0", "3", "1"]'::jsonb, '1', '2 − 1.', '1.', 'logika', 4),
  ('mission', 210, null, null, 1, 'choice', 'Aku lebih besar dari 11 dan lebih kecil dari 13. Aku adalah ...', '["14", "11", "12"]'::jsonb, '12', 'Cari angka di tengah.', '12.', 'logika', 5),
  ('mission', 210, null, null, 1, 'choice', 'Jika aku ditambah 3, hasilnya 4. Aku adalah ...', '["3", "0", "1"]'::jsonb, '1', '4 − 3.', '1 + 3 = 4.', 'logika', 6),
  ('mission', 210, null, null, 1, 'choice', 'Jika aku dikurangi 2, hasilnya 3. Aku adalah ...', '["5", "7", "4"]'::jsonb, '5', '3 + 2.', '5 − 2 = 3.', 'logika', 7),
  ('mission', 210, null, null, 1, 'choice', 'Aku lebih besar dari 7 dan lebih kecil dari 9. Aku adalah ...', '["6", "10", "8"]'::jsonb, '8', 'Cari angka di tengah.', '8.', 'logika', 8)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('boss', null, 2, null, 1, 'choice', 'Aku angka setelah 6. Aku adalah ...', '["7", "9", "8"]'::jsonb, '7', '6 + 1.', '7.', 'logika', 1),
  ('boss', null, 2, null, 1, 'choice', 'Sepatu berpasangan dengan ...', '["kaus kaki", "tas", "topi"]'::jsonb, 'kaus kaki', 'Pikirkan pasangan yang biasa dipakai bersama.', 'Jawabannya kaus kaki.', 'logika', 2),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
6 − 4 = 2', '["Salah", "Benar"]'::jsonb, 'Benar', 'Hitung dulu, lalu cocokkan.', '2 adalah hasil yang tepat.', 'logika', 3),
  ('boss', null, 2, null, 1, 'choice', 'Hari sebelum Kamis adalah ...', '["Sabtu", "Rabu", "Minggu"]'::jsonb, 'Rabu', 'Hitung mundur satu hari.', 'Sebelum Kamis adalah Rabu.', 'logika', 4),
  ('boss', null, 2, null, 1, 'choice', 'Aku sama dengan 5 + 5. Aku adalah ...', '["12", "8", "10"]'::jsonb, '10', 'Jumlahkan dua bilangan yang sama.', '5 + 5 = 10.', 'logika', 5),
  ('boss', null, 2, null, 1, 'choice', 'Lawan kata dari "siang" adalah ...', '["malam", "besar", "panjang"]'::jsonb, 'malam', 'Lawan kata artinya kebalikan.', 'Lawan siang adalah malam.', 'logika', 6),
  ('boss', null, 2, null, 1, 'choice', 'Lawan kata dari "tinggi" adalah ...', '["rendah", "cepat", "panas"]'::jsonb, 'rendah', 'Lawan kata artinya kebalikan.', 'Lawan tinggi adalah rendah.', 'logika', 7),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
3 > 7', '["Benar", "Salah"]'::jsonb, 'Salah', 'Mulut tanda menghadap ke angka yang lebih besar.', '3 dan 7.', 'logika', 8),
  ('boss', null, 2, null, 1, 'choice', 'Aku sama dengan 7 + 7. Aku adalah ...', '["15", "12", "14"]'::jsonb, '14', 'Jumlahkan dua bilangan yang sama.', '7 + 7 = 14.', 'logika', 9),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
Pisang berwarna kuning saat matang.', '["Salah", "Benar"]'::jsonb, 'Benar', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya benar.', 'logika', 10),
  ('boss', null, 2, null, 1, 'choice', 'Mana yang terjadi PALING AKHIR?', '["sarapan", "berangkat sekolah", "bangun tidur"]'::jsonb, 'berangkat sekolah', 'Pikirkan kejadian terakhir.', 'Paling akhir adalah berangkat sekolah.', 'logika', 11),
  ('boss', null, 2, null, 1, 'choice', 'Hari sebelum Rabu adalah ...', '["Selasa", "Kamis", "Sabtu"]'::jsonb, 'Selasa', 'Hitung mundur satu hari.', 'Sebelum Rabu adalah Selasa.', 'logika', 12),
  ('boss', null, 2, null, 1, 'choice', 'Mana yang terjadi PALING DULU?', '["tidur siang", "pulang sekolah", "makan siang"]'::jsonb, 'pulang sekolah', 'Pikirkan kejadian yang paling awal.', 'Paling awal adalah pulang sekolah.', 'logika', 13),
  ('boss', null, 2, null, 1, 'choice', 'Aku angka setelah 10. Aku adalah ...', '["12", "11", "9"]'::jsonb, '11', '10 + 1.', '11.', 'logika', 14),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
Mobil berjalan di atas air.', '["Benar", "Salah"]'::jsonb, 'Salah', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya salah.', 'logika', 15),
  ('boss', null, 2, null, 1, 'choice', 'Jika aku dikurangi 2, hasilnya 9. Aku adalah ...', '["9", "11", "10"]'::jsonb, '11', '9 + 2.', '11 − 2 = 9.', 'logika', 16),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
9 + 1 = 9', '["Benar", "Salah"]'::jsonb, 'Salah', 'Hitung dulu, lalu cocokkan.', '10 adalah hasil yang tepat.', 'logika', 17),
  ('boss', null, 2, null, 1, 'choice', 'Setelah "menanam biji", yang terjadi adalah ...', '["tumbuh tunas", "menyiram", "berbunga"]'::jsonb, 'menyiram', 'Pikirkan urutannya.', 'Setelah menanam biji adalah menyiram.', 'logika', 18),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
8 − 1 = 9', '["Salah", "Benar"]'::jsonb, 'Salah', 'Hitung dulu, lalu cocokkan.', '7 adalah hasil yang tepat.', 'logika', 19),
  ('boss', null, 2, null, 1, 'choice', 'Jika aku dikurangi 5, hasilnya 5. Aku adalah ...', '["9", "12", "10"]'::jsonb, '10', '5 + 5.', '10 − 5 = 5.', 'logika', 20),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
12 < 16', '["Benar", "Salah"]'::jsonb, 'Benar', 'Mulut tanda menghadap ke angka yang lebih besar.', '12 dan 16.', 'logika', 21),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
Pesawat terbang di langit.', '["Benar", "Salah"]'::jsonb, 'Benar', 'Pikirkan apakah itu masuk akal.', 'Pernyataannya benar.', 'logika', 22),
  ('boss', null, 2, null, 1, 'choice', 'Benar atau salah?
10 < 13', '["Salah", "Benar"]'::jsonb, 'Benar', 'Mulut tanda menghadap ke angka yang lebih besar.', '10 dan 13.', 'logika', 23),
  ('boss', null, 2, null, 1, 'choice', 'Aku sama dengan 3 + 3. Aku adalah ...', '["6", "7", "5"]'::jsonb, '6', 'Jumlahkan dua bilangan yang sama.', '3 + 3 = 6.', 'logika', 24)
on conflict do nothing;

-- ===== Wilayah 3 =====
insert into public.missions (id, region_id, number, title, description, grade) values (301, 3, 1, 'Pola Gambar (AB)', 'Melanjutkan pola dua gambar.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 301, null, null, 1, 'choice', 'Lanjutkan pola:
🟡 🍇 🟡 🍇 ❓', '["🟡", "🍎", "🍇"]'::jsonb, '🟡', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🟡.', 'penalaran', 1),
  ('mission', 301, null, null, 1, 'choice', 'Lanjutkan pola:
🐶 🐱 🐶 🐱 🐶 ❓', '["🐱", "🐶", "🍎"]'::jsonb, '🐱', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🐱.', 'penalaran', 2),
  ('mission', 301, null, null, 1, 'choice', 'Isi yang kosong:
🔵 🐶 ❓ 🐶 🔵 🐶', '["🍎", "🔵", "🐶"]'::jsonb, '🔵', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🔵.', 'penalaran', 3),
  ('mission', 301, null, null, 1, 'choice', 'Lanjutkan pola:
🍇 🍎 🍇 🍎 ❓', '["🍇", "🍎", "🍌"]'::jsonb, '🍇', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🍇.', 'penalaran', 4),
  ('mission', 301, null, null, 1, 'choice', 'Lanjutkan pola:
🌸 🟢 🌸 🟢 ❓', '["🟢", "🍎", "🌸"]'::jsonb, '🌸', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🌸.', 'penalaran', 5),
  ('mission', 301, null, null, 1, 'choice', 'Lanjutkan pola:
❤️ 🐶 ❤️ 🐶 ❓', '["🐶", "❤️", "🍎"]'::jsonb, '❤️', 'Lihat gambar yang berulang.', 'Berikutnya adalah ❤️.', 'penalaran', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (302, 3, 2, 'Pola Gambar (ABC)', 'Pola tiga gambar dan pola berulang.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 302, null, null, 1, 'choice', 'Lanjutkan pola:
🍌 🌸 🍌 🌸 🍌 ❓', '["🍌", "🌸", "❤️"]'::jsonb, '🌸', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🌸.', 'penalaran', 1),
  ('mission', 302, null, null, 1, 'choice', 'Isi yang kosong:
🐶 ❤️ 🟢 🐶 ❓ 🟢 🐶', '["🐶", "🟢", "❤️"]'::jsonb, '❤️', 'Lihat gambar yang berulang.', 'Yang hilang adalah ❤️.', 'penalaran', 2),
  ('mission', 302, null, null, 1, 'choice', 'Lanjutkan pola:
⭐ 🟡 ⭐ 🟡 ⭐ ❓', '["⭐", "🍎", "🟡"]'::jsonb, '🟡', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🟡.', 'penalaran', 3),
  ('mission', 302, null, null, 1, 'choice', 'Lanjutkan pola:
🟢 🟢 🟢 🟡 🟢 🟢 🟢 🟡 ❓', '["🟡", "🟢", "🔴"]'::jsonb, '🟢', 'Hitung berapa gambar yang sama berurutan.', 'Berikutnya adalah 🟢.', 'penalaran', 4),
  ('mission', 302, null, null, 1, 'choice', 'Lanjutkan pola:
🐶 🟢 🐶 🟢 ❓', '["🐶", "🍎", "🟢"]'::jsonb, '🐶', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🐶.', 'penalaran', 5),
  ('mission', 302, null, null, 1, 'choice', 'Lanjutkan pola:
🟡 🟡 🟡 🟢 🟡 🟡 🟡 🟢 ❓', '["🔴", "🟡", "🟢"]'::jsonb, '🟡', 'Hitung berapa gambar yang sama berurutan.', 'Berikutnya adalah 🟡.', 'penalaran', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (303, 3, 3, 'Pola Bilangan Naik', 'Pola bilangan yang bertambah satu.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 303, null, null, 1, 'choice', 'Isi yang kosong:
6, 7, ❓, 9, 10', '["10", "9", "8"]'::jsonb, '8', 'Angkanya naik satu-satu.', 'Yang hilang adalah 8.', 'penalaran', 1),
  ('mission', 303, null, null, 1, 'choice', 'Lanjutkan: 3, 4, 5, ❓', '["4", "6", "5"]'::jsonb, '6', 'Angkanya naik satu-satu.', '5 + 1 = 6.', 'penalaran', 2),
  ('mission', 303, null, null, 1, 'choice', 'Isi yang kosong:
6, ❓, 8, 9, 10', '["5", "7", "9"]'::jsonb, '7', 'Angkanya naik satu-satu.', 'Yang hilang adalah 7.', 'penalaran', 3),
  ('mission', 303, null, null, 1, 'choice', 'Angka berikutnya: 6, 7, 8, 9, ❓', '["8", "11", "10"]'::jsonb, '10', 'Naik satu-satu.', '10.', 'penalaran', 4),
  ('mission', 303, null, null, 1, 'choice', 'Isi yang kosong:
7, 8, 9, ❓, 11', '["9", "10", "8"]'::jsonb, '10', 'Angkanya naik satu-satu.', 'Yang hilang adalah 10.', 'penalaran', 5),
  ('mission', 303, null, null, 1, 'choice', 'Lanjutkan: 5, 6, 7, ❓', '["10", "8", "6"]'::jsonb, '8', 'Angkanya naik satu-satu.', '7 + 1 = 8.', 'penalaran', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (304, 3, 4, 'Pola Bilangan Turun', 'Pola bilangan yang berkurang satu.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 304, null, null, 1, 'choice', 'Lanjutkan: 20, 19, 18, ❓', '["19", "17", "18"]'::jsonb, '17', 'Angkanya turun satu-satu.', '18 − 1 = 17.', 'penalaran', 1),
  ('mission', 304, null, null, 1, 'choice', 'Isi yang kosong:
11, 10, ❓, 8, 7', '["8", "11", "9"]'::jsonb, '9', 'Angkanya turun satu-satu.', 'Yang hilang adalah 9.', 'penalaran', 2),
  ('mission', 304, null, null, 1, 'choice', 'Hitung mundur: 10, 9, ❓', '["10", "8", "9"]'::jsonb, '8', 'Angkanya turun satu-satu.', '8.', 'penalaran', 3),
  ('mission', 304, null, null, 1, 'choice', 'Isi yang kosong:
16, 15, ❓, 13, 12', '["13", "14", "15"]'::jsonb, '14', 'Angkanya turun satu-satu.', 'Yang hilang adalah 14.', 'penalaran', 4),
  ('mission', 304, null, null, 1, 'choice', 'Lanjutkan: 17, 16, 15, ❓', '["14", "16", "12"]'::jsonb, '14', 'Angkanya turun satu-satu.', '15 − 1 = 14.', 'penalaran', 5),
  ('mission', 304, null, null, 1, 'choice', 'Hitung mundur: 6, 5, ❓', '["2", "3", "4"]'::jsonb, '4', 'Angkanya turun satu-satu.', '4.', 'penalaran', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (305, 3, 5, 'Hitung Loncat 2, 5, 10', 'Menghitung loncat dua-dua, lima-lima, sepuluh-sepuluh.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 305, null, null, 1, 'choice', 'Isi yang kosong (loncat 5):
5, 10, 15, ❓, 25', '["22", "19", "20"]'::jsonb, '20', 'Angkanya naik 5-5.', 'Yang hilang adalah 20.', 'penalaran', 1),
  ('mission', 305, null, null, 1, 'choice', '5 + 5 = ...', '["8", "10", "9"]'::jsonb, '10', 'Loncat 5-5 sebanyak 2 kali.', '5 dikali 2 = 10.', 'penalaran', 2),
  ('mission', 305, null, null, 1, 'choice', 'Hitung loncat 2:
4, 6, 8, ❓', '["10", "11", "9"]'::jsonb, '10', 'Angkanya naik 2-2.', '8 + 2 = 10.', 'penalaran', 3),
  ('mission', 305, null, null, 1, 'choice', '5 + 5 + 5 + 5 = ...', '["18", "20", "21"]'::jsonb, '20', 'Loncat 5-5 sebanyak 4 kali.', '5 dikali 4 = 20.', 'penalaran', 4),
  ('mission', 305, null, null, 1, 'choice', 'Isi yang kosong (loncat 5):
5, ❓, 15, 20, 25', '["11", "10", "8"]'::jsonb, '10', 'Angkanya naik 5-5.', 'Yang hilang adalah 10.', 'penalaran', 5),
  ('mission', 305, null, null, 1, 'choice', 'Hitung loncat 2:
2, 4, 6, ❓', '["9", "8", "6"]'::jsonb, '8', 'Angkanya naik 2-2.', '6 + 2 = 8.', 'penalaran', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (306, 3, 6, 'Bilangan yang Hilang', 'Mencari angka yang hilang pada penjumlahan dan pengurangan.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 306, null, null, 1, 'choice', '❓ − 5 = 3', '["9", "10", "8"]'::jsonb, '8', '3 + 5.', '8 − 5 = 3.', 'penalaran', 1),
  ('mission', 306, null, null, 1, 'choice', '❓ − 12 = 6', '["18", "19", "20"]'::jsonb, '18', '6 + 12.', '18 − 12 = 6.', 'penalaran', 2),
  ('mission', 306, null, null, 1, 'choice', '❓ + 7 = 9', '["2", "1", "4"]'::jsonb, '2', '9 − 7.', '2 + 7 = 9.', 'penalaran', 3),
  ('mission', 306, null, null, 1, 'choice', '❓ − 8 = 8', '["15", "16", "18"]'::jsonb, '16', '8 + 8.', '16 − 8 = 8.', 'penalaran', 4),
  ('mission', 306, null, null, 1, 'choice', '❓ + 9 = 15', '["7", "5", "6"]'::jsonb, '6', '15 − 9.', '6 + 9 = 15.', 'penalaran', 5),
  ('mission', 306, null, null, 1, 'choice', '4 + ❓ = 10', '["6", "7", "8"]'::jsonb, '6', '10 − 4.', '4 + 6 = 10.', 'penalaran', 6),
  ('mission', 306, null, null, 1, 'choice', '❓ − 1 = 5', '["4", "7", "6"]'::jsonb, '6', '5 + 1.', '6 − 1 = 5.', 'penalaran', 7),
  ('mission', 306, null, null, 1, 'choice', '❓ + 11 = 13', '["1", "3", "2"]'::jsonb, '2', '13 − 11.', '2 + 11 = 13.', 'penalaran', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (307, 3, 7, 'Urutan & Peringkat', 'Siapa paling depan, paling belakang, paling tinggi.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 307, null, null, 1, 'choice', 'Raka berdiri di belakang Maya.
Lina berdiri di belakang Raka.
Siapa yang paling depan?', '["Lina", "Maya", "Raka"]'::jsonb, 'Maya', 'Yang berdiri di depan tidak punya orang di depannya.', 'Jawabannya Maya.', 'penalaran', 1),
  ('mission', 307, null, null, 1, 'choice', 'Putri berdiri di depan Maya.
Maya berdiri di depan Raka.
Siapa yang berdiri di tengah?', '["Maya", "Putri", "Raka"]'::jsonb, 'Maya', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Maya.', 'penalaran', 2),
  ('mission', 307, null, null, 1, 'choice', 'Andi berdiri di depan Putri.
Putri berdiri di depan Maya.
Siapa yang paling belakang?', '["Putri", "Andi", "Maya"]'::jsonb, 'Maya', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Maya.', 'penalaran', 3),
  ('mission', 307, null, null, 1, 'choice', 'Siti lebih tinggi dari Budi.
Budi lebih tinggi dari Rina.
Siapa yang paling pendek?', '["Budi", "Siti", "Rina"]'::jsonb, 'Rina', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Rina.', 'penalaran', 4),
  ('mission', 307, null, null, 1, 'choice', 'Dina masuk garis finis sebelum Andi.
Andi masuk garis finis sebelum Citra.
Siapa yang masuk finis paling akhir?', '["Dina", "Andi", "Citra"]'::jsonb, 'Citra', 'Yang masuk paling awal menjadi juara.', 'Urutannya Dina, Andi, Citra.', 'penalaran', 5),
  ('mission', 307, null, null, 1, 'choice', 'Joko berdiri di depan Nia.
Nia berdiri di depan Putri.
Siapa yang paling belakang?', '["Putri", "Nia", "Joko"]'::jsonb, 'Putri', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Putri.', 'penalaran', 6),
  ('mission', 307, null, null, 1, 'choice', 'Wati masuk garis finis sebelum Budi.
Budi masuk garis finis sebelum Eko.
Siapa yang masuk finis paling akhir?', '["Eko", "Budi", "Wati"]'::jsonb, 'Eko', 'Yang masuk paling awal menjadi juara.', 'Urutannya Wati, Budi, Eko.', 'penalaran', 7),
  ('mission', 307, null, null, 1, 'choice', 'Putri berdiri di depan Wati.
Wati berdiri di depan Sari.
Siapa yang paling depan?', '["Wati", "Sari", "Putri"]'::jsonb, 'Putri', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Putri.', 'penalaran', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (308, 3, 8, 'Lebih Banyak Berapa?', 'Menghitung selisih dua kelompok.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 308, null, null, 1, 'choice', '🌸 🌸 🌸 🌸 🌸
🍊
Bunga lebih banyak berapa dari jeruk?', '["6", "5", "4"]'::jsonb, '4', 'Kurangkan: banyak − sedikit.', '5 − 1 = 4.', 'penalaran', 1),
  ('mission', 308, null, null, 1, 'choice', '🐰 🐰 🐰 🐰 🐰 🐰
⭐ ⭐ ⭐ ⭐ ⭐
Kelinci lebih banyak berapa dari bintang?', '["1", "2", "0"]'::jsonb, '1', 'Kurangkan: banyak − sedikit.', '6 − 5 = 1.', 'penalaran', 2),
  ('mission', 308, null, null, 1, 'choice', '📚 📚 📚 📚 📚 📚
🐔 🐔 🐔
Buku lebih banyak berapa dari ayam?', '["2", "3", "4"]'::jsonb, '3', 'Kurangkan: banyak − sedikit.', '6 − 3 = 3.', 'penalaran', 3),
  ('mission', 308, null, null, 1, 'choice', '⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐
🦆 🦆 🦆 🦆 🦆 🦆 🦆
Bintang lebih banyak berapa dari bebek?', '["2", "0", "1"]'::jsonb, '1', 'Kurangkan: banyak − sedikit.', '8 − 7 = 1.', 'penalaran', 4),
  ('mission', 308, null, null, 1, 'choice', 'Sari punya 12 kue.
Maya punya 4 kue.
Sari lebih banyak ... kue dari Maya.', '["10", "6", "8"]'::jsonb, '8', 'Kurangkan: banyak − sedikit.', '12 − 4 = 8.', 'penalaran', 5),
  ('mission', 308, null, null, 1, 'choice', 'Doni punya 10 permen. Wati punya 1 permen.
Wati perlu tambah ... permen supaya sama banyak.', '["8", "7", "9"]'::jsonb, '9', 'Berapa kurangnya?', '10 − 1 = 9.', 'penalaran', 6),
  ('mission', 308, null, null, 1, 'choice', '🍇 🍇 🍇
🍓
Anggur lebih banyak berapa dari stroberi?', '["0", "3", "2"]'::jsonb, '2', 'Kurangkan: banyak − sedikit.', '3 − 1 = 2.', 'penalaran', 7),
  ('mission', 308, null, null, 1, 'choice', 'Sari punya 11 jeruk.
Putri punya 9 jeruk.
Sari lebih banyak ... jeruk dari Putri.', '["3", "2", "1"]'::jsonb, '2', 'Kurangkan: banyak − sedikit.', '11 − 9 = 2.', 'penalaran', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (309, 3, 9, 'Seimbang & Sama Nilai', 'Timbangan dan penjumlahan yang hasilnya sama.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 309, null, null, 1, 'choice', '⚖️ Timbangan kiri: 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟
Timbangan kanan: 🐟 🐟 🐟 🐟 🐟
Agar seimbang, kanan perlu tambah ... ikan.', '["4", "5", "7"]'::jsonb, '5', 'Berapa kurangnya di kanan?', '10 − 5 = 5.', 'penalaran', 1),
  ('mission', 309, null, null, 1, 'choice', 'Mana yang hasilnya sama dengan 7 + 2?', '["11 + 9", "3 + 6", "8 + 2"]'::jsonb, '3 + 6', 'Hitung 7 + 2 dulu.', '7 + 2 = 9 dan 3 + 6 = 9.', 'penalaran', 2),
  ('mission', 309, null, null, 1, 'choice', '8 + 2 = 8 + ❓', '["4", "2", "3"]'::jsonb, '2', 'Kedua sisi harus sama.', '8 + 2 = 10; 8 + 2 = 10.', 'penalaran', 3),
  ('mission', 309, null, null, 1, 'choice', '⚖️ Timbangan kiri: ✏️ ✏️ ✏️ ✏️ ✏️ ✏️ ✏️ ✏️
Timbangan kanan: ✏️
Agar seimbang, kanan perlu tambah ... pensil.', '["8", "7", "5"]'::jsonb, '7', 'Berapa kurangnya di kanan?', '8 − 1 = 7.', 'penalaran', 4),
  ('mission', 309, null, null, 1, 'choice', '⚖️ Timbangan kiri: 🐟 🐟 🐟 🐟 🐟 🐟 🐟 🐟
Timbangan kanan: 🐟 🐟
Agar seimbang, kanan perlu tambah ... ikan.', '["6", "7", "8"]'::jsonb, '6', 'Berapa kurangnya di kanan?', '8 − 2 = 6.', 'penalaran', 5),
  ('mission', 309, null, null, 1, 'choice', 'Tono punya 15 kelereng.
Siti punya 14 kelereng.
Siapa yang kelerengnya lebih banyak?', '["Sama banyak", "Tono", "Siti"]'::jsonb, 'Tono', 'Bandingkan kedua angka.', '15 lebih besar dari 14.', 'penalaran', 6),
  ('mission', 309, null, null, 1, 'choice', 'Mana yang hasilnya sama dengan 2 + 4?', '["7 + 1", "2 + 8", "1 + 5"]'::jsonb, '1 + 5', 'Hitung 2 + 4 dulu.', '2 + 4 = 6 dan 1 + 5 = 6.', 'penalaran', 7),
  ('mission', 309, null, null, 1, 'choice', '5 + 3 = 3 + ❓', '["7", "3", "5"]'::jsonb, '5', 'Kedua sisi harus sama.', '5 + 3 = 8; 3 + 5 = 8.', 'penalaran', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (310, 3, 10, 'Penalaran Campuran', 'Gabungan pola, urutan, dan kesetaraan.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 310, null, null, 1, 'choice', 'Hitung loncat 10:
10, 20, 30, ❓', '["40", "38", "42"]'::jsonb, '40', 'Angkanya naik 10-10.', '30 + 10 = 40.', 'penalaran', 1),
  ('mission', 310, null, null, 1, 'choice', 'Isi yang kosong:
🍎 🍌 🍎 🍌 ❓ 🍌', '["🍇", "🍌", "🍎"]'::jsonb, '🍎', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🍎.', 'penalaran', 2),
  ('mission', 310, null, null, 1, 'choice', '9 + ❓ = 19', '["10", "8", "11"]'::jsonb, '10', '19 − 9.', '9 + 10 = 19.', 'penalaran', 3),
  ('mission', 310, null, null, 1, 'choice', 'Lanjutkan: 6, 8, 10, ❓', '["12", "11", "14"]'::jsonb, '12', 'Naik dua-dua.', '10 + 2 = 12.', 'penalaran', 4),
  ('mission', 310, null, null, 1, 'choice', '8 + ❓ = 18', '["10", "8", "12"]'::jsonb, '10', '18 − 8.', '8 + 10 = 18.', 'penalaran', 5),
  ('mission', 310, null, null, 1, 'choice', '3 + ❓ = 20', '["17", "18", "19"]'::jsonb, '17', '20 − 3.', '3 + 17 = 20.', 'penalaran', 6),
  ('mission', 310, null, null, 1, 'choice', 'Isi yang kosong:
🍊 🌸 🍊 🌸 ❓ 🌸', '["🌸", "🍊", "🍎"]'::jsonb, '🍊', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🍊.', 'penalaran', 7),
  ('mission', 310, null, null, 1, 'choice', 'Isi yang kosong:
7, 8, 9, ❓, 11', '["10", "11", "8"]'::jsonb, '10', 'Angkanya naik satu-satu.', 'Yang hilang adalah 10.', 'penalaran', 8)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('boss', null, 3, null, 1, 'choice', 'Lanjutkan: 4, 6, 8, ❓', '["10", "12", "9"]'::jsonb, '10', 'Naik dua-dua.', '8 + 2 = 10.', 'penalaran', 1),
  ('boss', null, 3, null, 1, 'choice', '2 + ❓ = 7', '["5", "7", "3"]'::jsonb, '5', '7 − 2.', '2 + 5 = 7.', 'penalaran', 2),
  ('boss', null, 3, null, 1, 'choice', 'Doni lebih tinggi dari Joko.
Joko lebih tinggi dari Andi.
Siapa yang paling tinggi?', '["Doni", "Joko", "Andi"]'::jsonb, 'Doni', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Doni.', 'penalaran', 3),
  ('boss', null, 3, null, 1, 'choice', 'Lanjutkan: 6, 8, 10, ❓', '["14", "12", "13"]'::jsonb, '12', 'Naik dua-dua.', '10 + 2 = 12.', 'penalaran', 4),
  ('boss', null, 3, null, 1, 'choice', 'Raka punya 7 balon.
Budi punya 5 balon.
Raka lebih banyak ... balon dari Budi.', '["0", "2", "3"]'::jsonb, '2', 'Kurangkan: banyak − sedikit.', '7 − 5 = 2.', 'penalaran', 5),
  ('boss', null, 3, null, 1, 'choice', 'Rina lebih tinggi dari Putri.
Putri lebih tinggi dari Dina.
Siapa yang paling tinggi?', '["Putri", "Rina", "Dina"]'::jsonb, 'Rina', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Rina.', 'penalaran', 6),
  ('boss', null, 3, null, 1, 'choice', 'Isi yang kosong:
12, 13, 14, ❓, 16', '["16", "15", "13"]'::jsonb, '15', 'Angkanya naik satu-satu.', 'Yang hilang adalah 15.', 'penalaran', 7),
  ('boss', null, 3, null, 1, 'choice', 'Rina berdiri di depan Joko.
Joko berdiri di depan Maya.
Siapa yang paling depan?', '["Maya", "Rina", "Joko"]'::jsonb, 'Rina', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Rina.', 'penalaran', 8),
  ('boss', null, 3, null, 1, 'choice', 'Isi yang kosong:
🟢 ⭐ 🟢 ❓ 🟢 ⭐', '["🟢", "🍎", "⭐"]'::jsonb, '⭐', 'Lihat gambar yang berulang.', 'Yang hilang adalah ⭐.', 'penalaran', 9),
  ('boss', null, 3, null, 1, 'choice', 'Bayu lebih tinggi dari Putri.
Putri lebih tinggi dari Eko.
Siapa yang paling tinggi?', '["Eko", "Bayu", "Putri"]'::jsonb, 'Bayu', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Bayu.', 'penalaran', 10),
  ('boss', null, 3, null, 1, 'choice', 'Mana yang hasilnya sama dengan 5 + 2?', '["9 + 4", "7 + 3", "1 + 6"]'::jsonb, '1 + 6', 'Hitung 5 + 2 dulu.', '5 + 2 = 7 dan 1 + 6 = 7.', 'penalaran', 11),
  ('boss', null, 3, null, 1, 'choice', 'Nia punya 10 jeruk. Agus punya 2 jeruk.
Agus perlu tambah ... jeruk supaya sama banyak.', '["6", "8", "10"]'::jsonb, '8', 'Berapa kurangnya?', '10 − 2 = 8.', 'penalaran', 12),
  ('boss', null, 3, null, 1, 'choice', '❓ + 4 = 17', '["13", "15", "11"]'::jsonb, '13', '17 − 4.', '13 + 4 = 17.', 'penalaran', 13),
  ('boss', null, 3, null, 1, 'choice', 'Sari punya 10 kelereng.
Eko punya 15 kelereng.
Siapa yang kelerengnya lebih banyak?', '["Eko", "Sama banyak", "Sari"]'::jsonb, 'Eko', 'Bandingkan kedua angka.', '15 lebih besar dari 10.', 'penalaran', 14),
  ('boss', null, 3, null, 1, 'choice', '❓ + 2 = 4', '["0", "2", "1"]'::jsonb, '2', '4 − 2.', '2 + 2 = 4.', 'penalaran', 15),
  ('boss', null, 3, null, 1, 'choice', '9 + 1 = 5 + ❓', '["7", "5", "4"]'::jsonb, '5', 'Kedua sisi harus sama.', '9 + 1 = 10; 5 + 5 = 10.', 'penalaran', 16),
  ('boss', null, 3, null, 1, 'choice', 'Raka masuk garis finis sebelum Nia.
Nia masuk garis finis sebelum Budi.
Siapa yang menjadi juara 1?', '["Raka", "Nia", "Budi"]'::jsonb, 'Raka', 'Yang masuk paling awal menjadi juara.', 'Urutannya Raka, Nia, Budi.', 'penalaran', 17),
  ('boss', null, 3, null, 1, 'choice', 'Dina punya 5 apel.
Citra punya 4 apel.
Dina lebih banyak ... apel dari Citra.', '["2", "1", "0"]'::jsonb, '1', 'Kurangkan: banyak − sedikit.', '5 − 4 = 1.', 'penalaran', 18),
  ('boss', null, 3, null, 1, 'choice', '5 − ❓ = 3', '["3", "2", "0"]'::jsonb, '2', '5 − 3.', '5 − 2 = 3.', 'penalaran', 19),
  ('boss', null, 3, null, 1, 'choice', 'Budi masuk garis finis sebelum Wati.
Wati masuk garis finis sebelum Eko.
Siapa yang masuk finis paling akhir?', '["Eko", "Wati", "Budi"]'::jsonb, 'Eko', 'Yang masuk paling awal menjadi juara.', 'Urutannya Budi, Wati, Eko.', 'penalaran', 20),
  ('boss', null, 3, null, 1, 'choice', 'Dina punya 7 kelereng. Budi punya 8 kelereng.
Dina lebih sedikit ... kelereng dari Budi.', '["1", "3", "0"]'::jsonb, '1', 'Kurangkan: banyak − sedikit.', '8 − 7 = 1.', 'penalaran', 21),
  ('boss', null, 3, null, 1, 'choice', 'Siti berdiri di depan Dina.
Dina berdiri di depan Eko.
Siapa yang paling depan?', '["Eko", "Dina", "Siti"]'::jsonb, 'Siti', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Siti.', 'penalaran', 22),
  ('boss', null, 3, null, 1, 'choice', 'Nia punya 12 kue.
Budi punya 3 kue.
Nia lebih banyak ... kue dari Budi.', '["7", "9", "11"]'::jsonb, '9', 'Kurangkan: banyak − sedikit.', '12 − 3 = 9.', 'penalaran', 23),
  ('boss', null, 3, null, 1, 'choice', 'Isi yang kosong:
🍊 🌸 🍊 🌸 ❓ 🌸', '["🍎", "🌸", "🍊"]'::jsonb, '🍊', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🍊.', 'penalaran', 24)
on conflict do nothing;

-- ===== Wilayah 4 =====
insert into public.missions (id, region_id, number, title, description, grade) values (401, 4, 1, 'Cerita Gabung (sampai 10)', 'Soal cerita penjumlahan dengan hasil sampai 10.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 401, null, null, 1, 'choice', 'Ada 3 apel di atas meja. Lalu datang 7 apel lagi.
Sekarang ada ... apel.', '["8", "10", "11"]'::jsonb, '10', 'Digabung berarti ditambah.', '3 + 7 = 10.', 'cerita', 1),
  ('mission', 401, null, null, 1, 'choice', 'Bayu membeli 6 topi pagi hari dan 2 topi sore hari.
Bayu membeli ... topi semuanya.', '["9", "8", "6"]'::jsonb, '8', 'Digabung berarti ditambah.', '6 + 2 = 8.', 'cerita', 2),
  ('mission', 401, null, null, 1, 'choice', 'Raka punya 8 kue. Andi memberi 2 kue lagi.
Sekarang Raka punya ... kue.', '["10", "9", "8"]'::jsonb, '10', 'Digabung berarti ditambah.', '8 + 2 = 10.', 'cerita', 3),
  ('mission', 401, null, null, 1, 'choice', 'Putri punya 7 bunga. Doni memberi 3 bunga lagi.
Sekarang Putri punya ... bunga.', '["10", "8", "9"]'::jsonb, '10', 'Digabung berarti ditambah.', '7 + 3 = 10.', 'cerita', 4),
  ('mission', 401, null, null, 1, 'choice', 'Ada 8 kelereng di atas meja. Lalu datang 1 kelereng lagi.
Sekarang ada ... kelereng.', '["9", "7", "8"]'::jsonb, '9', 'Digabung berarti ditambah.', '8 + 1 = 9.', 'cerita', 5),
  ('mission', 401, null, null, 1, 'choice', 'Eko punya 1 apel. Agus memberi 5 apel lagi.
Sekarang Eko punya ... apel.', '["8", "7", "6"]'::jsonb, '6', 'Digabung berarti ditambah.', '1 + 5 = 6.', 'cerita', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (402, 4, 2, 'Cerita Diambil (sampai 10)', 'Soal cerita pengurangan dari bilangan sampai 10.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 402, null, null, 1, 'choice', 'Maya punya 7 stiker. 5 stiker hilang.
Sekarang Maya punya ... stiker.', '["2", "4", "3"]'::jsonb, '2', 'Diambil atau hilang berarti dikurangi.', '7 − 5 = 2.', 'cerita', 1),
  ('mission', 402, null, null, 1, 'choice', 'Budi punya 10 pensil. 7 pensil hilang.
Sekarang Budi punya ... pensil.', '["3", "1", "4"]'::jsonb, '3', 'Diambil atau hilang berarti dikurangi.', '10 − 7 = 3.', 'cerita', 2),
  ('mission', 402, null, null, 1, 'choice', 'Andi punya 10 stiker. 1 stiker hilang.
Sekarang Andi punya ... stiker.', '["7", "8", "9"]'::jsonb, '9', 'Diambil atau hilang berarti dikurangi.', '10 − 1 = 9.', 'cerita', 3),
  ('mission', 402, null, null, 1, 'choice', 'Ada 5 pensil di keranjang. Joko mengambil 3 pensil.
Sisa pensil di keranjang ... buah.', '["4", "1", "2"]'::jsonb, '2', 'Diambil atau hilang berarti dikurangi.', '5 − 3 = 2.', 'cerita', 4),
  ('mission', 402, null, null, 1, 'choice', 'Di meja ada 10 mangga. 1 mangga jatuh.
Sisa mangga di meja ... buah.', '["9", "7", "8"]'::jsonb, '9', 'Diambil atau hilang berarti dikurangi.', '10 − 1 = 9.', 'cerita', 5),
  ('mission', 402, null, null, 1, 'choice', 'Eko punya 8 bunga. 7 bunga hilang.
Sekarang Eko punya ... bunga.', '["3", "1", "2"]'::jsonb, '1', 'Diambil atau hilang berarti dikurangi.', '8 − 7 = 1.', 'cerita', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (403, 4, 3, 'Cerita Tambah (sampai 20)', 'Soal cerita penjumlahan dengan hasil sampai 20.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 403, null, null, 1, 'choice', 'Nia membeli 8 buku pagi hari dan 10 buku sore hari.
Nia membeli ... buku semuanya.', '["18", "17", "20"]'::jsonb, '18', 'Digabung berarti ditambah.', '8 + 10 = 18.', 'cerita', 1),
  ('mission', 403, null, null, 1, 'choice', 'Sari punya 13 buku. Wati memberi 2 buku lagi.
Sekarang Sari punya ... buku.', '["16", "13", "15"]'::jsonb, '15', 'Digabung berarti ditambah.', '13 + 2 = 15.', 'cerita', 2),
  ('mission', 403, null, null, 1, 'choice', 'Andi punya 13 bunga. Dina memberi 3 bunga lagi.
Sekarang Andi punya ... bunga.', '["15", "16", "14"]'::jsonb, '16', 'Digabung berarti ditambah.', '13 + 3 = 16.', 'cerita', 3),
  ('mission', 403, null, null, 1, 'choice', 'Andi punya 5 balon dan Dina punya 1 balon.
Berapa balon mereka berdua?', '["6", "4", "5"]'::jsonb, '6', 'Digabung berarti ditambah.', '5 + 1 = 6.', 'cerita', 4),
  ('mission', 403, null, null, 1, 'choice', 'Joko punya 13 kelereng. Rina memberi 3 kelereng lagi.
Sekarang Joko punya ... kelereng.', '["16", "15", "18"]'::jsonb, '16', 'Digabung berarti ditambah.', '13 + 3 = 16.', 'cerita', 5),
  ('mission', 403, null, null, 1, 'input', 'Nia membeli 5 pensil pagi hari dan 15 pensil sore hari.
Nia membeli ... pensil semuanya.', null, '20', 'Digabung berarti ditambah.', '5 + 15 = 20.', 'cerita', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (404, 4, 4, 'Cerita Kurang (sampai 20)', 'Soal cerita pengurangan dari bilangan sampai 20.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 404, null, null, 1, 'choice', 'Siti punya 18 kelereng. 6 kelereng diberikan kepada Eko.
Sisa kelereng Siti ada ... buah.', '["11", "12", "10"]'::jsonb, '12', 'Diambil atau hilang berarti dikurangi.', '18 − 6 = 12.', 'cerita', 1),
  ('mission', 404, null, null, 1, 'choice', 'Ada 15 kue di keranjang. Budi mengambil 9 kue.
Sisa kue di keranjang ... buah.', '["5", "6", "4"]'::jsonb, '6', 'Diambil atau hilang berarti dikurangi.', '15 − 9 = 6.', 'cerita', 2),
  ('mission', 404, null, null, 1, 'choice', 'Lina punya 8 buku. 3 buku hilang.
Sekarang Lina punya ... buku.', '["6", "3", "5"]'::jsonb, '5', 'Diambil atau hilang berarti dikurangi.', '8 − 3 = 5.', 'cerita', 3),
  ('mission', 404, null, null, 1, 'choice', 'Ada 12 topi di keranjang. Joko mengambil 1 topi.
Sisa topi di keranjang ... buah.', '["9", "11", "13"]'::jsonb, '11', 'Diambil atau hilang berarti dikurangi.', '12 − 1 = 11.', 'cerita', 4),
  ('mission', 404, null, null, 1, 'choice', 'Siti punya 15 balon. 1 balon hilang.
Sekarang Siti punya ... balon.', '["12", "16", "14"]'::jsonb, '14', 'Diambil atau hilang berarti dikurangi.', '15 − 1 = 14.', 'cerita', 5),
  ('mission', 404, null, null, 1, 'choice', 'Ada 12 buku di keranjang. Wati mengambil 4 buku.
Sisa buku di keranjang ... buah.', '["6", "10", "8"]'::jsonb, '8', 'Diambil atau hilang berarti dikurangi.', '12 − 4 = 8.', 'cerita', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (405, 4, 5, 'Cerita Bergambar', 'Cerita dengan gambar yang dihitung bersama.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 405, null, null, 1, 'choice', 'Di taman ada:
🦆
🐔 🐔 🐔
Berapa banyak semuanya?', '["5", "2", "4"]'::jsonb, '4', 'Hitung semua gambar.', '1 + 3 = 4.', 'cerita', 1),
  ('mission', 405, null, null, 1, 'choice', 'Nia punya:
🎈 🎈 🎈 🎈 🎈 🎈
Ia diberi lagi:
🎈 🎈
Sekarang ada ... balon.', '["10", "8", "7"]'::jsonb, '8', 'Hitung semuanya.', '6 + 2 = 8.', 'cerita', 2),
  ('mission', 405, null, null, 1, 'choice', 'Di taman ada:
🍊 🍊 🍊 🍊 🍊
🧁 🧁
Berapa banyak semuanya?', '["7", "8", "5"]'::jsonb, '7', 'Hitung semua gambar.', '5 + 2 = 7.', 'cerita', 3),
  ('mission', 405, null, null, 1, 'choice', 'Andi punya:
🌸 🌸
Ia diberi lagi:
🌸 🌸 🌸 🌸 🌸 🌸 🌸
Sekarang ada ... bunga.', '["10", "9", "8"]'::jsonb, '9', 'Hitung semuanya.', '2 + 7 = 9.', 'cerita', 4),
  ('mission', 405, null, null, 1, 'choice', 'Sari punya:
🍬 🍬 🍬 🍬
1 permen dimakan atau diberikan.
Sisanya ada ... permen.', '["4", "5", "3"]'::jsonb, '3', 'Kurangi dari banyaknya semula.', '4 − 1 = 3.', 'cerita', 5),
  ('mission', 405, null, null, 1, 'choice', 'Di taman ada:
🎈 🎈 🎈
✏️ ✏️ ✏️ ✏️ ✏️ ✏️
Berapa banyak semuanya?', '["10", "9", "11"]'::jsonb, '9', 'Hitung semua gambar.', '3 + 6 = 9.', 'cerita', 6)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (406, 4, 6, 'Cerita Berapa Lagi?', 'Mencari bilangan yang belum diketahui dalam cerita.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 406, null, null, 1, 'choice', 'Putri punya 5 pensil. Putri ingin punya 7 pensil.
Putri perlu ... pensil lagi.', '["3", "0", "2"]'::jsonb, '2', 'Berapa lagi dari 5 agar menjadi 7?', '5 + 2 = 7.', 'cerita', 1),
  ('mission', 406, null, null, 1, 'choice', 'Ada 11 kursi. 9 kursi sudah diduduki.
Sisa kursi kosong ... buah.', '["4", "2", "3"]'::jsonb, '2', 'Kursi kosong = semua − yang diduduki.', '11 − 9 = 2.', 'cerita', 2),
  ('mission', 406, null, null, 1, 'choice', 'Andi punya 7 pensil. Andi ingin punya 9 pensil.
Andi perlu ... pensil lagi.', '["4", "3", "2"]'::jsonb, '2', 'Berapa lagi dari 7 agar menjadi 9?', '7 + 2 = 9.', 'cerita', 3),
  ('mission', 406, null, null, 1, 'choice', 'Raka punya 6 balon. Raka ingin punya 12 balon.
Raka perlu ... balon lagi.', '["8", "6", "5"]'::jsonb, '6', 'Berapa lagi dari 6 agar menjadi 12?', '6 + 6 = 12.', 'cerita', 4),
  ('mission', 406, null, null, 1, 'choice', 'Andi punya beberapa pensil. Ia membeli 4 pensil lagi dan sekarang punya 7 pensil.
Awalnya Andi punya ... pensil.', '["1", "4", "3"]'::jsonb, '3', 'Awalnya + beli = sekarang.', '3 + 4 = 7.', 'cerita', 5),
  ('mission', 406, null, null, 1, 'choice', 'Ada 6 kursi. 5 kursi sudah diduduki.
Sisa kursi kosong ... buah.', '["1", "3", "2"]'::jsonb, '1', 'Kursi kosong = semua − yang diduduki.', '6 − 5 = 1.', 'cerita', 6),
  ('mission', 406, null, null, 1, 'choice', 'Agus punya beberapa stiker. Ia membeli 3 stiker lagi dan sekarang punya 5 stiker.
Awalnya Agus punya ... stiker.', '["0", "3", "2"]'::jsonb, '2', 'Awalnya + beli = sekarang.', '2 + 3 = 5.', 'cerita', 7),
  ('mission', 406, null, null, 1, 'choice', 'Lina punya 3 permen. Lina ingin punya 8 permen.
Lina perlu ... permen lagi.', '["7", "3", "5"]'::jsonb, '5', 'Berapa lagi dari 3 agar menjadi 8?', '3 + 5 = 8.', 'cerita', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (407, 4, 7, 'Cerita Perbandingan', 'Siapa yang lebih banyak dan selisihnya.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 407, null, null, 1, 'choice', 'Umur Budi 8 tahun. Sari lebih muda 2 tahun dari Budi.
Umur Sari ... tahun.', '["5", "6", "8"]'::jsonb, '6', 'Lebih muda berarti umurnya dikurangi.', '8 − 2 = 6.', 'cerita', 1),
  ('mission', 407, null, null, 1, 'choice', 'Umur Rina 6 tahun. Dina lebih muda 2 tahun dari Rina.
Umur Dina ... tahun.', '["4", "3", "2"]'::jsonb, '4', 'Lebih muda berarti umurnya dikurangi.', '6 − 2 = 4.', 'cerita', 2),
  ('mission', 407, null, null, 1, 'choice', 'Budi punya 4 stiker. Doni punya 11 stiker.
Jika digabung, ada ... stiker.', '["15", "14", "13"]'::jsonb, '15', 'Digabung berarti ditambah.', '4 + 11 = 15.', 'cerita', 3),
  ('mission', 407, null, null, 1, 'choice', 'Rina punya 9 topi. Raka punya 4 topi.
Siapa yang punya topi lebih sedikit?', '["Raka", "Rina", "Sama banyak"]'::jsonb, 'Raka', 'Bandingkan kedua banyaknya.', '9 dan 4.', 'cerita', 4),
  ('mission', 407, null, null, 1, 'choice', 'Tono punya 7 stiker. Agus punya 14 stiker.
Siapa yang punya stiker lebih sedikit?', '["Tono", "Sama banyak", "Agus"]'::jsonb, 'Tono', 'Bandingkan kedua banyaknya.', '7 dan 14.', 'cerita', 5),
  ('mission', 407, null, null, 1, 'choice', 'Sari punya 13 kue. Citra punya 8 kue.
Sari lebih banyak ... kue dari Citra.', '["3", "6", "5"]'::jsonb, '5', 'Kurangkan: banyak − sedikit.', '13 − 8 = 5.', 'cerita', 6),
  ('mission', 407, null, null, 1, 'choice', 'Umur Doni 5 tahun. Budi lebih muda 1 tahun dari Doni.
Umur Budi ... tahun.', '["3", "5", "4"]'::jsonb, '4', 'Lebih muda berarti umurnya dikurangi.', '5 − 1 = 4.', 'cerita', 7),
  ('mission', 407, null, null, 1, 'choice', 'Fajar punya 6 buku. Eko punya 12 buku.
Siapa yang punya buku lebih banyak?', '["Eko", "Fajar", "Sama banyak"]'::jsonb, 'Eko', 'Bandingkan kedua banyaknya.', '6 dan 12.', 'cerita', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (408, 4, 8, 'Cerita Uang', 'Cerita belanja dengan uang rupiah sederhana.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 408, null, null, 1, 'choice', 'Mana uang yang lebih banyak?', '["Sama banyak", "Rp 1.000", "Rp 6.000"]'::jsonb, 'Rp 6.000', 'Bandingkan angkanya.', 'Rp 6.000 lebih banyak.', 'cerita', 1),
  ('mission', 408, null, null, 1, 'choice', 'Siti punya uang Rp 4.000.
Siti membeli es krim seharga Rp 1.000.
Sisa uang Siti ...', '["Rp 5.000", "Rp 4.000", "Rp 3.000"]'::jsonb, 'Rp 3.000', 'Uang dikurangi harga barang.', '4 − 1 = 3, jadi Rp 3.000.', 'cerita', 2),
  ('mission', 408, null, null, 1, 'choice', 'Ibu memberi Bayu uang Rp 5.000.
Ayah memberi Rp 5.000.
Uang Bayu sekarang ...', '["Rp 8.000", "Rp 9.000", "Rp 10.000"]'::jsonb, 'Rp 10.000', 'Tambahkan pemberian Ibu dan Ayah.', '5 + 5 = 10.', 'cerita', 3),
  ('mission', 408, null, null, 1, 'choice', 'Ibu memberi Raka uang Rp 4.000.
Ayah memberi Rp 1.000.
Uang Raka sekarang ...', '["Rp 3.000", "Rp 6.000", "Rp 5.000"]'::jsonb, 'Rp 5.000', 'Tambahkan pemberian Ibu dan Ayah.', '4 + 1 = 5.', 'cerita', 4),
  ('mission', 408, null, null, 1, 'choice', 'Rina punya uang Rp 5.000.
Rina membeli es krim seharga Rp 1.000.
Sisa uang Rina ...', '["Rp 5.000", "Rp 4.000", "Rp 3.000"]'::jsonb, 'Rp 4.000', 'Uang dikurangi harga barang.', '5 − 1 = 4, jadi Rp 4.000.', 'cerita', 5),
  ('mission', 408, null, null, 1, 'choice', 'Ibu memberi Nia uang Rp 4.000.
Ayah memberi Rp 3.000.
Uang Nia sekarang ...', '["Rp 9.000", "Rp 8.000", "Rp 7.000"]'::jsonb, 'Rp 7.000', 'Tambahkan pemberian Ibu dan Ayah.', '4 + 3 = 7.', 'cerita', 6),
  ('mission', 408, null, null, 1, 'choice', 'Es krim harganya Rp 6.000.
Penghapus harganya Rp 4.000.
Jumlah harganya ...', '["Rp 9.000", "Rp 8.000", "Rp 10.000"]'::jsonb, 'Rp 10.000', 'Tambahkan kedua harga.', '6 + 4 = 10, jadi Rp 10.000.', 'cerita', 7),
  ('mission', 408, null, null, 1, 'choice', 'Kue harganya Rp 5.000.
Es krim harganya Rp 4.000.
Jumlah harganya ...', '["Rp 9.000", "Rp 7.000", "Rp 8.000"]'::jsonb, 'Rp 9.000', 'Tambahkan kedua harga.', '5 + 4 = 9, jadi Rp 9.000.', 'cerita', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (409, 4, 9, 'Cerita Tiga Bilangan', 'Cerita dengan dua langkah hitung.', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 409, null, null, 1, 'choice', 'Pagi hari Rina punya 7 permen.
Siang hari dapat 6 permen.
Sore hari dapat 2 permen.
Semuanya ada ... permen.', '["17", "15", "13"]'::jsonb, '15', 'Tambahkan dua dulu, lalu tambah lagi.', '7 + 6 = 13; 13 + 2 = 15.', 'cerita', 1),
  ('mission', 409, null, null, 1, 'choice', 'Citra punya 14 kelereng. Ia memberi 1 kelereng kepada Ani dan 4 kelereng kepada Rudi.
Sisa kelereng Citra ... buah.', '["9", "7", "11"]'::jsonb, '9', 'Kurangi dua kali.', '14 − 1 = 13; 13 − 4 = 9.', 'cerita', 2),
  ('mission', 409, null, null, 1, 'choice', 'Ada 10 pensil di rak. Budi mengambil 9 pensil.
Lalu ditambah 3 pensil lagi.
Sekarang ada ... pensil di rak.', '["4", "6", "5"]'::jsonb, '4', 'Kurangi dulu, lalu tambah.', '10 − 9 = 1; 1 + 3 = 4.', 'cerita', 3),
  ('mission', 409, null, null, 1, 'choice', 'Bayu punya 7 topi. Ia diberi 8 topi.
Lalu ia memberikan 11 topi kepada adik.
Sisa topi Bayu ... buah.', '["4", "2", "6"]'::jsonb, '4', 'Tambah dulu, lalu kurangi.', '7 + 8 = 15; 15 − 11 = 4.', 'cerita', 4),
  ('mission', 409, null, null, 1, 'choice', 'Siti punya 11 buku. Ia memberi 3 buku kepada Ani dan 4 buku kepada Rudi.
Sisa buku Siti ... buah.', '["5", "4", "6"]'::jsonb, '4', 'Kurangi dua kali.', '11 − 3 = 8; 8 − 4 = 4.', 'cerita', 5),
  ('mission', 409, null, null, 1, 'choice', 'Rina punya 14 stiker. Ia memberi 3 stiker kepada Ani dan 3 stiker kepada Rudi.
Sisa stiker Rina ... buah.', '["10", "7", "8"]'::jsonb, '8', 'Kurangi dua kali.', '14 − 3 = 11; 11 − 3 = 8.', 'cerita', 6),
  ('mission', 409, null, null, 1, 'choice', 'Joko punya 5 permen. Ia diberi 7 permen.
Lalu ia memberikan 11 permen kepada adik.
Sisa permen Joko ... buah.', '["1", "2", "3"]'::jsonb, '1', 'Tambah dulu, lalu kurangi.', '5 + 7 = 12; 12 − 11 = 1.', 'cerita', 7),
  ('mission', 409, null, null, 1, 'choice', 'Pagi hari Andi punya 5 stiker.
Siang hari dapat 8 stiker.
Sore hari dapat 1 stiker.
Semuanya ada ... stiker.', '["13", "15", "14"]'::jsonb, '14', 'Tambahkan dua dulu, lalu tambah lagi.', '5 + 8 = 13; 13 + 1 = 14.', 'cerita', 8)
on conflict do nothing;
insert into public.missions (id, region_id, number, title, description, grade) values (410, 4, 10, 'Cerita Campuran', 'Petualangan soal cerita terakhir!', 1) on conflict (id) do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('mission', 410, null, null, 1, 'choice', 'Siti punya 6 permen. Siti ingin punya 7 permen.
Siti perlu ... permen lagi.', '["2", "3", "1"]'::jsonb, '1', 'Berapa lagi dari 6 agar menjadi 7?', '6 + 1 = 7.', 'cerita', 1),
  ('mission', 410, null, null, 1, 'choice', 'Budi punya:
⭐ ⭐ ⭐
Ia diberi lagi:
⭐ ⭐ ⭐ ⭐
Sekarang ada ... stiker.', '["5", "8", "7"]'::jsonb, '7', 'Hitung semuanya.', '3 + 4 = 7.', 'cerita', 2),
  ('mission', 410, null, null, 1, 'choice', 'Doni punya:
🔵 🔵 🔵
Ia diberi lagi:
🔵 🔵 🔵 🔵
Sekarang ada ... kelereng.', '["5", "7", "6"]'::jsonb, '7', 'Hitung semuanya.', '3 + 4 = 7.', 'cerita', 3),
  ('mission', 410, null, null, 1, 'choice', 'Andi punya uang Rp 4.000.
Andi membeli pensil seharga Rp 2.000.
Sisa uang Andi ...', '["Rp 4.000", "Rp 3.000", "Rp 2.000"]'::jsonb, 'Rp 2.000', 'Uang dikurangi harga barang.', '4 − 2 = 2, jadi Rp 2.000.', 'cerita', 4),
  ('mission', 410, null, null, 1, 'choice', 'Maya punya 13 topi. Bayu punya 8 topi.
Maya lebih banyak ... topi dari Bayu.', '["3", "7", "5"]'::jsonb, '5', 'Kurangkan: banyak − sedikit.', '13 − 8 = 5.', 'cerita', 5),
  ('mission', 410, null, null, 1, 'choice', 'Rina punya 9 permen. Rina ingin punya 12 permen.
Rina perlu ... permen lagi.', '["4", "1", "3"]'::jsonb, '3', 'Berapa lagi dari 9 agar menjadi 12?', '9 + 3 = 12.', 'cerita', 6),
  ('mission', 410, null, null, 1, 'choice', 'Dina punya:
⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐
9 stiker dimakan atau diberikan.
Sisanya ada ... stiker.', '["1", "0", "2"]'::jsonb, '1', 'Kurangi dari banyaknya semula.', '10 − 9 = 1.', 'cerita', 7),
  ('mission', 410, null, null, 1, 'choice', 'Wati punya:
🥭 🥭 🥭 🥭
Ia diberi lagi:
🥭 🥭 🥭
Sekarang ada ... mangga.', '["7", "8", "5"]'::jsonb, '7', 'Hitung semuanya.', '4 + 3 = 7.', 'cerita', 8)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('boss', null, 4, null, 1, 'choice', 'Joko punya 5 kue. Ia diberi 6 kue.
Lalu ia memberikan 8 kue kepada adik.
Sisa kue Joko ... buah.', '["1", "5", "3"]'::jsonb, '3', 'Tambah dulu, lalu kurangi.', '5 + 6 = 11; 11 − 8 = 3.', 'cerita', 1),
  ('boss', null, 4, null, 1, 'choice', 'Wati punya uang Rp 8.000.
Wati membeli pensil seharga Rp 5.000.
Sisa uang Wati ...', '["Rp 2.000", "Rp 5.000", "Rp 3.000"]'::jsonb, 'Rp 3.000', 'Uang dikurangi harga barang.', '8 − 5 = 3, jadi Rp 3.000.', 'cerita', 2),
  ('boss', null, 4, null, 1, 'choice', 'Umur Fajar 6 tahun. Siti lebih muda 4 tahun dari Fajar.
Umur Siti ... tahun.', '["2", "0", "1"]'::jsonb, '2', 'Lebih muda berarti umurnya dikurangi.', '6 − 4 = 2.', 'cerita', 3),
  ('boss', null, 4, null, 1, 'choice', 'Ada 8 bunga di rak. Rina mengambil 2 bunga.
Lalu ditambah 1 bunga lagi.
Sekarang ada ... bunga di rak.', '["7", "6", "5"]'::jsonb, '7', 'Kurangi dulu, lalu tambah.', '8 − 2 = 6; 6 + 1 = 7.', 'cerita', 4),
  ('boss', null, 4, null, 1, 'choice', 'Doni punya uang Rp 6.000.
Doni membeli permen seharga Rp 3.000.
Sisa uang Doni ...', '["Rp 1.000", "Rp 3.000", "Rp 2.000"]'::jsonb, 'Rp 3.000', 'Uang dikurangi harga barang.', '6 − 3 = 3, jadi Rp 3.000.', 'cerita', 5),
  ('boss', null, 4, null, 1, 'choice', 'Doni punya 13 topi. Wati punya 7 topi.
Doni lebih banyak ... topi dari Wati.', '["8", "7", "6"]'::jsonb, '6', 'Kurangkan: banyak − sedikit.', '13 − 7 = 6.', 'cerita', 6),
  ('boss', null, 4, null, 1, 'choice', 'Umur Citra 7 tahun. Nia lebih muda 1 tahun dari Citra.
Umur Nia ... tahun.', '["4", "6", "5"]'::jsonb, '6', 'Lebih muda berarti umurnya dikurangi.', '7 − 1 = 6.', 'cerita', 7),
  ('boss', null, 4, null, 1, 'choice', 'Doni punya 11 permen. 5 permen hilang.
Sekarang Doni punya ... permen.', '["5", "6", "8"]'::jsonb, '6', 'Diambil atau hilang berarti dikurangi.', '11 − 5 = 6.', 'cerita', 8),
  ('boss', null, 4, null, 1, 'choice', 'Ada 7 kursi. 6 kursi sudah diduduki.
Sisa kursi kosong ... buah.', '["0", "1", "2"]'::jsonb, '1', 'Kursi kosong = semua − yang diduduki.', '7 − 6 = 1.', 'cerita', 9),
  ('boss', null, 4, null, 1, 'choice', 'Bayu punya uang Rp 9.000.
Bayu membeli kue seharga Rp 4.000.
Sisa uang Bayu ...', '["Rp 7.000", "Rp 4.000", "Rp 5.000"]'::jsonb, 'Rp 5.000', 'Uang dikurangi harga barang.', '9 − 4 = 5, jadi Rp 5.000.', 'cerita', 10),
  ('boss', null, 4, null, 1, 'choice', 'Joko punya 6 topi. Tono punya 5 topi.
Jika digabung, ada ... topi.', '["11", "10", "13"]'::jsonb, '11', 'Digabung berarti ditambah.', '6 + 5 = 11.', 'cerita', 11),
  ('boss', null, 4, null, 1, 'choice', 'Rina punya:
🍬 🍬 🍬 🍬 🍬 🍬
Ia diberi lagi:
🍬
Sekarang ada ... permen.', '["7", "5", "9"]'::jsonb, '7', 'Hitung semuanya.', '6 + 1 = 7.', 'cerita', 12),
  ('boss', null, 4, null, 1, 'choice', 'Dina punya:
🌸 🌸 🌸 🌸
Ia diberi lagi:
🌸
Sekarang ada ... bunga.', '["7", "3", "5"]'::jsonb, '5', 'Hitung semuanya.', '4 + 1 = 5.', 'cerita', 13),
  ('boss', null, 4, null, 1, 'choice', 'Putri punya:
⭐ ⭐ ⭐ ⭐ ⭐ ⭐
5 stiker dimakan atau diberikan.
Sisanya ada ... stiker.', '["0", "3", "1"]'::jsonb, '1', 'Kurangi dari banyaknya semula.', '6 − 5 = 1.', 'cerita', 14),
  ('boss', null, 4, null, 1, 'choice', 'Pagi hari Siti punya 8 permen.
Siang hari dapat 7 permen.
Sore hari dapat 4 permen.
Semuanya ada ... permen.', '["19", "18", "20"]'::jsonb, '19', 'Tambahkan dua dulu, lalu tambah lagi.', '8 + 7 = 15; 15 + 4 = 19.', 'cerita', 15),
  ('boss', null, 4, null, 1, 'choice', 'Doni punya uang Rp 6.000.
Doni membeli pensil seharga Rp 2.000.
Sisa uang Doni ...', '["Rp 6.000", "Rp 4.000", "Rp 3.000"]'::jsonb, 'Rp 4.000', 'Uang dikurangi harga barang.', '6 − 2 = 4, jadi Rp 4.000.', 'cerita', 16),
  ('boss', null, 4, null, 1, 'choice', 'Ada 11 kursi. 6 kursi sudah diduduki.
Sisa kursi kosong ... buah.', '["4", "7", "5"]'::jsonb, '5', 'Kursi kosong = semua − yang diduduki.', '11 − 6 = 5.', 'cerita', 17),
  ('boss', null, 4, null, 1, 'choice', 'Umur Putri 7 tahun. Eko lebih muda 4 tahun dari Putri.
Umur Eko ... tahun.', '["3", "1", "5"]'::jsonb, '3', 'Lebih muda berarti umurnya dikurangi.', '7 − 4 = 3.', 'cerita', 18),
  ('boss', null, 4, null, 1, 'choice', 'Lina punya 6 jeruk. Setelah diberi Ibu, jeruk Lina jadi 11.
Ibu memberi ... jeruk.', '["6", "3", "5"]'::jsonb, '5', '11 − 6.', '6 + 5 = 11.', 'cerita', 19),
  ('boss', null, 4, null, 1, 'choice', 'Fajar punya 2 buku. Fajar ingin punya 6 buku.
Fajar perlu ... buku lagi.', '["4", "2", "5"]'::jsonb, '4', 'Berapa lagi dari 2 agar menjadi 6?', '2 + 4 = 6.', 'cerita', 20),
  ('boss', null, 4, null, 1, 'choice', 'Buku tulis harganya Rp 2.000.
Kue harganya Rp 3.000.
Jumlah harganya ...', '["Rp 6.000", "Rp 5.000", "Rp 3.000"]'::jsonb, 'Rp 5.000', 'Tambahkan kedua harga.', '2 + 3 = 5, jadi Rp 5.000.', 'cerita', 21),
  ('boss', null, 4, null, 1, 'choice', 'Umur Putri 5 tahun. Agus lebih muda 1 tahun dari Putri.
Umur Agus ... tahun.', '["5", "6", "4"]'::jsonb, '4', 'Lebih muda berarti umurnya dikurangi.', '5 − 1 = 4.', 'cerita', 22),
  ('boss', null, 4, null, 1, 'choice', 'Pagi hari Andi punya 7 apel.
Siang hari dapat 2 apel.
Sore hari dapat 7 apel.
Semuanya ada ... apel.', '["17", "16", "15"]'::jsonb, '16', 'Tambahkan dua dulu, lalu tambah lagi.', '7 + 2 = 9; 9 + 7 = 16.', 'cerita', 23),
  ('boss', null, 4, null, 1, 'choice', 'Umur Maya 7 tahun. Bayu lebih muda 1 tahun dari Maya.
Umur Bayu ... tahun.', '["7", "4", "6"]'::jsonb, '6', 'Lebih muda berarti umurnya dikurangi.', '7 − 1 = 6.', 'cerita', 24)
on conflict do nothing;

-- ===== Tantangan harian (kelas 1) =====
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('daily', null, null, 'cepat', 1, 'choice', '8 + 8 = ...', '["18", "17", "16"]'::jsonb, '16', null, '8 + 8 = 16.', 'hitung', 1),
  ('daily', null, null, 'cepat', 1, 'choice', '5 + ... = 10', '["4", "5", "7"]'::jsonb, '5', null, '5 + 5 = 10.', 'hitung', 2),
  ('daily', null, null, 'cepat', 1, 'choice', '3 + 3 = ...', '["4", "6", "7"]'::jsonb, '6', null, '3 + 3 = 6.', 'hitung', 3),
  ('daily', null, null, 'cepat', 1, 'choice', '9 + ... = 10', '["2", "1", "3"]'::jsonb, '1', null, '9 + 1 = 10.', 'hitung', 4),
  ('daily', null, null, 'cepat', 1, 'input', '7 + 7 = ...', null, '14', null, '7 + 7 = 14.', 'hitung', 5),
  ('daily', null, null, 'cepat', 1, 'choice', '1 + 1 = ...', '["2", "4", "3"]'::jsonb, '2', null, '1 + 1 = 2.', 'hitung', 6),
  ('daily', null, null, 'cepat', 1, 'input', '2 + 2 = ...', null, '4', null, '2 + 2 = 4.', 'hitung', 7),
  ('daily', null, null, 'cepat', 1, 'input', '9 − 3 = ...', null, '6', null, '9 − 3 = 6.', 'hitung', 8),
  ('daily', null, null, 'cepat', 1, 'input', '2 + ... = 10', null, '8', null, '2 + 8 = 10.', 'hitung', 9),
  ('daily', null, null, 'cepat', 1, 'choice', '6 − 2 = ...', '["4", "3", "5"]'::jsonb, '4', null, '6 − 2 = 4.', 'hitung', 10),
  ('daily', null, null, 'cepat', 1, 'choice', '1 + 6 = ...', '["8", "5", "7"]'::jsonb, '7', null, '1 + 6 = 7.', 'hitung', 11),
  ('daily', null, null, 'cepat', 1, 'input', '5 + 3 = ...', null, '8', null, '5 + 3 = 8.', 'hitung', 12),
  ('daily', null, null, 'cepat', 1, 'input', '10 + 4 = ...', null, '14', null, '10 + 4 = 14.', 'hitung', 13),
  ('daily', null, null, 'cepat', 1, 'choice', '2 + 1 = ...', '["5", "3", "2"]'::jsonb, '3', null, '2 + 1 = 3.', 'hitung', 14),
  ('daily', null, null, 'cepat', 1, 'choice', '4 + 10 = ...', '["12", "15", "14"]'::jsonb, '14', null, '4 + 10 = 14.', 'hitung', 15),
  ('daily', null, null, 'cepat', 1, 'input', '7 + 1 = ...', null, '8', null, '7 + 1 = 8.', 'hitung', 16),
  ('daily', null, null, 'cepat', 1, 'choice', '10 + 10 = ...', '["19", "18", "20"]'::jsonb, '20', null, '10 + 10 = 20.', 'hitung', 17),
  ('daily', null, null, 'cepat', 1, 'choice', '8 + 11 = ...', '["19", "20", "18"]'::jsonb, '19', null, '8 + 11 = 19.', 'hitung', 18),
  ('daily', null, null, 'cepat', 1, 'input', '15 − 7 = ...', null, '8', null, '15 − 7 = 8.', 'hitung', 19),
  ('daily', null, null, 'cepat', 1, 'choice', '3 + 2 = ...', '["4", "5", "6"]'::jsonb, '5', null, '3 + 2 = 5.', 'hitung', 20),
  ('daily', null, null, 'cepat', 1, 'choice', '3 + 9 = ...', '["13", "12", "11"]'::jsonb, '12', null, '3 + 9 = 12.', 'hitung', 21),
  ('daily', null, null, 'cepat', 1, 'choice', '1 + ... = 10', '["8", "9", "7"]'::jsonb, '9', null, '1 + 9 = 10.', 'hitung', 22),
  ('daily', null, null, 'cepat', 1, 'choice', '1 + 9 = ...', '["9", "10", "8"]'::jsonb, '10', null, '1 + 9 = 10.', 'hitung', 23),
  ('daily', null, null, 'cepat', 1, 'choice', '10 − 9 = ...', '["3", "1", "0"]'::jsonb, '1', null, '10 − 9 = 1.', 'hitung', 24),
  ('daily', null, null, 'cepat', 1, 'choice', '8 − 3 = ...', '["4", "5", "7"]'::jsonb, '5', null, '8 − 3 = 5.', 'hitung', 25),
  ('daily', null, null, 'cepat', 1, 'choice', '6 + 4 = ...', '["8", "9", "10"]'::jsonb, '10', null, '6 + 4 = 10.', 'hitung', 26),
  ('daily', null, null, 'cepat', 1, 'choice', '1 + 7 = ...', '["8", "6", "7"]'::jsonb, '8', null, '1 + 7 = 8.', 'hitung', 27),
  ('daily', null, null, 'cepat', 1, 'choice', '7 + 3 = ...', '["8", "10", "9"]'::jsonb, '10', null, '7 + 3 = 10.', 'hitung', 28),
  ('daily', null, null, 'cepat', 1, 'choice', '5 − 4 = ...', '["2", "3", "1"]'::jsonb, '1', null, '5 − 4 = 1.', 'hitung', 29),
  ('daily', null, null, 'cepat', 1, 'choice', '12 − 9 = ...', '["3", "5", "1"]'::jsonb, '3', null, '12 − 9 = 3.', 'hitung', 30),
  ('daily', null, null, 'cepat', 1, 'input', '6 + 2 = ...', null, '8', null, '6 + 2 = 8.', 'hitung', 31),
  ('daily', null, null, 'cepat', 1, 'choice', '4 + ... = 10', '["5", "6", "7"]'::jsonb, '6', null, '4 + 6 = 10.', 'hitung', 32),
  ('daily', null, null, 'cepat', 1, 'choice', '13 − 8 = ...', '["5", "3", "6"]'::jsonb, '5', null, '13 − 8 = 5.', 'hitung', 33),
  ('daily', null, null, 'cepat', 1, 'choice', '6 − 1 = ...', '["3", "5", "7"]'::jsonb, '5', null, '6 − 1 = 5.', 'hitung', 34),
  ('daily', null, null, 'cepat', 1, 'choice', '18 − 11 = ...', '["7", "6", "9"]'::jsonb, '7', null, '18 − 11 = 7.', 'hitung', 35),
  ('daily', null, null, 'cepat', 1, 'choice', '10 − 5 = ...', '["6", "5", "4"]'::jsonb, '5', null, '10 − 5 = 5.', 'hitung', 36),
  ('daily', null, null, 'cepat', 1, 'choice', '11 + 8 = ...', '["18", "19", "20"]'::jsonb, '19', null, '11 + 8 = 19.', 'hitung', 37),
  ('daily', null, null, 'cepat', 1, 'choice', '9 + 2 = ...', '["13", "12", "11"]'::jsonb, '11', null, '9 + 2 = 11.', 'hitung', 38),
  ('daily', null, null, 'cepat', 1, 'input', '6 + ... = 10', null, '4', null, '6 + 4 = 10.', 'hitung', 39),
  ('daily', null, null, 'cepat', 1, 'choice', '6 + 6 = ...', '["10", "13", "12"]'::jsonb, '12', null, '6 + 6 = 12.', 'hitung', 40)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('daily', null, null, 'logika', 1, 'choice', 'Aku angka sebelum 19. Aku adalah ...', '["18", "20", "19"]'::jsonb, '18', '19 − 1.', '18.', 'logika', 1),
  ('daily', null, null, 'logika', 1, 'choice', '🍃 Daun termasuk ...', '["kendaraan", "pakaian", "tumbuhan"]'::jsonb, 'tumbuhan', 'Pikirkan kelompok yang cocok.', 'Daun termasuk tumbuhan.', 'logika', 2),
  ('daily', null, null, 'logika', 1, 'choice', 'Aku angka sebelum 18. Aku adalah ...', '["18", "16", "17"]'::jsonb, '17', '18 − 1.', '17.', 'logika', 3),
  ('daily', null, null, 'logika', 1, 'choice', 'Isi yang kosong:
🍓 ⭐ 🍓 ⭐ ❓ ⭐', '["🍓", "🍎", "⭐"]'::jsonb, '🍓', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🍓.', 'logika', 4),
  ('daily', null, null, 'logika', 1, 'choice', 'Lanjutkan pola:
🌸 ❤️ 🟢 🌸 ❤️ 🟢 ❓', '["🟢", "🌸", "🍎"]'::jsonb, '🌸', 'Lihat gambar yang berulang.', 'Berikutnya adalah 🌸.', 'logika', 5),
  ('daily', null, null, 'logika', 1, 'choice', 'Citra lebih tinggi dari Doni.
Doni lebih tinggi dari Sari.
Siapa yang paling pendek?', '["Citra", "Sari", "Doni"]'::jsonb, 'Sari', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Sari.', 'logika', 6),
  ('daily', null, null, 'logika', 1, 'choice', 'Isi yang kosong:
🔴 🐱 ⭐ 🔴 🐱 ❓ 🔴', '["⭐", "🔴", "🐱"]'::jsonb, '⭐', 'Lihat gambar yang berulang.', 'Yang hilang adalah ⭐.', 'logika', 7),
  ('daily', null, null, 'logika', 1, 'choice', 'Mana yang termasuk tumbuhan?', '["🍄 jamur", "🐱 kucing", "🍎 apel"]'::jsonb, '🍄 jamur', 'Pikirkan benda-benda yang termasuk tumbuhan.', 'Jamur termasuk tumbuhan.', 'logika', 8),
  ('daily', null, null, 'logika', 1, 'choice', 'Sari masuk garis finis sebelum Andi.
Andi masuk garis finis sebelum Dina.
Siapa yang masuk finis paling akhir?', '["Sari", "Andi", "Dina"]'::jsonb, 'Dina', 'Yang masuk paling awal menjadi juara.', 'Urutannya Sari, Andi, Dina.', 'logika', 9),
  ('daily', null, null, 'logika', 1, 'choice', 'Jika aku ditambah 1, hasilnya 6. Aku adalah ...', '["4", "5", "6"]'::jsonb, '5', '6 − 1.', '5 + 1 = 6.', 'logika', 10),
  ('daily', null, null, 'logika', 1, 'choice', 'Mana yang berbeda?
🍄 🍄 🍄 👕', '["🍄", "👕", "🍊"]'::jsonb, '👕', 'Cari gambar yang tidak sama dengan yang lain.', '👕 berbeda dari yang lain.', 'logika', 11),
  ('daily', null, null, 'logika', 1, 'choice', 'Aku lebih besar dari 7 dan lebih kecil dari 9. Aku adalah ...', '["6", "10", "8"]'::jsonb, '8', 'Cari angka di tengah.', '8.', 'logika', 12),
  ('daily', null, null, 'logika', 1, 'choice', 'Isi yang kosong:
🔴 ⭐ 🔴 ⭐ ❓ ⭐', '["🍎", "🔴", "⭐"]'::jsonb, '🔴', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🔴.', 'logika', 13),
  ('daily', null, null, 'logika', 1, 'choice', 'Jika aku dikurangi 8, hasilnya 9. Aku adalah ...', '["16", "17", "19"]'::jsonb, '17', '9 + 8.', '17 − 8 = 9.', 'logika', 14),
  ('daily', null, null, 'logika', 1, 'choice', 'Isi yang kosong:
⭐ 🔵 🐱 ⭐ ❓ 🐱 ⭐', '["⭐", "🐱", "🔵"]'::jsonb, '🔵', 'Lihat gambar yang berulang.', 'Yang hilang adalah 🔵.', 'logika', 15),
  ('daily', null, null, 'logika', 1, 'choice', 'Aku angka sebelum 10. Aku adalah ...', '["10", "7", "9"]'::jsonb, '9', '10 − 1.', '9.', 'logika', 16),
  ('daily', null, null, 'logika', 1, 'choice', 'Aku lebih besar dari 14 dan lebih kecil dari 16. Aku adalah ...', '["17", "15", "14"]'::jsonb, '15', 'Cari angka di tengah.', '15.', 'logika', 17),
  ('daily', null, null, 'logika', 1, 'choice', 'Wati masuk garis finis sebelum Budi.
Budi masuk garis finis sebelum Rina.
Siapa yang menjadi juara 1?', '["Rina", "Budi", "Wati"]'::jsonb, 'Wati', 'Yang masuk paling awal menjadi juara.', 'Urutannya Wati, Budi, Rina.', 'logika', 18),
  ('daily', null, null, 'logika', 1, 'choice', 'Citra lebih tinggi dari Nia.
Nia lebih tinggi dari Andi.
Siapa yang paling tinggi?', '["Citra", "Andi", "Nia"]'::jsonb, 'Citra', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Citra.', 'logika', 19),
  ('daily', null, null, 'logika', 1, 'choice', 'Jika aku ditambah 5, hasilnya 13. Aku adalah ...', '["7", "8", "10"]'::jsonb, '8', '13 − 5.', '8 + 5 = 13.', 'logika', 20),
  ('daily', null, null, 'logika', 1, 'choice', 'Mana yang termasuk kendaraan?', '["🚲 sepeda", "🍎 apel", "🐰 kelinci"]'::jsonb, '🚲 sepeda', 'Pikirkan benda-benda yang termasuk kendaraan.', 'Sepeda termasuk kendaraan.', 'logika', 21),
  ('daily', null, null, 'logika', 1, 'choice', 'Aku angka setelah 3. Aku adalah ...', '["4", "2", "5"]'::jsonb, '4', '3 + 1.', '4.', 'logika', 22),
  ('daily', null, null, 'logika', 1, 'choice', 'Joko lebih tinggi dari Fajar.
Fajar lebih tinggi dari Citra.
Siapa yang paling tinggi?', '["Fajar", "Citra", "Joko"]'::jsonb, 'Joko', 'Gambarkan urutannya di kepalamu.', 'Jawabannya Joko.', 'logika', 23),
  ('daily', null, null, 'logika', 1, 'choice', 'Jika aku ditambah 6, hasilnya 12. Aku adalah ...', '["6", "5", "8"]'::jsonb, '6', '12 − 6.', '6 + 6 = 12.', 'logika', 24)
on conflict do nothing;
insert into public.questions (kind, mission_id, region_id, category, grade, qtype, prompt, options, answer, hint, explanation, topic, sort_order) values
  ('daily', null, null, 'cerita', 1, 'choice', 'Di meja ada 17 balon. 13 balon jatuh.
Sisa balon di meja ... buah.', '["5", "2", "4"]'::jsonb, '4', 'Diambil atau hilang berarti dikurangi.', '17 − 13 = 4.', 'cerita', 1),
  ('daily', null, null, 'cerita', 1, 'choice', 'Budi punya uang Rp 6.000.
Budi membeli penghapus seharga Rp 5.000.
Sisa uang Budi ...', '["Rp 2.000", "Rp 3.000", "Rp 1.000"]'::jsonb, 'Rp 1.000', 'Uang dikurangi harga barang.', '6 − 5 = 1, jadi Rp 1.000.', 'cerita', 2),
  ('daily', null, null, 'cerita', 1, 'choice', 'Lina punya 13 permen. Nia punya 8 permen.
Lina lebih banyak ... permen dari Nia.', '["4", "3", "5"]'::jsonb, '5', 'Kurangkan: banyak − sedikit.', '13 − 8 = 5.', 'cerita', 3),
  ('daily', null, null, 'cerita', 1, 'choice', 'Mana uang yang lebih banyak?', '["Sama banyak", "Rp 1.000", "Rp 8.000"]'::jsonb, 'Rp 8.000', 'Bandingkan angkanya.', 'Rp 8.000 lebih banyak.', 'cerita', 4),
  ('daily', null, null, 'cerita', 1, 'choice', 'Fajar punya 9 buku. Rina punya 2 buku.
Fajar lebih banyak ... buku dari Rina.', '["9", "7", "6"]'::jsonb, '7', 'Kurangkan: banyak − sedikit.', '9 − 2 = 7.', 'cerita', 5),
  ('daily', null, null, 'cerita', 1, 'choice', 'Umur Tono 8 tahun. Rina lebih muda 1 tahun dari Tono.
Umur Rina ... tahun.', '["5", "6", "7"]'::jsonb, '7', 'Lebih muda berarti umurnya dikurangi.', '8 − 1 = 7.', 'cerita', 6),
  ('daily', null, null, 'cerita', 1, 'choice', 'Penghapus harganya Rp 6.000.
Es krim harganya Rp 1.000.
Jumlah harganya ...', '["Rp 7.000", "Rp 9.000", "Rp 6.000"]'::jsonb, 'Rp 7.000', 'Tambahkan kedua harga.', '6 + 1 = 7, jadi Rp 7.000.', 'cerita', 7),
  ('daily', null, null, 'cerita', 1, 'choice', 'Umur Rina 5 tahun. Sari lebih muda 2 tahun dari Rina.
Umur Sari ... tahun.', '["4", "2", "3"]'::jsonb, '3', 'Lebih muda berarti umurnya dikurangi.', '5 − 2 = 3.', 'cerita', 8),
  ('daily', null, null, 'cerita', 1, 'choice', 'Bayu punya 6 apel. 4 apel hilang.
Sekarang Bayu punya ... apel.', '["2", "0", "3"]'::jsonb, '2', 'Diambil atau hilang berarti dikurangi.', '6 − 4 = 2.', 'cerita', 9),
  ('daily', null, null, 'cerita', 1, 'choice', 'Raka punya 9 permen. Lina punya 6 permen.
Raka lebih banyak ... permen dari Lina.', '["2", "5", "3"]'::jsonb, '3', 'Kurangkan: banyak − sedikit.', '9 − 6 = 3.', 'cerita', 10),
  ('daily', null, null, 'cerita', 1, 'choice', 'Dina punya:
🧢 🧢 🧢 🧢
Ia diberi lagi:
🧢 🧢 🧢
Sekarang ada ... topi.', '["8", "9", "7"]'::jsonb, '7', 'Hitung semuanya.', '4 + 3 = 7.', 'cerita', 11),
  ('daily', null, null, 'cerita', 1, 'choice', 'Di taman ada:
⭐
🐰 🐰
Berapa banyak semuanya?', '["3", "5", "2"]'::jsonb, '3', 'Hitung semua gambar.', '1 + 2 = 3.', 'cerita', 12),
  ('daily', null, null, 'cerita', 1, 'choice', 'Siti punya uang Rp 10.000.
Siti membeli permen seharga Rp 5.000.
Sisa uang Siti ...', '["Rp 6.000", "Rp 3.000", "Rp 5.000"]'::jsonb, 'Rp 5.000', 'Uang dikurangi harga barang.', '10 − 5 = 5, jadi Rp 5.000.', 'cerita', 13),
  ('daily', null, null, 'cerita', 1, 'choice', 'Joko punya 7 buku. Citra punya 13 buku.
Jika digabung, ada ... buku.', '["20", "19", "18"]'::jsonb, '20', 'Digabung berarti ditambah.', '7 + 13 = 20.', 'cerita', 14),
  ('daily', null, null, 'cerita', 1, 'choice', 'Wati punya:
✏️ ✏️ ✏️ ✏️ ✏️ ✏️
Ia diberi lagi:
✏️ ✏️ ✏️ ✏️
Sekarang ada ... pensil.', '["9", "8", "10"]'::jsonb, '10', 'Hitung semuanya.', '6 + 4 = 10.', 'cerita', 15),
  ('daily', null, null, 'cerita', 1, 'choice', 'Agus punya 2 jeruk. Maya punya 7 jeruk.
Siapa yang punya jeruk lebih banyak?', '["Maya", "Sama banyak", "Agus"]'::jsonb, 'Maya', 'Bandingkan kedua banyaknya.', '2 dan 7.', 'cerita', 16),
  ('daily', null, null, 'cerita', 1, 'choice', 'Citra punya 6 apel. Siti punya 4 apel.
Jika digabung, ada ... apel.', '["10", "12", "8"]'::jsonb, '10', 'Digabung berarti ditambah.', '6 + 4 = 10.', 'cerita', 17),
  ('daily', null, null, 'cerita', 1, 'choice', 'Di taman ada:
🎈 🎈
🦆 🦆 🦆
Berapa banyak semuanya?', '["4", "6", "5"]'::jsonb, '5', 'Hitung semua gambar.', '2 + 3 = 5.', 'cerita', 18),
  ('daily', null, null, 'cerita', 1, 'choice', 'Nia punya 6 pensil dan Putri punya 1 pensil.
Berapa pensil mereka berdua?', '["7", "6", "8"]'::jsonb, '7', 'Digabung berarti ditambah.', '6 + 1 = 7.', 'cerita', 19),
  ('daily', null, null, 'cerita', 1, 'choice', 'Dina punya 10 topi. Siti punya 7 topi.
Dina lebih banyak ... topi dari Siti.', '["5", "3", "1"]'::jsonb, '3', 'Kurangkan: banyak − sedikit.', '10 − 7 = 3.', 'cerita', 20),
  ('daily', null, null, 'cerita', 1, 'choice', 'Umur Fajar 7 tahun. Tono lebih muda 4 tahun dari Fajar.
Umur Tono ... tahun.', '["5", "4", "3"]'::jsonb, '3', 'Lebih muda berarti umurnya dikurangi.', '7 − 4 = 3.', 'cerita', 21),
  ('daily', null, null, 'cerita', 1, 'choice', 'Budi punya 10 kue. Agus punya 8 kue.
Budi lebih banyak ... kue dari Agus.', '["4", "3", "2"]'::jsonb, '2', 'Kurangkan: banyak − sedikit.', '10 − 8 = 2.', 'cerita', 22),
  ('daily', null, null, 'cerita', 1, 'choice', 'Fajar punya 7 jeruk. Putri memberi 2 jeruk lagi.
Sekarang Fajar punya ... jeruk.', '["9", "11", "7"]'::jsonb, '9', 'Digabung berarti ditambah.', '7 + 2 = 9.', 'cerita', 23),
  ('daily', null, null, 'cerita', 1, 'choice', 'Ada 12 kursi. 2 kursi sudah diduduki.
Sisa kursi kosong ... buah.', '["10", "11", "12"]'::jsonb, '10', 'Kursi kosong = semua − yang diduduki.', '12 − 2 = 10.', 'cerita', 24)
on conflict do nothing;

-- Selesai.
