/* Mesin permainan LOKAL: menggantikan server + database. Semua data tersimpan di browser perangkat ini.
   Aturan sama dengan database/01_schema.sql (poin tidak berkurang saat salah, tanpa poin ganda, ledger, bintang, badge, dsb.).
   Menyediakan antarmuka yang sama dengan js/client.js, sehingga aplikasi tidak perlu tahu bedanya. */
(function () {
  const D = window.MQ_DATA;
  const KEY = 'mq_local_v1';
  const DOMAIN = '@siswa.mathquest-deha.app';
  const rules = {}; D.game_rules.forEach((r) => { rules[r.key] = r.value; });
  const rule = (k) => rules[k];
  const byId = (arr, k, v) => arr.find((x) => x[k] === v);

  // ---------- penyimpanan ----------
  const blank = () => ({ v: 1, session: null, users: [], profiles: {}, ledger: [], ledgerSeq: 0, attempts: [], answers: [], hints: [],
    mission_progress: [], boss_progress: [], region_progress: [], daily_progress: [], user_badges: [], inventory: [] });
  let db = null, memOnly = false;
  function load() {
    try { const t = localStorage.getItem(KEY); if (t) { const d = JSON.parse(t); if (d && d.v === 1) return d; } } catch (e) { memOnly = true; }
    return blank();
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(db)); } catch (e) { memOnly = true; } }
  db = load();

  // ---------- util ----------
  const jkt = () => new Date(Date.now() + 7 * 3600e3);
  const todayJkt = () => jkt().toISOString().slice(0, 10);
  const dayBefore = (s) => new Date(Date.parse(s + 'T00:00:00Z') - 86400e3).toISOString().slice(0, 10);
  const uuid = () => (window.crypto && crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (c) => { const r = Math.random() * 16 | 0; return (c === 'x' ? r : (r & 3 | 8)).toString(16); }));
  const nowIso = () => new Date().toISOString();
  const clone = (x) => JSON.parse(JSON.stringify(x));
  function hash(s) { // pemisah pemain di perangkat, BUKAN pengaman
    let h1 = 0xdeadbeef, h2 = 0x41c6ce57;
    for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); h1 = Math.imul(h1 ^ c, 2654435761); h2 = Math.imul(h2 ^ c, 1597334677); }
    h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
    return (4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(16);
  }
  const fail = (m) => { throw new Error(m); };

  function norm(p) {
    let s = String(p == null ? '' : p).trim().toLowerCase().replace(/\s+/g, '');
    if (/^-?\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
    s = s.replace(/,/g, '.');
    if (/^-?\d+\.\d+$/.test(s)) s = s.replace(/0+$/, '').replace(/\.+$/, '');
    return s;
  }

  // ---------- inti: ledger ----------
  function award(uid, kind, points, xp, coins, ref, attemptId, note, stars, missions) {
    if (ref != null && db.ledger.some((l) => l.student_id === uid && l.ref_key === ref)) return false;
    const row = { id: ++db.ledgerSeq, student_id: uid, kind, points: points || 0, xp: xp || 0, coins: coins || 0, stars: stars || 0, missions: missions || 0,
      ref_key: ref == null ? null : ref, note: note || null, attempt_id: attemptId || null, created_by: null, created_at: nowIso() };
    if (kind !== 'adjust' && kind !== 'purchase' && (row.points < 0 || row.xp < 0 || row.coins < 0 || row.stars < 0 || row.missions < 0)) fail('Nilai tidak valid.');
    db.ledger.push(row);
    const p = db.profiles[uid];
    p.points += row.points; p.xp += row.xp; p.coins += row.coins; p.stars_total += row.stars; p.missions_done += row.missions;
    return true;
  }
  function touchStreak(uid) {
    const p = db.profiles[uid], today = todayJkt();
    if (p.last_play_date === today) return;
    p.streak = p.last_play_date === dayBefore(today) ? p.streak + 1 : 1;
    p.best_streak = Math.max(p.best_streak, p.streak);
    p.last_play_date = today;
  }
  const mp = (uid, mid) => db.mission_progress.find((x) => x.student_id === uid && x.mission_id === mid);
  function missionUnlocked(uid, mid) {
    const m = byId(D.missions, 'id', mid); if (!m || !m.active) return false;
    return !D.missions.some((pv) => pv.region_id === m.region_id && pv.active && pv.number < m.number && !(mp(uid, pv.id) || {}).completed);
  }
  function requireStudent() {
    const id = db.session; if (!id) fail('Silakan masuk dulu.');
    const p = db.profiles[id]; if (!p) fail('Hanya untuk akun siswa.');
    if (!p.active) fail('Akun tidak aktif.');
    return id;
  }

  // ---------- RPC ----------
  const RPC = {
    check_class_code() { return null; },

    start_attempt({ p_kind, p_ref, p_quest }) {
      const uid = requireStudent(), day = todayJkt(); let ids, region = null, mission = null, limit = null;
      const act = (q) => q.active;
      if (p_kind === 'mission') {
        const m = byId(D.missions, 'id', p_ref); if (!m || !m.active) fail('Misi tidak ditemukan.');
        if (!missionUnlocked(uid, p_ref)) fail('Misi ini masih terkunci. Selesaikan misi sebelumnya dulu ya!');
        ids = D.questions.filter((q) => q.kind === 'mission' && q.mission_id === p_ref && act(q)).sort((a, b) => a.sort_order - b.sort_order || a.id - b.id).map((q) => q.id).slice(0, 10);
        mission = p_ref; region = m.region_id;
      } else if (p_kind === 'boss') {
        if (!db.region_progress.some((x) => x.student_id === uid && x.region_id === p_ref)) fail('Selesaikan semua misi di wilayah ini untuk membuka Boss Battle!');
        const pool = D.questions.filter((q) => q.kind === 'boss' && q.region_id === p_ref && act(q)).map((q) => q.id);
        for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
        ids = pool.slice(0, 10); limit = rule('boss_seconds'); region = p_ref;
      } else if (p_kind === 'daily') {
        if (!['cepat', 'logika', 'cerita'].includes(p_quest)) fail('Tantangan tidak dikenal.');
        const n = p_quest === 'cepat' ? 5 : 1;
        ids = D.questions.filter((q) => q.kind === 'daily' && q.category === p_quest && act(q))
          .map((q) => ({ id: q.id, k: hash(day + ':' + q.id) })).sort((a, b) => (a.k < b.k ? -1 : a.k > b.k ? 1 : 0)).slice(0, n).map((x) => x.id);
      } else fail('Jenis permainan tidak dikenal.');
      if (!ids || !ids.length) fail('Belum ada soal untuk bagian ini.');
      const a = { id: uuid(), student_id: uid, kind: p_kind, mission_id: mission, region_id: region, quest: p_quest || null, day, question_ids: ids,
        started_at: nowIso(), finished_at: null, status: 'open', correct: 0, total: 0, stars: 0, passed: false, points_earned: 0, coins_earned: 0 };
      db.attempts.push(a);
      return { attempt_id: a.id, kind: p_kind, seconds: limit, questions: ids.map((id) => { const q = byId(D.questions, 'id', id);
        return { id: q.id, qtype: q.qtype, prompt: q.prompt, options: q.options, has_hint: q.hint != null }; }) };
    },

    use_hint({ p_attempt, p_question }) {
      const uid = requireStudent(); const a = db.attempts.find((x) => x.id === p_attempt && x.student_id === uid);
      if (!a || a.status !== 'open') fail('Percobaan tidak aktif.');
      if (!a.question_ids.includes(p_question)) fail('Soal tidak termasuk percobaan ini.');
      if (db.answers.some((x) => x.attempt_id === p_attempt && x.question_id === p_question)) fail('Soal sudah dijawab.');
      if (!db.hints.some((x) => x.attempt_id === p_attempt && x.question_id === p_question)) db.hints.push({ attempt_id: p_attempt, question_id: p_question });
      return byId(D.questions, 'id', p_question).hint || 'Baca soal pelan-pelan, lalu coba selesaikan langkah demi langkah.';
    },

    answer_question({ p_attempt, p_question, p_answer }) {
      const uid = requireStudent(); const a = db.attempts.find((x) => x.id === p_attempt && x.student_id === uid);
      if (!a) fail('Percobaan tidak ditemukan.');
      if (a.status !== 'open') fail('Percobaan sudah selesai.');
      if (!a.question_ids.includes(p_question)) fail('Soal tidak termasuk percobaan ini.');
      if (a.kind === 'boss' && Date.now() > Date.parse(a.started_at) + (rule('boss_seconds') + 15) * 1000) fail('Waktu Boss Battle sudah habis.');
      if (db.answers.some((x) => x.attempt_id === p_attempt && x.question_id === p_question)) fail('Soal ini sudah dijawab.');
      const q = byId(D.questions, 'id', p_question);
      const ok = norm(p_answer) === norm(q.answer);
      const hint = db.hints.some((x) => x.attempt_id === p_attempt && x.question_id === p_question);
      db.answers.push({ attempt_id: p_attempt, question_id: p_question, student_id: uid, given: String(p_answer).slice(0, 200), is_correct: ok, used_hint: hint, answered_at: nowIso() });
      const show = ok || a.kind !== 'daily';
      return { correct: ok, used_hint: hint, correct_answer: show ? q.answer : null, explanation: show ? q.explanation : null };
    },

    finish_attempt({ p_attempt }) {
      const uid = requireStudent(); const a = db.attempts.find((x) => x.id === p_attempt && x.student_id === uid);
      if (!a) fail('Percobaan tidak ditemukan.');
      if (a.status === 'finished') fail('Percobaan ini sudah selesai.');
      const total = a.question_ids.length, ans = db.answers.filter((x) => x.attempt_id === a.id);
      const correct = ans.filter((x) => x.is_correct).length, pct = Math.floor(correct * 100 / total);
      let stars = 0, passed = false, points = 0, coins = 0, first = false, regionDone = false, bossFirst = false, dailyAll = false, next = null;

      if (a.kind === 'mission' || a.kind === 'boss') {
        for (const r of ans.filter((x) => x.is_correct)) {
          if (award(uid, 'answer', rule('correct_points'), 0, 0, 'qc:' + r.question_id, a.id)) points += rule('correct_points');
          if (!r.used_hint && award(uid, 'bonus', rule('nohint_bonus'), 0, 0, 'qb:' + r.question_id, a.id)) points += rule('nohint_bonus');
        }
      }
      if (a.kind === 'mission') {
        const m = byId(D.missions, 'id', a.mission_id);
        stars = pct >= rule('star3_pct') ? 3 : pct >= rule('star2_pct') ? 2 : pct >= rule('star1_pct') ? 1 : 0;
        passed = stars >= 1;
        const prev = mp(uid, a.mission_id), old = prev ? prev.best_stars : 0;
        if (prev) { prev.attempts++; prev.best_stars = Math.max(prev.best_stars, stars); prev.best_pct = Math.max(prev.best_pct, pct); prev.completed = prev.completed || passed; if (!prev.completed_at && passed) prev.completed_at = nowIso(); }
        else db.mission_progress.push({ student_id: uid, mission_id: a.mission_id, best_stars: stars, best_pct: pct, attempts: 1, completed: passed, completed_at: passed ? nowIso() : null });
        if (Math.max(old, stars) > old) award(uid, 'stars', 0, 0, 0, null, a.id, 'Bintang misi', Math.max(old, stars) - old, 0);
        if (passed) {
          const pts = m.points_completion != null ? m.points_completion : rule('mission_points');
          const cn = m.coins_completion != null ? m.coins_completion : rule('coins_mission');
          if (award(uid, 'mission', pts, pts, cn, 'mission:' + m.id, a.id, m.title, 0, 1)) {
            first = true; points += pts; coins += cn;
            const done = db.mission_progress.filter((x) => x.student_id === uid && x.completed).length;
            if (done % 5 === 0 && award(uid, 'bonus_coins', 0, 0, rule('coins_5missions'), 'm5:' + done, a.id, 'Bonus 5 misi')) coins += rule('coins_5missions');
            const allDone = !D.missions.some((mm) => mm.region_id === m.region_id && mm.active && !(mp(uid, mm.id) || {}).completed);
            if (allDone && !db.region_progress.some((x) => x.student_id === uid && x.region_id === m.region_id)) {
              db.region_progress.push({ student_id: uid, region_id: m.region_id, completed_at: nowIso() });
              if (award(uid, 'region', rule('region_points'), rule('region_points'), rule('coins_region'), 'region:' + m.region_id, a.id, 'Wilayah selesai')) {
                regionDone = true; points += rule('region_points'); coins += rule('coins_region');
              }
            }
          }
        }
        const nx = D.missions.filter((x) => x.region_id === m.region_id && x.active && x.number > m.number).sort((p, q) => p.number - q.number)[0];
        next = nx ? nx.id : null;
      } else if (a.kind === 'boss') {
        passed = pct >= rule('boss_pass_pct');
        const prev = db.boss_progress.find((x) => x.student_id === uid && x.region_id === a.region_id);
        if (prev) { prev.attempts++; prev.best_pct = Math.max(prev.best_pct, pct); prev.passed = prev.passed || passed; if (!prev.passed_at && passed) prev.passed_at = nowIso(); }
        else db.boss_progress.push({ student_id: uid, region_id: a.region_id, passed, best_pct: pct, attempts: 1, passed_at: passed ? nowIso() : null });
        if (passed && award(uid, 'boss', rule('boss_points'), rule('boss_points'), rule('coins_boss'), 'boss:' + a.region_id, a.id, 'Boss Battle')) {
          bossFirst = true; points += rule('boss_points'); coins += rule('coins_boss');
        }
      } else if (a.kind === 'daily') {
        passed = a.quest === 'cepat' ? pct >= rule('cepat_pass_pct') : correct === total;
        const prev = db.daily_progress.find((x) => x.student_id === uid && x.day === a.day && x.quest === a.quest);
        if (prev) { prev.attempts++; prev.passed = prev.passed || passed; } else db.daily_progress.push({ student_id: uid, day: a.day, quest: a.quest, passed, attempts: 1 });
        if (passed && db.daily_progress.filter((x) => x.student_id === uid && x.day === a.day && x.passed).length >= 3) {
          if (award(uid, 'daily', rule('daily_points'), rule('daily_points'), rule('coins_daily'), 'daily:' + a.day, a.id, 'Misi harian lengkap')) {
            dailyAll = true; points += rule('daily_points'); coins += rule('coins_daily');
          }
        }
      }
      Object.assign(a, { status: 'finished', finished_at: nowIso(), correct, total, stars, passed, points_earned: points, coins_earned: coins });
      touchStreak(uid);
      const badges = checkBadges(uid);
      const xp = db.ledger.filter((l) => l.attempt_id === a.id).reduce((s, l) => s + l.xp, 0);
      return { kind: a.kind, correct, total, pct, stars, passed, points, xp, coins, first_completion: first, region_completed: regionDone, region_id: a.region_id,
        boss_first: bossFirst, daily_all: dailyAll, mission_id: a.mission_id, next_mission_id: next, new_badges: badges };
    },

    daily_status() {
      const uid = requireStudent(), day = todayJkt();
      return { day, quests: ['cepat', 'logika', 'cerita'].map((k) => { const d = db.daily_progress.find((x) => x.student_id === uid && x.day === day && x.quest === k);
        return { quest: k, passed: d ? d.passed : false, attempts: d ? d.attempts : 0 }; }),
        reward_claimed: db.ledger.some((l) => l.student_id === uid && l.ref_key === 'daily:' + day) };
    },

    buy_item({ p_item }) {
      const uid = requireStudent(), it = byId(D.shop_items, 'id', p_item);
      if (!it || !it.active) fail('Barang tidak ditemukan.');
      if (db.inventory.some((x) => x.student_id === uid && x.item_id === p_item)) fail('Kamu sudah punya barang ini.');
      if (db.profiles[uid].coins < it.price) fail('Koin belum cukup. Selesaikan misi untuk dapat koin!');
      award(uid, 'purchase', 0, 0, -it.price, 'buy:' + it.id, null, 'Beli ' + it.name);
      db.inventory.push({ student_id: uid, item_id: p_item, acquired_at: nowIso() });
      return { ok: true, item: it.id, price: it.price };
    },
    equip_item({ p_item }) {
      const uid = requireStudent(), it = byId(D.shop_items, 'id', p_item);
      if (!it || !db.inventory.some((x) => x.student_id === uid && x.item_id === p_item)) fail('Kamu belum memiliki barang ini.');
      const av = db.profiles[uid].avatar; av.equipped = av.equipped || {}; av.equipped[it.slot] = p_item; return clone(av);
    },
    unequip_slot({ p_slot }) {
      const uid = requireStudent();
      if (!['hat', 'outfit', 'accessory', 'gear', 'frame'].includes(p_slot)) fail('Slot tidak dikenal.');
      const av = db.profiles[uid].avatar; if (av.equipped) delete av.equipped[p_slot]; return clone(av);
    },
    set_avatar_base({ p_base }) {
      const uid = requireStudent();
      if (!['kucing', 'anjing', 'kelinci', 'rubah', 'panda', 'harimau', 'katak', 'singa'].includes(p_base)) fail('Karakter tidak tersedia.');
      db.profiles[uid].avatar.base = p_base; return clone(db.profiles[uid].avatar);
    },

    leaderboard({ p_period, p_metric, p_limit }) {
      if (!db.session) fail('Silakan masuk dulu.');
      if (!['points', 'xp', 'missions', 'stars', 'badges'].includes(p_metric)) fail('Metrik tidak dikenal.');
      const n = jkt(), y = n.getUTCFullYear(), mo = n.getUTCMonth(), d = n.getUTCDate();
      let start = -Infinity;
      if (p_period === 'daily') start = Date.UTC(y, mo, d) - 7 * 3600e3;
      else if (p_period === 'weekly') start = Date.UTC(y, mo, d - ((n.getUTCDay() + 6) % 7)) - 7 * 3600e3;
      else if (p_period === 'monthly') start = Date.UTC(y, mo, 1) - 7 * 3600e3;
      const rows = Object.values(db.profiles).filter((p) => p.active).map((p) => {
        let val;
        if (p_metric === 'badges') val = db.user_badges.filter((u) => u.student_id === p.id && Date.parse(u.earned_at) >= start).length;
        else { const f = p_metric === 'missions' ? 'missions' : p_metric; val = db.ledger.filter((l) => l.student_id === p.id && Date.parse(l.created_at) >= start).reduce((s, l) => s + l[f], 0); }
        const lv = D.levels.filter((l) => l.min_xp <= p.xp).reduce((m, l) => Math.max(m, l.level), 1);
        return { student_id: p.id, full_name: p.full_name, grade: p.grade, class_name: null, avatar: clone(p.avatar), level: lv, value: val, is_me: p.id === db.session };
      });
      rows.forEach((r) => { r.rank = 1 + rows.filter((o) => o.value > r.value).length; });
      rows.sort((a, b) => a.rank - b.rank || a.full_name.localeCompare(b.full_name));
      return rows.slice(0, Math.max(1, Math.min(p_limit || 100, 500)));
    }
  };

  function checkBadges(uid) {
    const out = [], p = db.profiles[uid];
    for (const b of D.badges.filter((x) => x.active)) {
      if (db.user_badges.some((u) => u.student_id === uid && u.badge_code === b.code)) continue;
      let ok = false, n;
      switch (b.criteria) {
        case 'region_missions': n = db.mission_progress.filter((x) => x.student_id === uid && x.completed && (byId(D.missions, 'id', x.mission_id) || {}).region_id === b.region_id).length; ok = n >= b.threshold; break;
        case 'region_min_stars': { const ms = D.missions.filter((m) => m.region_id === b.region_id && m.active); ok = ms.length > 0 && ms.every((m) => ((mp(uid, m.id) || {}).best_stars || 0) >= b.threshold); break; }
        case 'regions_done': ok = db.region_progress.filter((x) => x.student_id === uid).length >= b.threshold; break;
        case 'daily_cepat': ok = db.daily_progress.filter((x) => x.student_id === uid && x.quest === 'cepat' && x.passed).length >= b.threshold; break;
        case 'topic_correct': { const s = new Set(db.answers.filter((x) => x.student_id === uid && x.is_correct && (byId(D.questions, 'id', x.question_id) || {}).topic === b.topic).map((x) => x.question_id)); ok = s.size >= b.threshold; break; }
        case 'streak': ok = p.best_streak >= b.threshold; break;
        case 'daily_full_days': { const c = {}; db.daily_progress.filter((x) => x.student_id === uid && x.passed).forEach((x) => { c[x.day] = (c[x.day] || 0) + 1; }); ok = Object.values(c).filter((v) => v >= 3).length >= b.threshold; break; }
        case 'boss_region': ok = db.boss_progress.some((x) => x.student_id === uid && x.region_id === b.region_id && x.passed); break;
        case 'stars_total': ok = p.stars_total >= b.threshold; break;
        default: break;
      }
      if (ok) { db.user_badges.push({ student_id: uid, badge_code: b.code, earned_at: nowIso() }); out.push({ code: b.code, name: b.name, emoji: b.emoji }); }
    }
    return out;
  }

  // ---------- tabel (hanya-baca untuk siswa) ----------
  function table(name) {
    const me = db.session;
    switch (name) {
      case 'profiles': return Object.values(db.profiles).filter((p) => p.id === me);
      case 'classes': return [];
      case 'regions': return D.regions; case 'missions': return D.missions; case 'badges': return D.badges; case 'levels': return D.levels;
      case 'game_rules': return D.game_rules; case 'shop_items': return D.shop_items;
      case 'mission_progress': case 'boss_progress': case 'region_progress': case 'user_badges': case 'inventory': case 'attempts': case 'point_ledger':
        return (name === 'point_ledger' ? db.ledger : db[name]).filter((x) => x.student_id === me);
      default: fail('Tabel tidak tersedia.');
    }
  }
  const cmp = (a, b) => (a == null ? (b == null ? 0 : -1) : b == null ? 1 : a < b ? -1 : a > b ? 1 : 0);
  function builder(t) {
    const b = { filters: [], order: [], limit: null, single: false, write: false };
    const api = {
      select() { return api; }, insert() { b.write = true; return api; }, update() { b.write = true; return api; }, delete() { b.write = true; return api; },
      eq(c, v) { b.filters.push([c, v]); return api; }, order(c, o) { b.order.push([c, !(o && o.ascending === false)]); return api; },
      limit(n) { b.limit = n; return api; }, single() { b.single = true; return api; },
      then(res, rej) {
        return Promise.resolve().then(() => {
          try {
            if (b.write) fail('Perubahan data langsung tidak diizinkan.');
            let rows = clone(table(t)).filter((r) => b.filters.every(([c, v]) => r[c] === v));
            b.order.slice().reverse().forEach(([c, asc]) => { rows.sort((x, y) => (asc ? 1 : -1) * cmp(x[c], y[c])); });
            if (b.limit) rows = rows.slice(0, b.limit);
            if (b.single) { if (rows.length !== 1) fail('JSON object requested, multiple (or no) rows returned'); return { data: rows[0], error: null }; }
            return { data: rows, error: null };
          } catch (e) { return { data: null, error: { message: e.message } }; }
        }).then(res, rej);
      }
    };
    return api;
  }

  // ---------- klien ----------
  const listeners = [];
  const emit = (ev, s) => listeners.forEach((f) => { try { f(ev, s); } catch (e) { /* abaikan */ } });
  const sess = () => (db.session ? { user: { id: db.session }, access_token: 'lokal' } : null);

  const client = {
    auth: {
      async signInWithPassword({ email, password }) {
        const u = db.users.find((x) => x.username === String(email).split('@')[0].toLowerCase());
        if (!u || u.hash !== hash(u.id + ':' + password)) return { data: null, error: { message: 'Invalid login credentials' } };
        db.session = u.id; save(); emit('SIGNED_IN', sess()); return { data: { session: sess() }, error: null };
      },
      async signUp({ email, password, options }) {
        const username = String(email).split('@')[0].toLowerCase(), meta = (options && options.data) || {};
        if (String(password).length < 6) return { data: null, error: { message: 'Password should be at least 6 characters' } };
        if (db.users.some((x) => x.username === username)) return { data: null, error: { message: 'User already registered' } };
        if (meta.want_role === 'teacher') return { data: null, error: { message: 'Database error saving new user' } };
        const id = uuid();
        db.users.push({ id, username, hash: hash(id + ':' + password) });
        db.profiles[id] = { id, username, full_name: String(meta.full_name || username).slice(0, 40), role: 'student', grade: 1, class_id: null,
          avatar: { base: 'kucing', equipped: {} }, points: 0, xp: 0, coins: 0, stars_total: 0, missions_done: 0, streak: 0, best_streak: 0,
          last_play_date: null, active: true, created_at: nowIso() };
        db.session = id; save();
        return { data: { user: { id }, session: sess() }, error: null };
      },
      async signOut() { db.session = null; save(); emit('SIGNED_OUT', null); return { error: null }; },
      async getSession() { return { data: { session: sess() } }; },
      onAuthStateChange(cb) { listeners.push(cb); return { data: { subscription: {} } }; }
    },
    async rpc(fn, args) {
      try { if (!RPC[fn]) fail('Fungsi tidak tersedia.'); const r = RPC[fn](args || {}); save(); return { data: r === undefined ? null : clone(r), error: null }; }
      catch (e) { save(); return { data: null, error: { message: e.message } }; }
    },
    from: (t) => builder(t)
  };

  window.MQClient = { create: () => client };
  window.MQLocal = {
    storageOk: () => !memOnly,
    backup() { return JSON.stringify(db); },
    restore(text) {
      let d; try { d = JSON.parse(text); } catch (e) { throw new Error('Berkas cadangan tidak terbaca.'); }
      if (!d || d.v !== 1 || !Array.isArray(d.users) || typeof d.profiles !== 'object') throw new Error('Berkas ini bukan cadangan MathQuest Deha.');
      d.session = null; db = d; save();
    }
  };
})();
