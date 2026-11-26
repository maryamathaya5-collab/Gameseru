-- =====================================================================
--  MATHQUEST DEHA  —  Skema database (PostgreSQL)
--  Jalankan SETELAH 00_auth.sql, lalu 02_seed_static.sql
--  dan 03_seed_content.sql.
--
--  Prinsip keamanan:
--   * Semua poin / XP / koin / bintang / badge HANYA berubah lewat fungsi
--     SECURITY DEFINER di bawah (server). Klien (siswa) tidak punya hak
--     INSERT/UPDATE/DELETE ke tabel progres, ledger, maupun profil.
--   * Kunci jawaban (tabel questions) tidak bisa dibaca siswa. Jawaban
--     dinilai di server oleh answer_question().
--   * Setiap perubahan poin tercatat di point_ledger (append-only) dan
--     idempoten lewat kolom ref_key (unik per siswa) -> tidak bisa dobel.
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1. TABEL REFERENSI
-- ---------------------------------------------------------------------
create table public.game_rules (
  key   text primary key,
  value int  not null,
  label text not null
);

create table public.app_settings (          -- rahasia: tak ada policy => tak terbaca klien
  key   text primary key,
  value text not null
);

create table public.levels (
  level  int  primary key,
  name   text not null,
  min_xp int  not null,
  emoji  text
);

create table public.regions (
  id         int  primary key,
  slug       text unique not null,
  name       text not null,
  emoji      text not null,
  topics     text not null,
  color      text not null,
  sort_order int  not null
);

-- ---------------------------------------------------------------------
-- 2. KELAS & PROFIL
-- ---------------------------------------------------------------------
create table public.classes (
  id         uuid primary key default gen_random_uuid(),
  name       text not null,
  grade      int  not null check (grade between 1 and 6),
  code       text not null unique default upper(substr(md5(random()::text || clock_timestamp()::text), 1, 6)),
  teacher_id uuid references auth.users(id) on delete set null,
  created_at timestamptz not null default now()
);

create table public.profiles (
  id             uuid primary key references auth.users(id) on delete cascade,
  username       text,
  full_name      text not null,
  role           text not null default 'student' check (role in ('student','teacher')),
  grade          int check (grade between 1 and 6),
  class_id       uuid references public.classes(id) on delete set null,
  avatar         jsonb not null default '{"base":"kucing","equipped":{}}'::jsonb,
  points         bigint not null default 0 check (points >= 0),
  xp             bigint not null default 0 check (xp >= 0),
  coins          bigint not null default 0 check (coins >= 0),
  stars_total    int    not null default 0 check (stars_total >= 0),
  missions_done  int    not null default 0 check (missions_done >= 0),
  streak         int    not null default 0,
  best_streak    int    not null default 0,
  last_play_date date,
  active         boolean not null default true,
  created_at     timestamptz not null default now()
);
create unique index profiles_username_uq on public.profiles (lower(username)) where username is not null;
create index profiles_class_idx on public.profiles (class_id);

-- ---------------------------------------------------------------------
-- 3. KONTEN: MISI, SOAL, BADGE, TOKO
-- ---------------------------------------------------------------------
create sequence public.missions_id_seq start 1000;

create table public.missions (
  id                int primary key default nextval('public.missions_id_seq'),
  region_id         int not null references public.regions(id) on delete cascade,
  number            int not null,
  title             text not null,
  description       text,
  grade             int not null default 1 check (grade between 1 and 6),
  points_completion int,            -- null => pakai game_rules.mission_points
  coins_completion  int,            -- null => pakai game_rules.coins_mission
  active            boolean not null default true,
  unique (region_id, number)
);

create table public.questions (
  id          bigserial primary key,
  kind        text not null check (kind in ('mission','boss','daily')),
  mission_id  int  references public.missions(id) on delete cascade,
  region_id   int  references public.regions(id) on delete cascade,
  category    text check (category in ('cepat','logika','cerita')),
  grade       int  not null default 1 check (grade between 1 and 6),
  qtype       text not null default 'choice' check (qtype in ('choice','input')),
  prompt      text not null,
  options     jsonb,
  answer      text not null,
  hint        text,
  explanation text,
  topic       text not null default 'hitung',
  sort_order  int  not null default 0,
  active      boolean not null default true,
  created_at  timestamptz not null default now(),
  check ((kind = 'mission' and mission_id is not null)
      or (kind = 'boss'    and region_id  is not null)
      or (kind = 'daily'   and category   is not null)),
  check (qtype = 'input' or (options is not null and jsonb_typeof(options) = 'array' and options ? answer))
);
-- Mencegah soal ganda saat seed dijalankan ulang
create unique index questions_dedupe_uq on public.questions
  (kind, coalesce(mission_id, 0), coalesce(region_id, 0), coalesce(category, ''), grade, md5(prompt));
create index questions_mission_idx on public.questions (mission_id) where kind = 'mission';
create index questions_boss_idx    on public.questions (region_id)  where kind = 'boss';
create index questions_daily_idx   on public.questions (category, grade) where kind = 'daily';

create table public.badges (
  code        text primary key,
  name        text not null,
  emoji       text not null,
  description text not null,
  criteria    text not null check (criteria in
    ('region_missions','region_min_stars','regions_done','daily_cepat','topic_correct',
     'streak','daily_full_days','boss_region','stars_total')),
  threshold   int  not null default 1,
  region_id   int  references public.regions(id) on delete cascade,
  topic       text,
  sort_order  int  not null default 0,
  active      boolean not null default true
);

create table public.shop_items (
  id         text primary key,
  name       text not null,
  category   text not null check (category in ('kostum','aksesori','perlengkapan','hiasan')),
  slot       text not null check (slot in ('hat','outfit','accessory','gear','frame')),
  emoji      text not null,
  price      int  not null check (price >= 0),
  active     boolean not null default true,
  sort_order int  not null default 0
);

