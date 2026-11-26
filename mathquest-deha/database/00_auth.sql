-- =====================================================================
--  MATHQUEST DEHA — Penyedia akun sendiri (pengganti Supabase Auth)
--  Jalankan PERTAMA, sebelum 01_schema.sql (boleh diulang, aman).
--  Membuat peran anon/authenticated, tabel akun, dan fungsi auth.uid()
--  yang dipakai seluruh aturan keamanan (RLS) di 01_schema.sql.
-- =====================================================================
do $$ begin create role anon nologin;          exception when duplicate_object then null; end $$;
do $$ begin create role authenticated nologin; exception when duplicate_object then null; end $$;
do $$ begin create role service_role nologin;  exception when duplicate_object then null; end $$;
-- Agar pemilik database (yang dipakai server) boleh beralih ke peran di atas.
grant anon to current_user;
grant authenticated to current_user;

create schema if not exists auth;

create table if not exists auth.users (
  id uuid primary key default gen_random_uuid(),
  email text not null unique,
  raw_user_meta_data jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

-- Kata sandi disimpan sebagai hash (scrypt) oleh server; tidak pernah bisa dibaca peran anon/authenticated.
create table if not exists auth.credentials (
  user_id uuid primary key references auth.users(id) on delete cascade,
  hash text not null
);

create or replace function auth.uid() returns uuid language sql stable as $$
  select nullif(current_setting('request.jwt.claim.sub', true), '')::uuid
$$;

grant usage on schema auth to anon, authenticated;
grant execute on function auth.uid() to anon, authenticated;
