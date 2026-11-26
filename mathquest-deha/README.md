# MathQuest Deha — Kelas 1 SD

Game petualangan matematika untuk siswa kelas 1 SD SalamDeha: perkenalan matematika, logika, penalaran, dan soal cerita.

- 4 wilayah × 10 misi, Boss Battle tiap wilayah, misi harian (3 tantangan)
- Poin, XP, level, koin, bintang, 14 badge, peringkat (harian/mingguan/bulanan/kelas), toko avatar, profil
- Dasbor guru: siswa, koreksi poin, bank soal, atur poin misi, soal sering salah, kode kelas, laporan CSV

## Dua versi

| | **Lokal** (tanpa server) | **Server** (Neon + Render) |
|---|---|---|
| Cara pakai | buka satu berkas `local/MathQuest-Deha-Lokal.html` | ikuti Langkah A–D di bawah |
| Data tersimpan | di browser perangkat itu saja | di database, bisa dari perangkat mana pun |
| Dasbor guru, kode kelas | tidak ada | ada |
| Peringkat | antar pemain di perangkat yang sama | seluruh kelas |
| Cocok untuk | belajar di rumah / satu HP atau laptop bersama | satu kelas dengan guru yang memantau |

### Versi lokal: cara pakai

1. Salin `MathQuest-Deha-Lokal.html` ke komputer/laptop, lalu **klik dua kali** (terbuka di Chrome/Edge/Firefox). Tidak perlu internet (hanya font yang butuh internet; tanpa itu tampilan memakai font biasa).
2. Pilih **Daftar pemain baru**, isi nama, nama pengguna, dan sandi (min. 6). Satu perangkat bisa punya banyak pemain (kakak, adik, teman).
3. Berikutnya cukup **Masuk**.
4. **Simpan cadangan** (di halaman masuk atau tab Profil) sesekali. Data hanya ada di browser: bila riwayat/data situs dihapus atau browser diganti, data hilang kecuali ada cadangan. **Pulihkan dari cadangan** di halaman masuk juga cara memindahkan progres ke perangkat lain.
5. Untuk dibuka di HP, taruh berkas itu di hosting statis mana pun (mis. unggah ke Netlify Drop) lalu buka alamatnya. Tetap tanpa database: data tiap HP berdiri sendiri.

Batasan versi lokal: sandi hanya memisahkan pemain di satu perangkat dan bukan pengaman; siapa pun yang menguasai perangkat dan paham cara membuka alat pengembang browser bisa melihat kunci jawaban atau mengubah data. Aturan permainan sama dengan versi server (poin tidak berkurang saat salah, tanpa poin ganda, ledger transaksi).

Membuat ulang berkas lokal setelah mengubah kode atau soal: `sh tools/export_local.sh` (butuh `psql` ke database yang sudah diisi 01–03), lalu `python3 tools/build_local.py`.

---

# Versi server

Tanpa Supabase. Yang dipakai: **database Postgres** (gratis di Neon) dan **server Node kecil** (gratis di Render) yang juga menyajikan aplikasi web. Satu alamat untuk semuanya.

```
mathquest-deha/
  database/   00_auth.sql, 01_schema.sql, 02_seed_static.sql, 03_seed_content.sql
  server/     server.js, db.js, package.json
  web/        aplikasi (HTML/CSS/JS)
  local/      versi lokal tanpa server (MathQuest-Deha-Lokal.html)
  tools/      pembuat bank soal
```

## Langkah A — Database (Neon)

1. Daftar di <https://neon.tech>, buat proyek (pilih region Singapore).
2. Di dashboard Neon, salin **Connection string** (bentuknya `postgresql://...neon.tech/neondb?sslmode=require`). Simpan, dipakai di Langkah B.
3. Buka **SQL Editor**. Jalankan satu per satu, berurutan, masing-masing di tab baru (salin seluruh isi berkas, tempel, klik Run):
   1. `database/00_auth.sql`
   2. `database/01_schema.sql`
   3. `database/02_seed_static.sql`
   4. `database/03_seed_content.sql`

   Kalau ada pesan galat, jangan lanjut; kirim pesannya ke saya.

## Langkah B — Server (Render)