-- ---------------------------------------------------------------------
-- 4. PROGRES SISWA
-- ---------------------------------------------------------------------
create table public.user_badges (
  student_id uuid not null references public.profiles(id) on delete cascade,
  badge_code text not null references public.badges(code) on delete cascade,
  earned_at  timestamptz not null default now(),
  primary key (student_id, badge_code)
);

create table public.inventory (
  student_id  uuid not null references public.profiles(id) on delete cascade,
  item_id     text not null references public.shop_items(id) on delete cascade,
  acquired_at timestamptz not null default now(),
  primary key (student_id, item_id)
);

create table public.attempts (
  id            uuid primary key default gen_random_uuid(),
  student_id    uuid not null references public.profiles(id) on delete cascade,
  kind          text not null check (kind in ('mission','boss','daily')),
  mission_id    int  references public.missions(id) on delete set null,
  region_id     int  references public.regions(id) on delete set null,
  quest         text,
  day           date,
  question_ids  bigint[] not null,
  started_at    timestamptz not null default now(),
  finished_at   timestamptz,
  status        text not null default 'open' check (status in ('open','finished')),
  correct       int not null default 0,
  total         int not null default 0,
  stars         int not null default 0,
  passed        boolean not null default false,
  points_earned int not null default 0,
  coins_earned  int not null default 0
);
create index attempts_student_idx on public.attempts (student_id, started_at desc);

create table public.attempt_answers (
  attempt_id  uuid   not null references public.attempts(id) on delete cascade,
  question_id bigint not null references public.questions(id) on delete cascade,
  student_id  uuid   not null references public.profiles(id) on delete cascade,
  given       text,
  is_correct  boolean not null,
  used_hint   boolean not null default false,
  answered_at timestamptz not null default now(),
  primary key (attempt_id, question_id)
);
create index attempt_answers_q_idx on public.attempt_answers (question_id);
create index attempt_answers_s_idx on public.attempt_answers (student_id);

create table public.attempt_hints (          -- internal; tak ada policy
  attempt_id  uuid   not null references public.attempts(id) on delete cascade,
  question_id bigint not null,
  primary key (attempt_id, question_id)
);

create table public.mission_progress (
  student_id   uuid not null references public.profiles(id) on delete cascade,
  mission_id   int  not null references public.missions(id) on delete cascade,
  best_stars   int  not null default 0 check (best_stars between 0 and 3),
  best_pct     int  not null default 0,
  attempts     int  not null default 0,
  completed    boolean not null default false,
  completed_at timestamptz,
  primary key (student_id, mission_id)
);

create table public.boss_progress (
  student_id uuid not null references public.profiles(id) on delete cascade,
  region_id  int  not null references public.regions(id) on delete cascade,
  passed     boolean not null default false,
  best_pct   int  not null default 0,
  attempts   int  not null default 0,
  passed_at  timestamptz,
  primary key (student_id, region_id)
);

create table public.region_progress (
  student_id   uuid not null references public.profiles(id) on delete cascade,
  region_id    int  not null references public.regions(id) on delete cascade,
  completed_at timestamptz not null default now(),
  primary key (student_id, region_id)
);

create table public.daily_progress (
  student_id uuid not null references public.profiles(id) on delete cascade,
  day        date not null,
  quest      text not null check (quest in ('cepat','logika','cerita')),
  passed     boolean not null default false,
  attempts   int  not null default 0,
  primary key (student_id, day, quest)
);

-- Buku besar transaksi: sumber kebenaran semua poin/XP/koin/bintang.
create table public.point_ledger (
  id         bigserial primary key,
  student_id uuid not null references public.profiles(id) on delete cascade,
  kind       text not null,
  points     int  not null default 0,
  xp         int  not null default 0,
  coins      int  not null default 0,
  stars      int  not null default 0,
  missions   int  not null default 0,
  ref_key    text,
  note       text,
  attempt_id uuid,
  created_by uuid,
  created_at timestamptz not null default now(),
  -- Poin/XP/koin hanya boleh negatif untuk koreksi guru & pembelian.
  -- Jawaban salah TIDAK PERNAH mengurangi poin.
  constraint ledger_nonneg check (kind in ('adjust','purchase')
    or (points >= 0 and xp >= 0 and coins >= 0 and stars >= 0 and missions >= 0))
);
create unique index ledger_once_uq on public.point_ledger (student_id, ref_key) where ref_key is not null;
create index ledger_student_time_idx on public.point_ledger (student_id, created_at desc);

-- Ledger -> total di profil (satu-satunya jalur perubahan angka total)
create or replace function public.ledger_apply() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  update profiles set
    points        = points + new.points,
    xp            = xp + new.xp,
    coins         = coins + new.coins,
    stars_total   = stars_total + new.stars,
    missions_done = missions_done + new.missions
  where id = new.student_id;
  return new;
end $$;
create trigger ledger_apply_trg after insert on public.point_ledger
  for each row execute function public.ledger_apply();

-- ---------------------------------------------------------------------
-- 5. FUNGSI BANTU
-- ---------------------------------------------------------------------
create or replace function public.today_jkt() returns date
language sql stable as $$ select (now() at time zone 'Asia/Jakarta')::date $$;

create or replace function public.rule(p_key text) returns int
language sql stable security definer set search_path = public as
$$ select value from game_rules where key = p_key $$;

create or replace function public.is_teacher() returns boolean
language sql stable security definer set search_path = public as
$$ select exists (select 1 from profiles where id = auth.uid() and role = 'teacher' and active) $$;

create or replace function public.my_class_id() returns uuid
language sql stable security definer set search_path = public as
$$ select class_id from profiles where id = auth.uid() $$;

create or replace function public.require_student() returns uuid
language plpgsql stable security definer set search_path = public as $$
declare v_id uuid := auth.uid(); v_role text; v_active boolean;
begin
  if v_id is null then raise exception 'Silakan masuk dulu.'; end if;
  select role, active into v_role, v_active from profiles where id = v_id;
  if not found or v_role <> 'student' then raise exception 'Hanya untuk akun siswa.'; end if;
  if not v_active then raise exception 'Akun tidak aktif. Hubungi guru.'; end if;
  return v_id;
end $$;

create or replace function public.require_teacher() returns uuid
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_teacher() then raise exception 'Hanya untuk guru.'; end if;
  return auth.uid();
end $$;

-- Normalisasi jawaban: abaikan spasi/huruf besar, "0,5" = "0.5", "1.250" = "1250"
create or replace function public.norm_answer(p text) returns text
language plpgsql immutable as $$
declare s text := lower(trim(coalesce(p, '')));
begin
  s := regexp_replace(s, '\s+', '', 'g');
  if s ~ '^-?\d{1,3}(\.\d{3})+$' then s := replace(s, '.', ''); end if;
  s := replace(s, ',', '.');
  if s ~ '^-?\d+\.\d+$' then s := rtrim(rtrim(s, '0'), '.'); end if;
  return s;
end $$;

-- Satu-satunya pintu menulis ledger dari logika permainan. Idempoten via ref_key.
create or replace function public.award(
  p_student uuid, p_kind text, p_points int, p_xp int, p_coins int, p_ref text,
  p_attempt uuid, p_note text default null, p_stars int default 0, p_missions int default 0
) returns boolean language plpgsql security definer set search_path = public as $$
declare v_rows int;
begin
  insert into point_ledger (student_id, kind, points, xp, coins, stars, missions, ref_key, attempt_id, note)
  values (p_student, p_kind, p_points, p_xp, p_coins, p_stars, p_missions, p_ref, p_attempt, p_note)
  on conflict (student_id, ref_key) where ref_key is not null do nothing;
  get diagnostics v_rows = row_count;
  return v_rows > 0;
end $$;

create or replace function public.touch_streak(p_id uuid) returns void
language plpgsql security definer set search_path = public as $$
declare v_last date; v_streak int; v_today date := public.today_jkt();
begin
  select last_play_date, streak into v_last, v_streak from profiles where id = p_id for update;
  if v_last = v_today then return; end if;
  if v_last = v_today - 1 then v_streak := v_streak + 1; else v_streak := 1; end if;
  update profiles set streak = v_streak, best_streak = greatest(best_streak, v_streak),
                      last_play_date = v_today where id = p_id;
end $$;

create or replace function public.is_mission_unlocked(p_student uuid, p_mission int) returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((
    select not exists (
      select 1 from missions prev
      where prev.region_id = m.region_id and prev.active and prev.number < m.number
        and not exists (select 1 from mission_progress p
                        where p.student_id = p_student and p.mission_id = prev.id and p.completed))
    from missions m where m.id = p_mission and m.active
  ), false)
$$;

-- ---------------------------------------------------------------------
-- 6. PENDAFTARAN AKUN (trigger pada auth.users)
-- ---------------------------------------------------------------------
create or replace function public.check_class_code(p_code text) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('name', c.name, 'grade', c.grade)
  from classes c where c.code = upper(trim(p_code))
$$;

create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  v_meta  jsonb := coalesce(new.raw_user_meta_data, '{}'::jsonb);
  v_want  text  := coalesce(v_meta->>'want_role', 'student');
  v_name  text  := nullif(trim(coalesce(v_meta->>'full_name', '')), '');
  v_class uuid; v_grade int; v_role text := 'student';
begin
  v_name := coalesce(v_name, split_part(new.email, '@', 1));
  if v_want = 'teacher' then
    if coalesce(v_meta->>'teacher_code', '') = '' or
       v_meta->>'teacher_code' is distinct from (select value from app_settings where key = 'teacher_code') then
      raise exception 'Kode guru tidak valid';
    end if;
    v_role := 'teacher';
  else
    select id, grade into v_class, v_grade from classes where code = upper(trim(coalesce(v_meta->>'class_code', '')));
    if v_class is null then raise exception 'Kode kelas tidak valid'; end if;
  end if;
  insert into profiles (id, username, full_name, role, grade, class_id)
  values (new.id, nullif(lower(v_meta->>'username'), ''), left(v_name, 60), v_role, v_grade, v_class);
  return new;
end $$;

create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- ---------------------------------------------------------------------
-- 7. ALUR PERMAINAN (RPC untuk siswa)
-- ---------------------------------------------------------------------

-- Mulai misi / boss / tantangan harian. Soal dikirim TANPA kunci jawaban.
create or replace function public.start_attempt(p_kind text, p_ref int default null, p_quest text default null)
returns jsonb language plpgsql security definer set search_path = public as $$
declare
  v_uid uuid := public.require_student();
  v_grade int; v_ids bigint[]; v_attempt uuid; v_limit int; v_n int;
  v_day date := public.today_jkt(); v_region int; v_mission int;