1. Unggah folder `mathquest-deha` ke repositori GitHub (private tidak apa-apa).
2. Di <https://render.com> pilih **New → Web Service**, hubungkan repositori itu, lalu isi:
   - **Root Directory**: `server`
   - **Build Command**: `npm install`
   - **Start Command**: `node server.js`
3. Di **Environment** tambahkan dua variabel:
   - `DATABASE_URL` = connection string dari Neon
   - `JWT_SECRET` = teks acak panjang (minimal 24 karakter, mis. ketik asal 40 huruf/angka). Jangan dibagikan.
4. Klik Deploy. Setelah hijau, buka alamat `https://nama-anda.onrender.com`. Itu alamat yang dibagikan ke guru dan siswa.

Catatan: paket gratis Render "tidur" bila 15 menit tidak dipakai, jadi pembukaan pertama bisa menunggu sekitar 30–60 detik.

## Langkah C — Mencoba di komputer sendiri (opsional)

Butuh Node 18+.

```
cd server
npm install
DATABASE_URL="postgresql://..." JWT_SECRET="teks-acak-panjang-minimal-24-karakter" node server.js
```
Buka <http://localhost:8787>.

## Langkah D — Masuk

1. **Guru**: tab **Daftar guru** → isi nama, email, sandi (min. 6), kode guru `GURU-DEHA-2026`. Segera ganti kode itu di Dasbor Guru → Kelas.
2. Guru membuat kelas dan mendapat **kode kelas**.
3. **Siswa**: tab **Daftar siswa** → nama, nama pengguna (huruf kecil/angka), sandi, kode kelas. Berikutnya cukup **Masuk** dengan nama pengguna dan sandi.

## Aturan sistem

- Poin tidak berkurang saat salah. Jawaban dinilai di database; soal yang dikirim ke siswa tidak berisi kunci.
- Poin/XP/koin/badge hanya berubah lewat fungsi database dan tercatat di `point_ledger` (hanya bisa ditambah, kunci unik, tidak ada poin ganda). Siswa tidak bisa mengubah total poin.
- Bintang: ≥90% = 3, ≥70% = 2, ≥50% = 1. Boss lulus ≥60% dalam 600 detik. Angka-angka ini ada di tabel `game_rules`.
- Kata sandi disimpan sebagai hash scrypt. Sesi berlaku 7 hari. Percobaan masuk dibatasi 10 kali per 10 menit.

## Catatan keputusan

- Cakupan kelas 1 saja. Generator kelas 2–6 disimpan di `tools/arsip_kelas2-6/`.
- XP hanya dari penyelesaian misi, wilayah, Boss, dan harian.
- Badge Fraction Hero/Geometry Explorer diganti Story Hero/Pattern Finder karena materinya belum ada di kelas 1.
- Boss yang diulang masih memberi poin untuk soal baru yang dijawab benar, dibatasi bank 24 soal.
- Tidak ada fitur lupa sandi. Guru belum bisa mereset sandi siswa; siswa yang lupa perlu mendaftar ulang dengan nama pengguna baru.

## Membuat ulang soal

`python3 tools/gen_seed.py` menghasilkan ulang `database/03_seed_content.sql` (jawaban dihitung lalu diperiksa ulang oleh kode). Guru juga bisa menambah/mengubah soal di dasbor.

## Pengujian

Diuji end-to-end di Chromium terhadap Postgres 16 lokal memakai server dan klien yang sama dengan yang dikirim (25 pemeriksaan alur, tanpa galat konsol), ditambah uji serangan ke API: token palsu, siswa mengubah poin atau menulis ledger, membaca kunci jawaban, memanggil fungsi guru, dan injeksi SQL, semuanya ditolak.
Versi lokal diuji terpisah di Chromium dari `file://`: alur penuh 40 misi + 4 Boss + harian menghasilkan 3.230 XP, 525 koin, ledger sama dengan total profil, plus uji simpan/muat ulang/cadangan/pulihkan.
**Belum teruji (versi server):** penghubung `server/db.js` (paket `pg`) ke Neon dan penerapan di Render, karena lingkungan pengujian tidak punya akses internet. Pada pengujian, perintah SQL yang sama dijalankan lewat `psql`. Lakukan satu uji coba setelah deploy: daftar guru → buat kelas → daftar siswa → selesaikan satu misi.