begin
  select grade into v_grade from profiles where id = v_uid;

  if p_kind = 'mission' then
    if not exists (select 1 from missions where id = p_ref and active) then
      raise exception 'Misi tidak ditemukan.';
    end if;
    if not public.is_mission_unlocked(v_uid, p_ref) then
      raise exception 'Misi ini masih terkunci. Selesaikan misi sebelumnya dulu ya!';
    end if;
    select array_agg(id order by sort_order, id) into v_ids
      from questions where kind = 'mission' and mission_id = p_ref and active;
    if v_ids is not null then v_ids := v_ids[1:10]; end if;
    v_mission := p_ref;
    select region_id into v_region from missions where id = p_ref;

  elsif p_kind = 'boss' then
    if not exists (select 1 from region_progress where student_id = v_uid and region_id = p_ref) then
      raise exception 'Selesaikan semua misi di wilayah ini untuk membuka Boss Battle!';
    end if;
    select array_agg(id) into v_ids from (
      select id from questions where kind = 'boss' and region_id = p_ref and active
      order by random() limit 10) s;
    v_limit := public.rule('boss_seconds');
    v_region := p_ref;

  elsif p_kind = 'daily' then
    if p_quest not in ('cepat','logika','cerita') then raise exception 'Tantangan tidak dikenal.'; end if;
    v_n := case p_quest when 'cepat' then 5 else 1 end;
    select array_agg(id) into v_ids from (
      select id from questions where kind = 'daily' and category = p_quest and active
      order by abs(grade - coalesce(v_grade, 3)), md5(v_day::text || id::text) limit v_n) s;
  else
    raise exception 'Jenis permainan tidak dikenal.';
  end if;

  if v_ids is null or array_length(v_ids, 1) is null then
    raise exception 'Belum ada soal untuk bagian ini.';
  end if;

  insert into attempts (student_id, kind, mission_id, region_id, quest, day, question_ids)
  values (v_uid, p_kind, v_mission, v_region, p_quest, v_day, v_ids)
  returning id into v_attempt;

  return jsonb_build_object(
    'attempt_id', v_attempt, 'kind', p_kind, 'seconds', v_limit,
    'questions', (select coalesce(jsonb_agg(jsonb_build_object(
          'id', q.id, 'qtype', q.qtype, 'prompt', q.prompt, 'options', q.options,
          'has_hint', q.hint is not null) order by array_position(v_ids, q.id)), '[]'::jsonb)
        from questions q where q.id = any(v_ids)));
end $$;

-- Petunjuk (hint): dicatat di server -> bonus "tanpa bantuan" hilang.
create or replace function public.use_hint(p_attempt uuid, p_question bigint) returns text
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student(); a attempts%rowtype; v_hint text;
begin
  select * into a from attempts where id = p_attempt and student_id = v_uid;
  if not found or a.status <> 'open' then raise exception 'Percobaan tidak aktif.'; end if;
  if not (p_question = any(a.question_ids)) then raise exception 'Soal tidak termasuk percobaan ini.'; end if;
  if exists (select 1 from attempt_answers where attempt_id = p_attempt and question_id = p_question) then
    raise exception 'Soal sudah dijawab.';
  end if;
  insert into attempt_hints (attempt_id, question_id) values (p_attempt, p_question) on conflict do nothing;
  select hint into v_hint from questions where id = p_question;
  return coalesce(v_hint, 'Baca soal pelan-pelan, lalu coba selesaikan langkah demi langkah.');
end $$;

-- Jawab 1 soal. Dinilai di server; jawaban tidak bisa diubah setelahnya.
create or replace function public.answer_question(p_attempt uuid, p_question bigint, p_answer text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student(); a attempts%rowtype; q questions%rowtype;
        v_ok boolean; v_hint boolean; v_show boolean;
begin
  select * into a from attempts where id = p_attempt and student_id = v_uid for update;
  if not found then raise exception 'Percobaan tidak ditemukan.'; end if;
  if a.status <> 'open' then raise exception 'Percobaan sudah selesai.'; end if;
  if not (p_question = any(a.question_ids)) then raise exception 'Soal tidak termasuk percobaan ini.'; end if;
  if a.kind = 'boss' and now() > a.started_at + make_interval(secs => public.rule('boss_seconds') + 15) then
    raise exception 'Waktu Boss Battle sudah habis.';
  end if;
  if exists (select 1 from attempt_answers where attempt_id = p_attempt and question_id = p_question) then
    raise exception 'Soal ini sudah dijawab.';
  end if;
  select * into q from questions where id = p_question;
  v_ok   := public.norm_answer(p_answer) = public.norm_answer(q.answer);
  v_hint := exists (select 1 from attempt_hints where attempt_id = p_attempt and question_id = p_question);
  insert into attempt_answers (attempt_id, question_id, student_id, given, is_correct, used_hint)
  values (p_attempt, p_question, v_uid, left(p_answer, 200), v_ok, v_hint);
  -- Tantangan harian boleh diulang: jangan bocorkan kunci kalau salah.
  v_show := v_ok or a.kind <> 'daily';
  return jsonb_build_object('correct', v_ok, 'used_hint', v_hint,
    'correct_answer', case when v_show then q.answer end,
    'explanation',    case when v_show then q.explanation end);
end $$;

-- Selesaikan percobaan: hitung bintang, beri poin/XP/koin/badge (sekali saja).
create or replace function public.finish_attempt(p_attempt uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  v_uid uuid := public.require_student();
  a attempts%rowtype; m missions%rowtype; r record;
  v_total int; v_correct int; v_pct int;
  v_stars int := 0; v_old int := 0; v_passed boolean := false;
  v_points int := 0; v_coins int := 0; v_pts int; v_cn int; v_done int;
  v_first boolean := false; v_region_done boolean := false; v_boss_first boolean := false;
  v_daily_all boolean := false; v_next int; v_badges jsonb; v_rows int; v_xp int;
begin
  select * into a from attempts where id = p_attempt and student_id = v_uid for update;
  if not found then raise exception 'Percobaan tidak ditemukan.'; end if;
  if a.status = 'finished' then raise exception 'Percobaan ini sudah selesai.'; end if;

  v_total := array_length(a.question_ids, 1);
  select count(*) filter (where is_correct) into v_correct from attempt_answers where attempt_id = a.id;
  v_pct := floor(v_correct * 100.0 / v_total);

  -- Poin per jawaban benar (+10) dan bonus tanpa bantuan (+5): maksimal sekali per soal seumur hidup.
  -- XP TIDAK dihitung per jawaban; XP hanya dari penyelesaian misi/wilayah/Boss/harian
  -- agar 7 level (sampai 1.700 XP) naik bertahap sepanjang petualangan.
  if a.kind in ('mission','boss') then
    for r in select question_id, used_hint from attempt_answers where attempt_id = a.id and is_correct loop
      if public.award(v_uid, 'answer', public.rule('correct_points'), 0, 0,
                      'qc:' || r.question_id, a.id) then
        v_points := v_points + public.rule('correct_points');
      end if;
      if not r.used_hint and public.award(v_uid, 'bonus', public.rule('nohint_bonus'), 0, 0,
                      'qb:' || r.question_id, a.id) then
        v_points := v_points + public.rule('nohint_bonus');
      end if;
    end loop;
  end if;

  if a.kind = 'mission' then
    select * into m from missions where id = a.mission_id;
    v_stars := case when v_pct >= public.rule('star3_pct') then 3
                    when v_pct >= public.rule('star2_pct') then 2
                    when v_pct >= public.rule('star1_pct') then 1 else 0 end;
    v_passed := v_stars >= 1;
    select coalesce(max(best_stars), 0) into v_old from mission_progress
      where student_id = v_uid and mission_id = a.mission_id;

    insert into mission_progress (student_id, mission_id, best_stars, best_pct, attempts, completed, completed_at)
    values (v_uid, a.mission_id, v_stars, v_pct, 1, v_passed, case when v_passed then now() end)
    on conflict (student_id, mission_id) do update set
      attempts     = mission_progress.attempts + 1,
      best_stars   = greatest(mission_progress.best_stars, excluded.best_stars),
      best_pct     = greatest(mission_progress.best_pct, excluded.best_pct),
      completed    = mission_progress.completed or excluded.completed,
      completed_at = coalesce(mission_progress.completed_at, excluded.completed_at);

    if greatest(v_old, v_stars) > v_old then
      perform public.award(v_uid, 'stars', 0, 0, 0, null, a.id, 'Bintang misi', greatest(v_old, v_stars) - v_old, 0);
    end if;

    if v_passed then
      v_pts := coalesce(m.points_completion, public.rule('mission_points'));
      v_cn  := coalesce(m.coins_completion,  public.rule('coins_mission'));
      if public.award(v_uid, 'mission', v_pts, v_pts, v_cn, 'mission:' || m.id, a.id, m.title, 0, 1) then
        v_first := true; v_points := v_points + v_pts; v_coins := v_coins + v_cn;
        select count(*) into v_done from mission_progress where student_id = v_uid and completed;
        if v_done % 5 = 0 and public.award(v_uid, 'bonus_coins', 0, 0, public.rule('coins_5missions'),
                                           'm5:' || v_done, a.id, 'Bonus 5 misi') then
          v_coins := v_coins + public.rule('coins_5missions');
        end if;
        if not exists (
          select 1 from missions mm where mm.region_id = m.region_id and mm.active
            and not exists (select 1 from mission_progress p
                            where p.student_id = v_uid and p.mission_id = mm.id and p.completed)) then
          insert into region_progress (student_id, region_id) values (v_uid, m.region_id) on conflict do nothing;
          get diagnostics v_rows = row_count;
          if v_rows > 0 and public.award(v_uid, 'region', public.rule('region_points'), public.rule('region_points'),
                                         public.rule('coins_region'), 'region:' || m.region_id, a.id, 'Wilayah selesai') then
            v_region_done := true;
            v_points := v_points + public.rule('region_points');
            v_coins  := v_coins + public.rule('coins_region');
          end if;
        end if;
      end if;
    end if;
    select id into v_next from missions where region_id = m.region_id and active and number > m.number
      order by number limit 1;

  elsif a.kind = 'boss' then
    v_passed := v_pct >= public.rule('boss_pass_pct');
    insert into boss_progress (student_id, region_id, passed, best_pct, attempts, passed_at)
    values (v_uid, a.region_id, v_passed, v_pct, 1, case when v_passed then now() end)
    on conflict (student_id, region_id) do update set
      attempts  = boss_progress.attempts + 1,
      best_pct  = greatest(boss_progress.best_pct, excluded.best_pct),
      passed    = boss_progress.passed or excluded.passed,
      passed_at = coalesce(boss_progress.passed_at, excluded.passed_at);
    if v_passed and public.award(v_uid, 'boss', public.rule('boss_points'), public.rule('boss_points'),
                                 public.rule('coins_boss'), 'boss:' || a.region_id, a.id, 'Boss Battle') then
      v_boss_first := true;
      v_points := v_points + public.rule('boss_points');
      v_coins  := v_coins + public.rule('coins_boss');
    end if;

  elsif a.kind = 'daily' then
    v_passed := case when a.quest = 'cepat' then v_pct >= public.rule('cepat_pass_pct') else v_correct = v_total end;
    insert into daily_progress (student_id, day, quest, passed, attempts)
    values (v_uid, a.day, a.quest, v_passed, 1)
    on conflict (student_id, day, quest) do update set
      attempts = daily_progress.attempts + 1,
      passed   = daily_progress.passed or excluded.passed;
    if v_passed and (select count(*) from daily_progress
                     where student_id = v_uid and day = a.day and passed) >= 3 then
      if public.award(v_uid, 'daily', public.rule('daily_points'), public.rule('daily_points'),
                      public.rule('coins_daily'), 'daily:' || a.day, a.id, 'Misi harian lengkap') then
        v_daily_all := true;
        v_points := v_points + public.rule('daily_points');
        v_coins  := v_coins + public.rule('coins_daily');
      end if;
    end if;
  end if;

  update attempts set status = 'finished', finished_at = now(), correct = v_correct, total = v_total,
         stars = v_stars, passed = v_passed, points_earned = v_points, coins_earned = v_coins
   where id = a.id;

  perform public.touch_streak(v_uid);
  v_badges := public.check_badges(v_uid);
  select coalesce(sum(xp), 0) into v_xp from point_ledger where attempt_id = a.id;

  return jsonb_build_object(
    'kind', a.kind, 'correct', v_correct, 'total', v_total, 'pct', v_pct,
    'stars', v_stars, 'passed', v_passed, 'points', v_points, 'xp', v_xp, 'coins', v_coins,
    'first_completion', v_first, 'region_completed', v_region_done, 'region_id', a.region_id,
    'boss_first', v_boss_first, 'daily_all', v_daily_all,
    'mission_id', a.mission_id, 'next_mission_id', v_next, 'new_badges', v_badges);
end $$;

-- Evaluasi badge (dipanggil server setelah setiap percobaan selesai)
create or replace function public.check_badges(p_student uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare b record; v_ok boolean; v_n int; v_new jsonb := '[]'::jsonb; v_rows int;
begin
  for b in select * from badges
           where active and code not in (select badge_code from user_badges where student_id = p_student)
           order by sort_order loop
    v_ok := false;
    case b.criteria
      when 'region_missions' then
        select count(*) into v_n from mission_progress p join missions m on m.id = p.mission_id
         where p.student_id = p_student and p.completed and m.region_id = b.region_id;
        v_ok := v_n >= b.threshold;
      when 'region_min_stars' then
        v_ok := exists (select 1 from missions where region_id = b.region_id and active)
          and not exists (select 1 from missions m where m.region_id = b.region_id and m.active
            and not exists (select 1 from mission_progress p
                            where p.student_id = p_student and p.mission_id = m.id and p.best_stars >= b.threshold));
      when 'regions_done' then
        select count(*) into v_n from region_progress where student_id = p_student;
        v_ok := v_n >= b.threshold;
      when 'daily_cepat' then
        select count(*) into v_n from daily_progress where student_id = p_student and quest = 'cepat' and passed;
        v_ok := v_n >= b.threshold;
      when 'topic_correct' then
        select count(distinct aa.question_id) into v_n from attempt_answers aa
          join questions q on q.id = aa.question_id
         where aa.student_id = p_student and aa.is_correct and q.topic = b.topic;
        v_ok := v_n >= b.threshold;
      when 'streak' then
        select best_streak into v_n from profiles where id = p_student;
        v_ok := v_n >= b.threshold;
      when 'daily_full_days' then
        select count(*) into v_n from (select day from daily_progress where student_id = p_student and passed
                                       group by day having count(*) >= 3) s;
        v_ok := v_n >= b.threshold;
      when 'boss_region' then
        v_ok := exists (select 1 from boss_progress where student_id = p_student
                        and region_id = b.region_id and passed);
      when 'stars_total' then
        select stars_total into v_n from profiles where id = p_student;
        v_ok := v_n >= b.threshold;
      else null;
    end case;
    if v_ok then
      insert into user_badges (student_id, badge_code) values (p_student, b.code) on conflict do nothing;
      get diagnostics v_rows = row_count;
      if v_rows > 0 then
        v_new := v_new || jsonb_build_array(jsonb_build_object('code', b.code, 'name', b.name, 'emoji', b.emoji));
      end if;
    end if;
  end loop;
  return v_new;
end $$;

-- Status misi harian hari ini
create or replace function public.daily_status() returns jsonb
language plpgsql stable security definer set search_path = public as $$
declare v_uid uuid := public.require_student(); v_day date := public.today_jkt();
begin
  return jsonb_build_object('day', v_day,
    'quests', (select jsonb_agg(jsonb_build_object('quest', k.quest,
                 'passed', coalesce(d.passed, false), 'attempts', coalesce(d.attempts, 0)) order by k.ord)
               from (values ('cepat',1),('logika',2),('cerita',3)) as k(quest, ord)
               left join daily_progress d on d.student_id = v_uid and d.day = v_day and d.quest = k.quest),
    'reward_claimed', exists (select 1 from point_ledger where student_id = v_uid and ref_key = 'daily:' || v_day));
end $$;

-- ---------------------------------------------------------------------
-- 8. TOKO & AVATAR (koin virtual, tidak bisa dibeli dengan uang asli)
-- ---------------------------------------------------------------------
create or replace function public.buy_item(p_item text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student(); it shop_items%rowtype; v_coins bigint;
begin
  select * into it from shop_items where id = p_item and active;
  if not found then raise exception 'Barang tidak ditemukan.'; end if;
  if exists (select 1 from inventory where student_id = v_uid and item_id = p_item) then
    raise exception 'Kamu sudah punya barang ini.';
  end if;
  select coins into v_coins from profiles where id = v_uid for update;
  if v_coins < it.price then raise exception 'Koin belum cukup. Selesaikan misi untuk dapat koin!'; end if;
  insert into point_ledger (student_id, kind, coins, note, ref_key)
  values (v_uid, 'purchase', -it.price, 'Beli ' || it.name, 'buy:' || it.id);
  insert into inventory (student_id, item_id) values (v_uid, p_item);
  return jsonb_build_object('ok', true, 'item', it.id, 'price', it.price);
end $$;

create or replace function public.equip_item(p_item text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student(); it shop_items%rowtype;
begin
  select * into it from shop_items where id = p_item;
  if not found or not exists (select 1 from inventory where student_id = v_uid and item_id = p_item) then
    raise exception 'Kamu belum memiliki barang ini.';
  end if;
  update profiles set avatar = jsonb_set(coalesce(avatar, '{}'::jsonb), array['equipped', it.slot], to_jsonb(p_item), true)
   where id = v_uid;
  return (select avatar from profiles where id = v_uid);
end $$;

create or replace function public.unequip_slot(p_slot text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student();
begin
  if p_slot not in ('hat','outfit','accessory','gear','frame') then raise exception 'Slot tidak dikenal.'; end if;
  update profiles set avatar = jsonb_set(avatar, '{equipped}', (avatar->'equipped') - p_slot) where id = v_uid;
  return (select avatar from profiles where id = v_uid);
end $$;

create or replace function public.set_avatar_base(p_base text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare v_uid uuid := public.require_student();
begin
  if p_base not in ('kucing','anjing','kelinci','rubah','panda','harimau','katak','singa') then
    raise exception 'Karakter tidak tersedia.';
  end if;
  update profiles set avatar = jsonb_set(avatar, '{base}', to_jsonb(p_base)) where id = v_uid;
  return (select avatar from profiles where id = v_uid);
end $$;

-- ---------------------------------------------------------------------
-- 9. PAPAN PERINGKAT (harian / mingguan / bulanan / sepanjang masa)
--    Dihitung dari ledger per periode => "reset" otomatis tiap periode,
--    sementara total XP & pencapaian sepanjang masa tetap tersimpan.
-- ---------------------------------------------------------------------
create or replace function public.leaderboard(
  p_period text default 'weekly', p_metric text default 'points',
  p_class uuid default null, p_grade int default null, p_limit int default 100)
returns table (rank bigint, student_id uuid, full_name text, grade int, class_name text,
               avatar jsonb, level int, value bigint, is_me boolean)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
declare v_start timestamptz; v_now timestamp := now() at time zone 'Asia/Jakarta';
begin
  if auth.uid() is null then raise exception 'Silakan masuk dulu.'; end if;
  if p_metric not in ('points','xp','missions','stars','badges') then raise exception 'Metrik tidak dikenal.'; end if;
  v_start := case p_period
    when 'daily'   then date_trunc('day',   v_now) at time zone 'Asia/Jakarta'
    when 'weekly'  then date_trunc('week',  v_now) at time zone 'Asia/Jakarta'
    when 'monthly' then date_trunc('month', v_now) at time zone 'Asia/Jakarta'
    else '-infinity'::timestamptz end;
  return query
  with base as (
    select p.id, p.full_name, p.grade, c.name as cname, p.avatar, p.xp as total_xp
    from profiles p left join classes c on c.id = p.class_id
    where p.role = 'student' and p.active
      and (p_class is null or p.class_id = p_class)
      and (p_grade is null or p.grade = p_grade)),
  vals as (
    select b.*, (case p_metric
      when 'points'   then (select coalesce(sum(l.points), 0)   from point_ledger l where l.student_id = b.id and l.created_at >= v_start)
      when 'xp'       then (select coalesce(sum(l.xp), 0)       from point_ledger l where l.student_id = b.id and l.created_at >= v_start)
      when 'missions' then (select coalesce(sum(l.missions), 0) from point_ledger l where l.student_id = b.id and l.created_at >= v_start)
      when 'stars'    then (select coalesce(sum(l.stars), 0)    from point_ledger l where l.student_id = b.id and l.created_at >= v_start)
      else                 (select count(*)                     from user_badges u where u.student_id = b.id and u.earned_at >= v_start)
    end)::bigint as val from base b)
  select (rank() over (order by v.val desc))::bigint, v.id, v.full_name, v.grade, v.cname, v.avatar,
         (select max(lv.level) from levels lv where lv.min_xp <= v.total_xp)::int,
         v.val, (v.id = auth.uid())
  from vals v
  order by 1, v.full_name
  limit greatest(1, least(p_limit, 500));
end $$;

-- ---------------------------------------------------------------------
-- 10. FUNGSI GURU
-- ---------------------------------------------------------------------
create or replace function public.teacher_adjust(p_student uuid, p_points int, p_xp int, p_coins int, p_note text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare v_t uuid := public.require_teacher(); pr profiles%rowtype;
begin
  select * into pr from profiles where id = p_student and role = 'student';
  if not found then raise exception 'Siswa tidak ditemukan.'; end if;
  if coalesce(p_note, '') = '' then raise exception 'Catatan koreksi wajib diisi.'; end if;
  if pr.points + coalesce(p_points,0) < 0 or pr.xp + coalesce(p_xp,0) < 0 or pr.coins + coalesce(p_coins,0) < 0 then
    raise exception 'Hasil koreksi tidak boleh membuat poin/XP/koin menjadi negatif.';
  end if;
  insert into point_ledger (student_id, kind, points, xp, coins, note, created_by)
  values (p_student, 'adjust', coalesce(p_points,0), coalesce(p_xp,0), coalesce(p_coins,0), left(p_note, 200), v_t);
  return jsonb_build_object('ok', true);
end $$;

create or replace function public.teacher_update_student(p_student uuid, p_name text, p_grade int, p_class uuid, p_active boolean)
returns void language plpgsql security definer set search_path = public as $$
begin
  perform public.require_teacher();
  update profiles set full_name = coalesce(nullif(trim(p_name), ''), full_name),
         grade = p_grade, class_id = p_class, active = coalesce(p_active, active)
   where id = p_student and role = 'student';
  if not found then raise exception 'Siswa tidak ditemukan.'; end if;
end $$;

create or replace function public.teacher_student_table()
returns table (id uuid, username text, full_name text, grade int, class_id uuid, class_name text,
               points bigint, xp bigint, coins bigint, level int, missions_done int, stars_total int,
               badges int, streak int, last_play_date date, active boolean, created_at timestamptz)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
begin
  perform public.require_teacher();
  return query
  select p.id, p.username, p.full_name, p.grade, p.class_id, c.name, p.points, p.xp, p.coins,
         (select max(lv.level) from levels lv where lv.min_xp <= p.xp)::int,
         p.missions_done, p.stars_total,
         (select count(*) from user_badges u where u.student_id = p.id)::int,
         p.streak, p.last_play_date, p.active, p.created_at
  from profiles p left join classes c on c.id = p.class_id
  where p.role = 'student' order by p.full_name;
end $$;

create or replace function public.teacher_question_stats(p_limit int default 30)
returns table (question_id bigint, prompt text, kind text, region_name text, mission_title text,
               total bigint, wrong bigint, wrong_pct numeric)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
begin
  perform public.require_teacher();
  return query
  select q.id, q.prompt, q.kind, r.name, m.title,
         count(*)::bigint, count(*) filter (where not aa.is_correct)::bigint,
         round(100.0 * count(*) filter (where not aa.is_correct) / count(*), 1)
  from attempt_answers aa
  join questions q on q.id = aa.question_id
  left join missions m on m.id = q.mission_id
  left join regions r on r.id = coalesce(q.region_id, m.region_id)
  group by q.id, q.prompt, q.kind, r.name, m.title
  having count(*) filter (where not aa.is_correct) > 0
  order by 8 desc, 6 desc limit greatest(1, least(p_limit, 200));
end $$;

create or replace function public.teacher_report_missions()
returns table (student_name text, class_name text, grade int, region_name text, mission_number int,
               mission_title text, best_stars int, best_pct int, attempts int, completed_at timestamptz)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
begin
  perform public.require_teacher();
  return query
  select p.full_name, c.name, p.grade, r.name, m.number, m.title,
         mp.best_stars, mp.best_pct, mp.attempts, mp.completed_at
  from mission_progress mp
  join profiles p on p.id = mp.student_id
  join missions m on m.id = mp.mission_id
  join regions  r on r.id = m.region_id
  left join classes c on c.id = p.class_id
  order by p.full_name, r.sort_order, m.number;
end $$;

create or replace function public.teacher_get_code() returns text
language plpgsql stable security definer set search_path = public as $$
begin perform public.require_teacher(); return (select value from app_settings where key = 'teacher_code'); end $$;

create or replace function public.teacher_set_code(p_code text) returns void
language plpgsql security definer set search_path = public as $$
begin
  perform public.require_teacher();
  if length(trim(coalesce(p_code, ''))) < 6 then raise exception 'Kode guru minimal 6 karakter.'; end if;
  insert into app_settings (key, value) values ('teacher_code', trim(p_code))
  on conflict (key) do update set value = excluded.value;
end $$;

-- ---------------------------------------------------------------------
-- 11. RLS + HAK AKSES
-- ---------------------------------------------------------------------
alter table public.game_rules       enable row level security;
alter table public.app_settings     enable row level security;
alter table public.levels           enable row level security;
alter table public.regions          enable row level security;
alter table public.classes          enable row level security;
alter table public.profiles         enable row level security;
alter table public.missions         enable row level security;
alter table public.questions        enable row level security;
alter table public.badges           enable row level security;
alter table public.shop_items       enable row level security;
alter table public.user_badges      enable row level security;
alter table public.inventory        enable row level security;
alter table public.attempts         enable row level security;
alter table public.attempt_answers  enable row level security;
alter table public.attempt_hints    enable row level security;
alter table public.mission_progress enable row level security;
alter table public.boss_progress    enable row level security;
alter table public.region_progress  enable row level security;
alter table public.daily_progress   enable row level security;
alter table public.point_ledger     enable row level security;

-- Referensi: semua pengguna masuk boleh baca
create policy r_rules   on public.game_rules  for select to authenticated using (true);
create policy r_levels  on public.levels      for select to authenticated using (true);
create policy r_regions on public.regions     for select to authenticated using (true);
create policy r_badges  on public.badges      for select to authenticated using (true);
create policy r_shop    on public.shop_items  for select to authenticated using (true);
create policy r_missions on public.missions   for select to authenticated using (true);

-- Guru boleh mengubah konten & aturan
create policy t_rules_u   on public.game_rules for update to authenticated using (public.is_teacher()) with check (public.is_teacher());
create policy t_missions_i on public.missions  for insert to authenticated with check (public.is_teacher());
create policy t_missions_u on public.missions  for update to authenticated using (public.is_teacher()) with check (public.is_teacher());
create policy t_missions_d on public.missions  for delete to authenticated using (public.is_teacher());
create policy t_shop_all  on public.shop_items for all    to authenticated using (public.is_teacher()) with check (public.is_teacher());
create policy t_questions on public.questions  for all    to authenticated using (public.is_teacher()) with check (public.is_teacher());

-- Kelas
create policy c_select on public.classes for select to authenticated
  using (public.is_teacher() or id = public.my_class_id());
create policy c_teacher on public.classes for all to authenticated
  using (public.is_teacher()) with check (public.is_teacher());

-- Data pribadi siswa: milik sendiri atau guru
create policy p_select  on public.profiles         for select to authenticated using (id = auth.uid() or public.is_teacher());
create policy ub_select on public.user_badges      for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy inv_select on public.inventory       for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy at_select on public.attempts         for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy aa_select on public.attempt_answers  for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy mp_select on public.mission_progress for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy bp_select on public.boss_progress    for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy rp_select on public.region_progress  for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy dp_select on public.daily_progress   for select to authenticated using (student_id = auth.uid() or public.is_teacher());
create policy pl_select on public.point_ledger     for select to authenticated using (student_id = auth.uid() or public.is_teacher());

-- Hak akses tabel (hak luas bisa ada secara default -> cabut dulu)
revoke all on all tables    in schema public from anon, authenticated;
revoke all on all sequences in schema public from anon, authenticated;
revoke all on all functions in schema public from public, anon, authenticated;
grant usage on schema public to anon, authenticated;

grant select on public.game_rules, public.levels, public.regions, public.badges, public.shop_items,
  public.missions, public.classes, public.profiles, public.user_badges, public.inventory, public.attempts,
  public.attempt_answers, public.mission_progress, public.boss_progress, public.region_progress,
  public.daily_progress, public.point_ledger to authenticated;
grant update (value) on public.game_rules to authenticated;
grant insert, update, delete on public.missions, public.classes, public.shop_items to authenticated;
grant select, insert, update, delete on public.questions to authenticated;
grant usage, select on sequence public.questions_id_seq, public.missions_id_seq to authenticated;

grant execute on function public.is_teacher(), public.my_class_id() to authenticated;
grant execute on function public.check_class_code(text) to anon, authenticated;
grant execute on function
  public.start_attempt(text, int, text), public.use_hint(uuid, bigint),
  public.answer_question(uuid, bigint, text), public.finish_attempt(uuid), public.daily_status(),
  public.buy_item(text), public.equip_item(text), public.unequip_slot(text), public.set_avatar_base(text),
  public.leaderboard(text, text, uuid, int, int),
  public.teacher_adjust(uuid, int, int, int, text),
  public.teacher_update_student(uuid, text, int, uuid, boolean),
  public.teacher_student_table(), public.teacher_question_stats(int), public.teacher_report_missions(),
  public.teacher_get_code(), public.teacher_set_code(text)
to authenticated;
