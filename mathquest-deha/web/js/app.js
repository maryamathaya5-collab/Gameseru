/* MathQuest Deha — aplikasi siswa: masuk, peta, misi, kuis, harian, peringkat, toko, profil. */
(function () {
  const MQ = window.MQ, h = MQ.h;
  const LOCAL = (window.MQ_CONFIG || {}).MODE === 'local';   // versi lokal: tanpa server, data di perangkat ini

  // Cadangan data (hanya versi lokal): data tersimpan di browser, jadi perlu bisa disimpan ke berkas.
  function backupCard() {
    if (!LOCAL) return null;
    const msg = h('div', { class: 'muted' });
    const file = h('input', { type: 'file', accept: '.json,application/json', style: { display: 'none' } });
    file.addEventListener('change', async () => {
      const f = file.files[0]; if (!f) return;
      try { window.MQLocal.restore(await f.text()); location.hash = '#/login'; location.reload(); }
      catch (e) { msg.textContent = e.message; msg.className = 'err'; }
    });
    const save = () => {
      const a = h('a', { href: URL.createObjectURL(new Blob([window.MQLocal.backup()], { type: 'application/json' })), download: 'cadangan-mathquest-' + new Date().toISOString().slice(0, 10) + '.json' });
      document.body.appendChild(a); a.click(); a.remove(); msg.textContent = 'Cadangan tersimpan di folder Unduhan.'; msg.className = 'pos';
    };
    // Cadangan lewat teks: berfungsi juga di tempat yang memblokir unduhan berkas.
    const area = h('textarea', { id: 'mq-backup-text', rows: 4, spellcheck: 'false', placeholder: 'Teks cadangan muncul di sini. Untuk memulihkan, tempel teks cadangan di sini.', style: { width: '100%', fontSize: '.8rem' } });
    const showText = () => { area.value = window.MQLocal.backup(); area.select(); msg.textContent = 'Teks cadangan siap. Tekan Salin lalu simpan di catatan/WhatsApp.'; msg.className = 'pos'; };
    const copy = async () => { try { await navigator.clipboard.writeText(area.value); msg.textContent = 'Tersalin.'; msg.className = 'pos'; } catch (e) { area.select(); msg.textContent = 'Teks sudah terpilih. Salin dengan Ctrl+C / tahan lalu Salin.'; } };
    const restoreText = () => { try { window.MQLocal.restore(area.value); location.hash = '#/login'; location.reload(); } catch (e) { msg.textContent = e.message; msg.className = 'err'; } };
    return h('div', { class: 'card' }, h('h3', null, '💾 Cadangan data'),
      h('p', { class: 'muted' }, 'Data permainan tersimpan di browser ini saja. Simpan cadangan secara berkala supaya tidak hilang, atau untuk pindah ke perangkat lain.'),
      h('div', { class: 'row' }, h('button', { class: 'btn small orange', type: 'button', onclick: save }, 'Simpan cadangan'),
        h('button', { class: 'btn small ghost', type: 'button', onclick: () => file.click() }, 'Pulihkan dari berkas'), file),
      h('div', { class: 'row' }, h('button', { class: 'btn small ghost', type: 'button', onclick: showText }, 'Tampilkan teks cadangan'),
        h('button', { class: 'btn small ghost', type: 'button', onclick: copy }, 'Salin'), h('button', { class: 'btn small ghost', type: 'button', onclick: restoreText }, 'Pulihkan dari teks')),
      area, msg);
  }
  MQ.S = { regions: [], missions: [], badges: [], levels: [], rules: {}, shop: [] };
  MQ.me = null; MQ.prog = null;
  const app = () => document.getElementById('app');
  const BOSS = { 1: '👑', 2: '🐉', 3: '🗻', 4: '🧙' };
  const KIND = { mission: 'Misi', boss: 'Boss Battle', daily: 'Tantangan harian' };
  const QUEST = {
    cepat: { em: '⚡', name: 'Hitung Cepat', desc: 'Jawab 5 soal hitung dengan cepat dan tepat.' },
    logika: { em: '🧩', name: 'Teka-teki Logika', desc: 'Pecahkan 1 teka-teki logika.' },
    cerita: { em: '📖', name: 'Soal Cerita', desc: 'Selesaikan 1 soal cerita sehari-hari.' }
  };
  let timer = null;
  const stopTimer = () => { if (timer) { clearInterval(timer); timer = null; } };

  /* ---------- level ---------- */
  MQ.levelInfo = function (xp) {
    const L = MQ.S.levels; let cur = L[0];
    for (const l of L) if (xp >= l.min_xp) cur = l;
    const next = L.find((l) => l.min_xp > xp);
    const pct = next ? Math.max(0, Math.min(100, Math.round((xp - cur.min_xp) / (next.min_xp - cur.min_xp) * 100))) : 100;
    return { cur, next, pct };
  };

  /* ---------- boot & sesi ---------- */
  MQ.boot = async function () {
    if (!MQ.configured) {
      MQ.clear(app()).appendChild(h('div', { class: 'card authcard' }, h('h2', null, 'Hampir siap!'),
        h('p', null, 'Aplikasi belum dihubungkan ke server. Periksa berkas ', h('b', null, 'web/config.js'), ' (isi API_URL, atau kosongkan jika web disajikan oleh server yang sama).'),
        h('p', { class: 'muted' }, 'Panduan lengkap ada di README.md.')));
      return;
    }
    window.addEventListener('hashchange', route);
    MQ.api.onAuth((ev) => { if (ev === 'SIGNED_OUT') { MQ.me = null; MQ.prog = null; stopTimer(); if (location.hash !== '#/') location.hash = '#/'; else renderAuth(); } });
    let s = null;
    try { s = await MQ.api.session(); } catch (e) { /* tampil halaman masuk */ }
    if (!s) return renderAuth();
    await afterLogin(s.user.id);
  };

  async function afterLogin(uid) {
    MQ.clear(app()).appendChild(h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐'), h('br'), 'Memuat petualangan…'));
    try {
      MQ.me = await MQ.api.me(uid);
      MQ.S = await MQ.api.loadStatic();
      if (MQ.me.role === 'student') MQ.prog = await MQ.api.loadProgress(uid);
    } catch (e) { MQ.toast(e.message, 'bad'); return renderAuth(); }
    if (location.hash === '' || location.hash === '#/login') location.hash = MQ.me.role === 'teacher' ? '#/guru' : '#/';
    route();
  }
  async function refreshMe() {
    MQ.me = await MQ.api.me(MQ.me.id);
    MQ.prog = await MQ.api.loadProgress(MQ.me.id);
  }
  MQ.refreshMe = refreshMe;

  /* ---------- halaman masuk / daftar ---------- */
  function renderAuth() {
    stopTimer();
    let mode = 'masuk';
    const box = h('div');
    const draw = () => {
      MQ.clear(box);
      const err = h('div', { class: 'err', role: 'alert' });
      const f = (label, name, type, extra) => h('label', { class: 'field' }, h('span', null, label), h('input', Object.assign({ name, type: type || 'text', required: true, autocomplete: 'off' }, extra || {})));
      let fields, submit;
      if (mode === 'masuk') {
        fields = [f(LOCAL ? 'Nama pengguna' : 'Nama pengguna (guru: email)', 'id', 'text', { autocapitalize: 'none', autocomplete: 'username' }), f('Kata sandi', 'pw', 'password', { autocomplete: 'current-password' })];
        submit = async (v) => { await MQ.api.signIn(v.id, v.pw); };
      } else if (mode === 'siswa') {
        fields = [f('Nama kamu', 'name', 'text', { maxlength: 40 }), f('Nama pengguna (huruf kecil/angka)', 'u', 'text', { autocapitalize: 'none', maxlength: 20 }),
          f('Kata sandi (min. 6 karakter)', 'pw', 'password', { minlength: 6, autocomplete: 'new-password' })].concat(LOCAL ? [] : [f('Kode kelas dari guru', 'code', 'text', { maxlength: 12, autocapitalize: 'characters' })]);
        submit = async (v) => {
          const r = await MQ.api.signUpStudent({ username: v.u, password: v.pw, fullName: v.name, classCode: v.code || '' });
          if (!r.data.session) throw new Error('Akun dibuat, tetapi belum bisa masuk otomatis. Coba masuk lagi.');
        };
      } else {
        fields = [f('Nama guru', 'name'), f('Email', 'email', 'email', { autocapitalize: 'none' }), f('Kata sandi (min. 6 karakter)', 'pw', 'password', { minlength: 6, autocomplete: 'new-password' }), f('Kode guru', 'tcode', 'password')];
        submit = async (v) => {
          const r = await MQ.api.signUpTeacher({ email: v.email, password: v.pw, fullName: v.name, teacherCode: v.tcode });
          if (!r.session) throw new Error('Akun dibuat. Cek email untuk konfirmasi, lalu masuk.');
        };
      }
      const btn = h('button', { class: 'btn green', type: 'submit', style: { width: '100%' } }, mode === 'masuk' ? 'Masuk' : 'Daftar');
      const form = h('form', { novalidate: false }, fields, err, btn);
      form.addEventListener('submit', async (e) => {
        e.preventDefault(); err.textContent = ''; btn.disabled = true;
        const v = Object.fromEntries(new FormData(form).entries());
        try {
          await submit(v);
          const s = await MQ.api.session();
          if (s) { MQ.sfx.win(); await afterLogin(s.user.id); }
        } catch (ex) { err.textContent = ex.message; btn.disabled = false; }
      });
      const tab = (id, label) => h('button', { class: 'tab', type: 'button', 'aria-selected': String(mode === id), onclick: () => { mode = id; draw(); } }, label);
      box.appendChild(h('div', { class: 'tabs' }, tab('masuk', 'Masuk'), tab('siswa', LOCAL ? 'Daftar pemain baru' : 'Daftar siswa'), LOCAL ? null : tab('guru', 'Daftar guru')));
      box.appendChild(form);
    };
    draw();
    MQ.clear(app()).appendChild(h('div', null,
      h('div', { class: 'hero' }, h('h1', { class: 'logo' }, 'MathQuest ', h('span', null, 'Deha')), h('p', null, 'Kumpulkan Poin, Taklukkan Tantangan, Jadilah Master Matematika!')),
      h('div', { class: 'card authcard' }, box), backupCard()));
  }

  /* ---------- router ---------- */
  async function route() {
    stopTimer();
    if (!MQ.me) return renderAuth();
    const parts = (location.hash.replace(/^#\/?/, '') || '').split('/');
    if (MQ.me.role === 'teacher') return MQ.teacher.render(parts[0] === 'guru' ? (parts[1] || 'ringkasan') : 'ringkasan');
    const v = parts[0] || 'peta';
    const views = { peta: viewHome, region: () => viewRegion(+parts[1]), harian: viewDaily, rank: viewRank, toko: viewShop, profil: viewProfile };
    await show(v, views[v] || viewHome);
  }
  async function show(active, builder) {
    const holder = h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐'), h('br'), 'Sebentar ya…');
    MQ.clear(app()).appendChild(holder);
    let content;
    try { content = await builder(); } catch (e) { content = h('div', { class: 'card' }, h('h2', null, 'Ups, ada masalah'), h('p', { class: 'err' }, e.message), h('button', { class: 'btn', onclick: route }, 'Coba lagi')); }
    MQ.clear(app()).appendChild(shell(active === 'region' ? 'peta' : active, content));
    window.scrollTo(0, 0);
  }

  function shell(active, content) {
    const me = MQ.me, li = MQ.levelInfo(me.xp);
    const nav = (id, em, label) => h('button', { 'aria-current': active === id ? 'page' : null, onclick: () => { MQ.sfx.click(); location.hash = '#/' + (id === 'peta' ? '' : id); } }, h('b', null, em), label);
    return h('div', null,
      h('div', { class: 'topbar' },
        h('button', { class: 'me', onclick: () => { location.hash = '#/profil'; }, 'aria-label': 'Buka profil' },
          MQ.avatar(me.avatar, 58),
          h('div', { class: 'me-info' },
            h('div', { class: 'me-name' }, me.full_name),
            h('div', { class: 'xpbar', role: 'progressbar', 'aria-valuenow': li.pct, 'aria-valuemin': 0, 'aria-valuemax': 100 }, h('i', { style: { width: li.pct + '%' } })),
            h('div', { class: 'xplabel' }, `Level ${li.cur.level} · ${li.cur.name}` + (li.next ? ` · ${MQ.fmt(me.xp)}/${MQ.fmt(li.next.min_xp)} XP` : ` · ${MQ.fmt(me.xp)} XP`)))),
        h('span', { class: 'chip gold', title: 'Koin' }, '🪙 ', MQ.fmt(me.coins)),
        h('span', { class: 'chip green', title: 'Poin' }, '⭐ ', MQ.fmt(me.points)),
        h('button', { class: 'btn small ghost', 'aria-label': MQ.muted ? 'Nyalakan suara' : 'Matikan suara', onclick: (e) => { const m = MQ.toggleMute(); e.currentTarget.textContent = m ? '🔇' : '🔊'; if (!m) MQ.sfx.click(); } }, MQ.muted ? '🔇' : '🔊')),
      content,
      h('nav', { class: 'nav', 'aria-label': 'Menu utama' }, nav('peta', '🗺️', 'Peta'), nav('harian', '📅', 'Harian'), nav('rank', '🏆', 'Peringkat'), nav('toko', '🛍️', 'Toko'), nav('profil', '🧒', 'Profil')));
  }

  /* ---------- helper progres ---------- */
  const missionsOf = (rid) => MQ.S.missions.filter((m) => m.region_id === rid).sort((a, b) => a.number - b.number);
  const doneOf = (m) => !!(MQ.prog.mission[m.id] && MQ.prog.mission[m.id].completed);
  const starsOf = (m) => (MQ.prog.mission[m.id] ? MQ.prog.mission[m.id].best_stars : 0);
  function regionStat(rid) {
    const ms = missionsOf(rid); const done = ms.filter(doneOf).length;
    return { total: ms.length, done, stars: ms.reduce((a, m) => a + starsOf(m), 0), maxStars: ms.length * 3, cleared: !!MQ.prog.region[rid] };
  }
  function nextMission() {
    for (const r of MQ.S.regions) for (const m of missionsOf(r.id)) if (!doneOf(m)) return m;
    return null;
  }

  /* ---------- PETA ---------- */
  async function viewHome() {
    await refreshMe();
    const rs = MQ.S.regions, n = rs.length, H = n * 196 + 60;
    const xs = rs.map((_, i) => (i % 2 === 0 ? 27 : 73));
    let d = '';
    rs.forEach((r, i) => {
      const y = 40 + i * 196 + 90;
      if (i === 0) d += `M ${xs[0]} ${y - 90}  L ${xs[0]} ${y} `;
      else { const py = 40 + (i - 1) * 196 + 90, my = (py + y) / 2; d += `C ${xs[i - 1]} ${my}, ${xs[i]} ${my}, ${xs[i]} ${y} `; }
    });
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', `0 0 100 ${H}`); svg.setAttribute('preserveAspectRatio', 'none'); svg.setAttribute('aria-hidden', 'true');
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path'); path.setAttribute('d', d); path.setAttribute('class', 'trail'); svg.appendChild(path);
    const world = h('div', { class: 'world', style: { '--n': n } }, svg);
    rs.forEach((r, i) => {
      const st = regionStat(r.id);
      world.appendChild(h('button', { class: 'region' + (st.cleared ? ' done' : ''), style: { left: xs[i] + '%', top: (40 + i * 196) + 'px' }, onclick: () => { MQ.sfx.click(); location.hash = '#/region/' + r.id; } },
        st.cleared && h('span', { class: 'crown' }, '👑'),
        h('div', { class: 'ico', style: { background: r.color } }, r.emoji),
        h('h3', null, r.name), h('small', null, r.topics),
        h('div', { class: 'meter' }, h('i', { style: { width: (st.done / st.total * 100) + '%' } })),
        h('div', { class: 'rstat' }, h('span', null, `${st.done}/${st.total} misi`), h('span', null, `⭐ ${st.stars}/${st.maxStars}`))));
    });
    const nm = nextMission();
    return h('div', null,
      h('div', { class: 'card gold row space' },
        h('div', { class: 'grow' }, h('h2', { style: { margin: 0 } }, nm ? 'Lanjutkan petualanganmu!' : 'Kamu menaklukkan semua wilayah! 👑'),
          h('div', { class: 'muted' }, nm ? `Berikutnya: ${nm.title}` : 'Ulangi misi untuk mendapat bintang lebih banyak.')),
        nm && h('button', { class: 'btn orange', onclick: () => { location.hash = '#/region/' + nm.region_id; } }, 'Ayo main ▶')),
      world);
  }

  /* ---------- WILAYAH ---------- */
  async function viewRegion(rid) {
    await refreshMe();
    const r = MQ.S.regions.find((x) => x.id === rid); if (!r) { location.hash = '#/'; return h('div'); }
    const ms = missionsOf(rid), st = regionStat(rid), N = ms.length + 1, STEP = 140, H = N * STEP + 90;
    const pos = (i) => ({ x: 50 + 28 * Math.sin(i * 1.05), y: 10 + i * STEP });
    let d = '';
    for (let i = 0; i < N; i++) { const p = pos(i), q = i ? pos(i - 1) : null; const y = p.y + 36; d += i === 0 ? `M ${p.x} ${y} ` : `C ${q.x} ${q.y + 36 + 50}, ${p.x} ${y - 50}, ${p.x} ${y} `; }
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', `0 0 100 ${H}`); svg.setAttribute('preserveAspectRatio', 'none'); svg.setAttribute('aria-hidden', 'true');
    const pth = document.createElementNS('http://www.w3.org/2000/svg', 'path'); pth.setAttribute('d', d); pth.setAttribute('class', 'trail'); svg.appendChild(pth);
    const path = h('div', { class: 'path', style: { '--n': N } }, svg);
    let first = null;
    ms.forEach((m, i) => {
      const done = doneOf(m), open = i === 0 || doneOf(ms[i - 1]), p = pos(i);
      const now = open && !done; if (now && !first) first = m.id;
      path.appendChild(h('button', { class: 'node' + (done ? ' done' : open ? '' : ' lock') + (now ? ' now' : ''), 'data-mission': m.id, style: { left: p.x + '%', top: p.y + 'px' }, title: m.title, 'aria-label': `Misi ${m.number}: ${m.title}` + (open ? '' : ' (terkunci)'),
        onclick: () => open ? missionIntro(m, r) : (MQ.sfx.wrong(), MQ.toast('Selesaikan misi sebelumnya dulu ya! 🔒')) },
        h('span', { class: 'disc' }, open ? String(m.number) : '🔒'), h('span', { class: 'stars' }, done ? MQ.stars(starsOf(m)) : ''), h('span', { class: 'label' }, m.title)));
    });
    const bp = pos(ms.length), bossPassed = !!(MQ.prog.boss[rid] && MQ.prog.boss[rid].passed);
    path.appendChild(h('button', { class: 'node boss' + (st.cleared ? (bossPassed ? ' done' : ' now') : ' lock'), 'data-boss': rid, style: { left: bp.x + '%', top: bp.y + 'px' },
      onclick: () => st.cleared ? bossIntro(r) : (MQ.sfx.wrong(), MQ.toast('Selesaikan semua 10 misi untuk membuka Boss Battle! 🔒')) },
      h('span', { class: 'disc' }, st.cleared ? BOSS[rid] || '👹' : '🔒'), h('span', { class: 'stars' }, bossPassed ? '✅ Dikalahkan' : ''), h('span', { class: 'label' }, 'Boss Battle')));
    return h('div', null,
      h('div', { class: 'row', style: { marginBottom: '12px' } }, h('button', { class: 'btn small ghost', onclick: () => { location.hash = '#/'; } }, '◀ Peta'),
        h('h2', { style: { margin: 0 } }, r.emoji + ' ' + r.name), h('span', { class: 'chip green' }, `${st.done}/${st.total} misi`), h('span', { class: 'chip gold' }, `⭐ ${st.stars}/${st.maxStars}`)),
      h('p', { class: 'muted' }, r.topics), path);
  }

  function missionIntro(m, r) {
    const pr = MQ.prog.mission[m.id], R = MQ.S.rules;
    const pts = m.points_completion != null ? m.points_completion : R.mission_points, cn = m.coins_completion != null ? m.coins_completion : R.coins_mission;
    const mdl = MQ.modal({
      title: `Misi ${m.number}: ${m.title}`,
      body: h('div', null, h('p', null, m.description || ''),
        h('div', { class: 'row', style: { marginBottom: '12px' } }, h('span', { class: 'chip green' }, `⭐ +${pts} poin`), h('span', { class: 'chip gold' }, `🪙 +${cn} koin`), pr && pr.completed && h('span', { class: 'chip' }, 'Terbaik: ' + MQ.stars(pr.best_stars))),
        h('p', { class: 'muted' }, 'Bintang: 90% benar = ⭐⭐⭐, 70% = ⭐⭐, 50% = ⭐. Boleh diulang kapan saja!'),
        h('div', { class: 'row' }, h('button', { class: 'btn green', onclick: () => { mdl.close(); startQuiz({ kind: 'mission', ref: m.id, title: m.title, region: r }); } }, pr && pr.completed ? 'Main lagi ▶' : 'Mulai misi ▶'), h('button', { class: 'btn ghost', onclick: () => mdl.close() }, 'Nanti')))
    });
  }
  function bossIntro(r) {
    const R = MQ.S.rules, mdl = MQ.modal({
      title: `Boss Battle: ${r.name}`,
      body: h('div', null, h('p', null, `10 soal campuran, waktu ${Math.round(R.boss_seconds / 60)} menit. Kalahkan bosnya dengan jawaban benar minimal ${R.boss_pass_pct}%!`),
        h('div', { class: 'row', style: { marginBottom: '12px' } }, h('span', { class: 'chip green' }, `⭐ +${R.boss_points} poin`), h('span', { class: 'chip gold' }, `🪙 +${R.coins_boss} koin`), h('span', { class: 'chip orange' }, '🏅 Badge wilayah')),
        h('div', { class: 'row' }, h('button', { class: 'btn orange', onclick: () => { mdl.close(); startQuiz({ kind: 'boss', ref: r.id, title: 'Boss Battle', region: r }); } }, 'Lawan bos! ⚔️'), h('button', { class: 'btn ghost', onclick: () => mdl.close() }, 'Nanti')))
    });
  }

  /* ---------- KUIS ---------- */
  async function startQuiz(o) {
    let data;
    stopTimer();
    if (MQ.warmup && !MQ.warmSkip) await MQ.warmup(app(), o);   // mini-game pemanasan dulu, baru soal
    try { data = await MQ.api.rpc('start_attempt', { p_kind: o.kind, p_ref: o.ref == null ? null : o.ref, p_quest: o.quest || null }); }
    catch (e) { MQ.toast(e.message, 'bad'); return; }
    const st = { o, id: data.attempt_id, qs: data.questions, i: 0, busy: false, hint: {}, secs: data.seconds || 0, levelBefore: MQ.levelInfo(MQ.me.xp).cur.level };
    const back = () => { location.hash = o.kind === 'daily' ? '#/harian' : '#/region/' + (o.region ? o.region.id : ''); route(); };
    st.back = back;
    stopTimer();
    MQ.clear(app());
    st.root = h('div'); app().appendChild(st.root);
    if (st.secs) {
      st.left = st.secs;
      timer = setInterval(() => {
        st.left--; const t = document.getElementById('mq-timer');
        if (t) { t.textContent = `⏱ ${Math.floor(st.left / 60)}:${String(Math.max(0, st.left % 60)).padStart(2, '0')}`; t.classList.toggle('low', st.left <= 60); }
        if (st.left <= 10 && st.left > 0) MQ.sfx.tick();
        if (st.left <= 0) { stopTimer(); MQ.toast('Waktu habis!', 'bad'); finishQuiz(st); }
      }, 1000);
    }
    drawQuestion(st);
  }

  function drawQuestion(st) {
    const q = st.qs[st.i], total = st.qs.length, root = MQ.clear(st.root);
    const answer = async (val, btnEl) => {
      if (st.busy) return; st.busy = true;
      let res;
      try { res = await MQ.api.rpc('answer_question', { p_attempt: st.id, p_question: q.id, p_answer: String(val) }); }
      catch (e) { MQ.toast(e.message, 'bad'); st.busy = false; if (/Waktu|selesai/i.test(e.message)) finishQuiz(st); return; }
      (res.correct ? MQ.sfx.correct : MQ.sfx.wrong)();
      if (res.correct) { MQ.confetti(14); }
      root.querySelectorAll('.opt').forEach((b) => { b.disabled = true; if (res.correct_answer != null && b.dataset.v === String(res.correct_answer)) b.classList.add('right'); });
      if (btnEl && !res.correct) btnEl.classList.add('wrong');
      if (btnEl && res.correct) btnEl.classList.add('right');
      const inp = root.querySelector('.inputrow input'); if (inp) { inp.disabled = true; root.querySelector('.inputrow button').disabled = true; }
      const last = st.i === total - 1;
      const showAns = !res.correct && res.correct_answer != null;
      root.querySelector('.fbslot').appendChild(h('div', { class: 'feedback ' + (res.correct ? 'ok' : 'no') },
        h('h3', null, res.correct ? 'Benar! 🎉' : 'Belum tepat 🙂'),
        showAns && h('div', null, `Jawaban yang benar: ${res.correct_answer}`),
        res.explanation && h('div', null, res.explanation),
        !res.correct && res.correct_answer == null && h('div', null, 'Jangan menyerah, coba lagi lain kali!'),
        h('div', { style: { marginTop: '10px' } }, h('button', { class: 'btn green', autofocus: true, onclick: () => { MQ.sfx.click(); if (last) finishQuiz(st); else { st.i++; st.busy = false; drawQuestion(st); } } }, last ? 'Lihat hasil 🏁' : 'Lanjut ▶'))));
      const hb = root.querySelector('.hintbtn'); if (hb) hb.remove();
      root.querySelector('.fbslot .btn').focus();
    };
    const body = h('div', { class: 'card qcard' }, h('div', { class: 'qprompt' }, q.prompt));
    if (q.qtype === 'choice') {
      body.appendChild(h('div', { class: 'opts' }, (q.options || []).map((o) => h('button', { class: 'opt', 'data-v': o, onclick: (e) => answer(o, e.currentTarget) }, o))));
    } else {
      const inp = h('input', { type: 'text', inputmode: 'numeric', autocomplete: 'off', 'aria-label': 'Jawabanmu', maxlength: 12 });
      const go = h('button', { class: 'btn green', onclick: () => { if (inp.value.trim()) answer(inp.value.trim()); } }, 'Jawab');
      inp.addEventListener('keydown', (e) => { if (e.key === 'Enter' && inp.value.trim()) answer(inp.value.trim()); });
      body.appendChild(h('div', { class: 'inputrow' }, inp, go)); setTimeout(() => inp.focus(), 50);
    }
    const hintSlot = h('div');
    if (q.has_hint) {
      body.appendChild(h('div', { style: { marginTop: '14px' } }, h('button', { class: 'btn small ghost hintbtn', onclick: async (e) => {
        const b = e.currentTarget; b.disabled = true;
        try { const t = await MQ.api.rpc('use_hint', { p_attempt: st.id, p_question: q.id }); MQ.clear(hintSlot).appendChild(h('div', { class: 'hintbox' }, '💡 ' + t, h('div', { class: 'muted', style: { fontSize: '.85rem' } }, 'Bonus “tanpa bantuan” untuk soal ini hilang.'))); } catch (ex) { MQ.toast(ex.message, 'bad'); }
      } }, '💡 Petunjuk'), hintSlot));
    }
    body.appendChild(h('div', { class: 'fbslot' }));
    root.appendChild(h('div', { class: 'quiz-top' },
      h('button', { class: 'btn small ghost', 'aria-label': 'Keluar dari soal', onclick: async () => { if (await MQ.confirm('Keluar dari permainan? Jawaban yang sudah masuk tetap tersimpan, tetapi hasil belum dihitung.', 'Keluar')) { stopTimer(); st.back(); } } }, '✖'),
      h('div', { class: 'pbar', role: 'progressbar', 'aria-valuenow': st.i, 'aria-valuemax': total }, h('i', { style: { width: (st.i / total * 100) + '%' } })),
      h('span', { class: 'chip' }, `${st.i + 1}/${total}`),
      st.secs ? h('span', { class: 'timer', id: 'mq-timer' }, `⏱ ${Math.floor(st.left / 60)}:${String(st.left % 60).padStart(2, '0')}`) : null));
    root.appendChild(body);
    window.scrollTo(0, 0);
  }

  async function finishQuiz(st) {
    if (st.finishing) return; st.finishing = true; stopTimer();
    MQ.clear(st.root).appendChild(h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐'), h('br'), 'Menghitung hasilmu…'));
    let res;
    try { res = await MQ.api.rpc('finish_attempt', { p_attempt: st.id }); }
    catch (e) { MQ.toast(e.message, 'bad'); return st.back(); }
    await refreshMe();
    showResult(st, res);
  }

  async function showResult(st, res) {
    const o = st.o, root = MQ.clear(st.root || app());
    const levelAfter = MQ.levelInfo(MQ.me.xp), leveled = levelAfter.cur.level > st.levelBefore;
    const title = res.kind === 'mission' ? (res.passed ? 'Misi selesai! 🎉' : 'Belum lulus, ayo coba lagi!')
      : res.kind === 'boss' ? (res.passed ? 'Bos dikalahkan! ⚔️🏅' : 'Bos masih kuat. Latihan lagi, ya!')
        : (res.passed ? 'Tantangan berhasil! 🌟' : 'Coba lagi, kamu pasti bisa!');
    const starsEl = h('div', { class: 'bigstars', 'aria-label': res.kind === 'mission' ? `${res.stars} bintang` : '' });
    const pts = h('b', null, '0'), xp = h('b', null, '0'), coins = h('b', null, '0');
    const nm = res.next_mission_id && res.passed ? MQ.S.missions.find((m) => m.id === res.next_mission_id) : null;
    const actions = h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '14px' } },
      nm && h('button', { class: 'btn green', onclick: () => startQuiz({ kind: 'mission', ref: nm.id, title: nm.title, region: o.region }) }, 'Misi berikutnya ▶'),
      h('button', { class: res.passed && nm ? 'btn ghost' : 'btn orange', onclick: () => startQuiz(o) }, 'Main lagi ↻'),
      h('button', { class: 'btn ghost', onclick: st.back }, o.kind === 'daily' ? 'Kembali ke harian' : 'Kembali ke peta misi'));
    root.appendChild(h('div', { class: 'card result' },
      h('h1', null, title), h('p', { class: 'muted' }, `Jawaban benar: ${res.correct} dari ${res.total} (${res.pct}%)`), starsEl,
      h('div', { class: 'rewards' }, h('div', { class: 'reward' }, h('small', null, 'Poin'), '+', pts), h('div', { class: 'reward' }, h('small', null, 'XP'), '+', xp), h('div', { class: 'reward', id: 'coinbox' }, h('small', null, 'Koin'), '+', coins)),
      res.first_completion && h('p', null, '✅ Misi pertama kali selesai — poin & koin misi sudah masuk!'),
      res.region_completed && h('p', { class: 'chip gold' }, '🏰 Wilayah selesai! Boss Battle terbuka!'),
      res.boss_first && h('p', { class: 'chip gold' }, '🏅 Hadiah Boss Battle diterima!'),
      res.daily_all && h('p', { class: 'chip gold' }, '📅 Semua misi harian selesai! Hadiah diterima!'),
      leveled && h('div', { class: 'card gold' }, h('h2', null, `Naik level! Level ${levelAfter.cur.level}`), h('div', null, levelAfter.cur.emoji || '🎖️', ' ', levelAfter.cur.name)),
      (res.new_badges || []).length ? h('div', null, h('h3', null, 'Badge baru!'), res.new_badges.map((b) => h('span', { class: 'newbadge' }, b.emoji, ' ', b.name))) : null,
      !res.passed && res.kind === 'mission' && h('p', { class: 'muted' }, 'Kamu perlu minimal 50% jawaban benar untuk lulus. Tidak ada poin yang hilang — ayo coba lagi!'),
      actions));
    // animasi bertahap
    if (res.kind === 'mission') {
      for (let i = 0; i < 3; i++) { await MQ.sleep(380); starsEl.appendChild(h('span', { class: i < res.stars ? '' : 'off' }, '⭐')); if (i < res.stars) MQ.sfx.star(i); }
    }
    MQ.countUp(pts, res.points); MQ.countUp(xp, res.xp); MQ.countUp(coins, res.coins);
    if (res.passed || res.points > 0) { MQ.sfx.coin(); if (res.coins > 0) MQ.coinBurst(document.getElementById('coinbox') || root, 8); }
    if (res.passed) MQ.confetti(res.region_completed || res.boss_first ? 100 : 40);
    if (leveled || res.region_completed || (res.new_badges || []).length) { await MQ.sleep(500); MQ.sfx.level(); }
    window.scrollTo(0, 0);
  }

  /* ---------- HARIAN ---------- */
  async function viewDaily() {
    await refreshMe();
    const ds = await MQ.api.rpc('daily_status'), R = MQ.S.rules;
    const doneN = ds.quests.filter((q) => q.passed).length;
    return h('div', null,
      h('div', { class: 'card gold' }, h('h2', null, '📅 Misi Harian'),
        h('p', null, `Selesaikan ketiga tantangan hari ini untuk mendapat +${R.daily_points} poin dan +${R.coins_daily} koin.`),
        h('div', { class: 'row' }, h('span', { class: 'chip' }, `${doneN}/3 selesai`), h('span', { class: 'chip orange' }, `🔥 ${MQ.me.streak} hari berturut-turut`), ds.reward_claimed && h('span', { class: 'chip green' }, '✅ Hadiah sudah diterima'))),
      ds.quests.map((q) => {
        const meta = QUEST[q.quest];
        return h('div', { class: 'card dq' }, h('div', { class: 'em' }, meta.em),
          h('div', { class: 'grow' }, h('h3', { style: { margin: 0 } }, meta.name), h('div', { class: 'muted' }, meta.desc), q.passed && h('div', { class: 'pos' }, '✅ Selesai hari ini')),
          h('button', { class: q.passed ? 'btn ghost' : 'btn green', onclick: () => startQuiz({ kind: 'daily', quest: q.quest, title: meta.name }) }, q.passed ? 'Main lagi' : 'Mulai ▶'));
      }),
      h('p', { class: 'muted' }, 'Bermain 7 hari berturut-turut membuka badge Daily Warrior. Soal baru muncul setiap hari.'));
  }

  /* ---------- PERINGKAT ---------- */
  async function viewRank() {
    const st = { period: 'weekly', metric: 'points', scope: 'all' };
    const list = h('div'), box = h('div');
    const PER = { daily: 'Harian', weekly: 'Mingguan', monthly: 'Bulanan', all: 'Sepanjang masa' };
    const MET = { points: 'Total poin', xp: 'Total XP', missions: 'Misi selesai', stars: 'Bintang', badges: 'Badge' };
    const load = async () => {
      MQ.clear(list).appendChild(h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐')));
      try {
        const rows = await MQ.api.rpc('leaderboard', { p_period: st.period, p_metric: st.metric, p_class: st.scope === 'class' ? MQ.me.class_id : null, p_grade: null, p_limit: 50 });
        MQ.clear(list);
        if (!rows.length) { list.appendChild(h('p', { class: 'muted' }, 'Belum ada siswa di peringkat ini. Ayo jadi yang pertama!')); return; }
        const medal = (r) => (r === 1 ? '🥇' : r === 2 ? '🥈' : r === 3 ? '🥉' : r);
        const ul = h('ul', { class: 'lb' }, rows.map((r) => h('li', { class: r.is_me ? 'me' : '' }, h('span', { class: 'rk' }, medal(r.rank)), MQ.avatar(r.avatar, 44),
          h('span', { class: 'nm' }, r.full_name + (r.is_me ? ' (kamu)' : ''), h('small', null, `${r.class_name || 'Kelas ' + (r.grade || '')} · Level ${r.level}`)), h('span', { class: 'val' }, MQ.fmt(r.value)))));
        list.appendChild(ul);
        if (!rows.some((r) => r.is_me)) list.appendChild(h('p', { class: 'muted' }, 'Kamu belum masuk 50 besar periode ini. Terus bermain!'));
      } catch (e) { MQ.clear(list).appendChild(h('p', { class: 'err' }, e.message)); }
    };
    const draw = () => {
      MQ.clear(box);
      box.appendChild(h('div', { class: 'tabs' }, Object.entries(PER).map(([k, v]) => h('button', { class: 'tab', 'aria-selected': String(st.period === k), onclick: () => { st.period = k; draw(); load(); } }, v))));
      box.appendChild(h('div', { class: 'row', style: { marginBottom: '12px' } },
        h('label', { class: 'grow' }, h('span', { class: 'sr' }, 'Urutkan berdasarkan'), h('select', { onchange: (e) => { st.metric = e.target.value; load(); } }, Object.entries(MET).map(([k, v]) => h('option', { value: k, selected: st.metric === k }, v)))),
        h('div', { class: 'tabs', style: { margin: 0 } }, h('button', { class: 'tab', 'aria-selected': String(st.scope === 'all'), onclick: () => { st.scope = 'all'; draw(); load(); } }, 'Semua siswa'),
          !LOCAL && h('button', { class: 'tab', 'aria-selected': String(st.scope === 'class'), disabled: !MQ.me.class_id, onclick: () => { st.scope = 'class'; draw(); load(); } }, 'Kelas saya'))));
    };
    draw(); load();
    return h('div', null, h('div', { class: 'card' }, h('h2', null, '🏆 Papan Peringkat'), box, list),
      h('p', { class: 'muted' }, 'Peringkat dihitung ulang setiap periode. Total XP, level, dan badge kamu tetap tersimpan selamanya.'));
  }

  /* ---------- TOKO ---------- */
  async function viewShop() {
    await refreshMe();
    const CAT = { kostum: 'Kostum', aksesori: 'Aksesori', perlengkapan: 'Perlengkapan', hiasan: 'Hiasan profil' };
    let cat = MQ.shopCat || 'kostum';
    const holder = h('div');
    const draw = () => {
      const eq = (MQ.me.avatar && MQ.me.avatar.equipped) || {};
      MQ.clear(holder);
      holder.appendChild(h('div', { class: 'card sky row' }, MQ.avatar(MQ.me.avatar, 110), h('div', { class: 'grow' }, h('h2', null, '🛍️ Toko Petualang'),
        h('p', null, 'Tukar koin hasil misi dengan kostum dan perlengkapan. Koin tidak bisa dibeli dengan uang asli.'), h('span', { class: 'chip gold' }, '🪙 ', MQ.fmt(MQ.me.coins)))));
      holder.appendChild(h('div', { class: 'tabs' }, Object.entries(CAT).map(([k, v]) => h('button', { class: 'tab', 'aria-selected': String(cat === k), onclick: () => { cat = k; MQ.shopCat = k; draw(); } }, v))));
      holder.appendChild(h('div', { class: 'grid' }, MQ.S.shop.filter((i) => i.category === cat).map((it) => {
        const own = !!MQ.prog.inv[it.id], on = eq[it.slot] === it.id;
        let btn;
        if (!own) btn = h('button', { class: 'btn small green', disabled: MQ.me.coins < it.price, onclick: async (e) => { const bb = e.currentTarget; bb.disabled = true; try { await MQ.api.rpc('buy_item', { p_item: it.id }); MQ.sfx.coin(); MQ.toast(`${it.name} sudah jadi milikmu!`, 'good'); await refreshMe(); await MQ.api.rpc('equip_item', { p_item: it.id }); await refreshMe(); show('toko', viewShop); } catch (ex) { MQ.toast(ex.message, 'bad'); draw(); } } }, `Beli 🪙${it.price}`);
        else btn = h('button', { class: 'btn small ' + (on ? 'ghost' : 'orange'), onclick: async () => { try { await MQ.api.rpc(on ? 'unequip_slot' : 'equip_item', on ? { p_slot: it.slot } : { p_item: it.id }); MQ.sfx.click(); await refreshMe(); draw(); } catch (ex) { MQ.toast(ex.message, 'bad'); } } }, on ? 'Dipakai ✓' : 'Pakai');
        return h('div', { class: 'item' }, h('div', { class: 'em' }, it.emoji), h('strong', null, it.name), btn);
      })));
    };
    draw(); return holder;
  }

  /* ---------- PROFIL ---------- */
  async function viewProfile() {
    await refreshMe();
    let tab = 'ringkasan'; const holder = h('div'), body = h('div');
    const me = MQ.me, li = MQ.levelInfo(me.xp);
    const stat = (v, l) => h('div', { class: 'stat' }, h('b', null, v), h('span', null, l));
    const draw = async () => {
      MQ.clear(body);
      if (tab === 'ringkasan') {
        const eq = (me.avatar && me.avatar.equipped) || {}, SLOT = { hat: 'Topi', outfit: 'Baju', accessory: 'Aksesori', gear: 'Perlengkapan', frame: 'Bingkai' };
        body.appendChild(h('div', { class: 'grid', style: { marginBottom: '14px' } }, stat(MQ.fmt(me.points), 'Total poin'), stat(MQ.fmt(me.xp), 'Total XP'), stat(`${li.cur.level}`, li.cur.name), stat(MQ.fmt(me.coins), 'Koin'),
          stat(me.missions_done, 'Misi selesai'), stat(me.stars_total, 'Bintang'), stat(Object.keys(MQ.prog.badges).length, 'Badge'), stat(me.streak, 'Hari beruntun')));
        if (LOCAL) body.appendChild(backupCard());
        body.appendChild(h('div', { class: 'card' }, h('h3', null, 'Pilih karakter'), h('div', { class: 'row' }, Object.entries(MQ.BASES).map(([k, e]) => h('button', { class: 'btn small ' + (me.avatar.base === k ? 'orange' : 'ghost'), 'aria-label': k, onclick: async () => { try { await MQ.api.rpc('set_avatar_base', { p_base: k }); MQ.sfx.click(); await refreshMe(); show('profil', viewProfile); } catch (ex) { MQ.toast(ex.message, 'bad'); } } }, e)))));
        body.appendChild(h('div', { class: 'card' }, h('h3', null, 'Yang sedang dipakai'),
          Object.keys(eq).length ? h('div', { class: 'row' }, Object.entries(eq).map(([slot, id]) => { const it = MQ.S.shop.find((x) => x.id === id); return h('button', { class: 'chip', title: 'Lepas', onclick: async () => { try { await MQ.api.rpc('unequip_slot', { p_slot: slot }); await refreshMe(); show('profil', viewProfile); } catch (ex) { MQ.toast(ex.message, 'bad'); } } }, (it ? it.emoji + ' ' + it.name : id) + ' ✖'); })) : h('p', { class: 'muted' }, 'Belum ada. Kunjungi toko untuk berdandan!'),
          h('div', { style: { marginTop: '10px' } }, h('button', { class: 'btn small', onclick: () => { location.hash = '#/toko'; } }, '🛍️ Ke toko'))));
      } else if (tab === 'badge') {
        body.appendChild(h('p', { class: 'muted' }, `${Object.keys(MQ.prog.badges).length} dari ${MQ.S.badges.length} badge terkumpul.`));
        body.appendChild(h('div', { class: 'grid' }, MQ.S.badges.map((b) => { const got = MQ.prog.badges[b.code]; return h('div', { class: 'badge' + (got ? '' : ' locked') }, h('b', null, b.emoji), h('strong', null, b.name), h('small', null, b.description), got && h('small', null, '✓ ' + MQ.dateTime(got.earned_at))); })));
      } else {
        MQ.clear(body).appendChild(h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐')));
        try {
          const [at, lg] = await Promise.all([
            MQ.api.sel('attempts', '*', (q) => q.eq('student_id', me.id).eq('status', 'finished').order('finished_at', { ascending: false }).limit(30)),
            MQ.api.sel('point_ledger', '*', (q) => q.eq('student_id', me.id).order('created_at', { ascending: false }).limit(40))]);
          const name = (a) => a.kind === 'mission' ? ((MQ.S.missions.find((m) => m.id === a.mission_id) || {}).title || 'Misi') : a.kind === 'boss' ? 'Boss Battle ' + ((MQ.S.regions.find((r) => r.id === a.region_id) || {}).name || '') : 'Harian: ' + ((QUEST[a.quest] || {}).name || '');
          MQ.clear(body);
          body.appendChild(h('div', { class: 'card' }, h('h3', null, 'Riwayat permainan'), at.length ? h('div', { class: 'table-wrap' }, h('table', { class: 'hist' }, h('thead', null, h('tr', null, ['Waktu', 'Permainan', 'Benar', 'Bintang', 'Poin'].map((t) => h('th', null, t)))),
            h('tbody', null, at.map((a) => h('tr', null, h('td', null, MQ.dateTime(a.finished_at)), h('td', null, name(a)), h('td', null, `${a.correct}/${a.total}`), h('td', null, a.kind === 'mission' ? MQ.stars(a.stars) : (a.passed ? '✅' : '—')), h('td', null, '+' + a.points_earned)))))) : h('p', { class: 'muted' }, 'Belum ada permainan. Ayo mulai misi pertamamu!')));
          body.appendChild(h('div', { class: 'card' }, h('h3', null, 'Riwayat poin, XP, dan koin'), lg.length ? h('div', { class: 'table-wrap' }, h('table', { class: 'hist' }, h('thead', null, h('tr', null, ['Waktu', 'Keterangan', 'Poin', 'XP', 'Koin'].map((t) => h('th', null, t)))),
            h('tbody', null, lg.map((l) => h('tr', null, h('td', null, MQ.dateTime(l.created_at)), h('td', null, ledgerName(l)), ...['points', 'xp', 'coins'].map((k) => h('td', { class: l[k] > 0 ? 'pos' : l[k] < 0 ? 'neg' : '' }, l[k] ? (l[k] > 0 ? '+' : '') + l[k] : '·'))))))) : h('p', { class: 'muted' }, 'Belum ada transaksi.')));
        } catch (e) { MQ.clear(body).appendChild(h('p', { class: 'err' }, e.message)); }
      }
    };
    const tabBtn = (id, label) => h('button', { class: 'tab', 'aria-selected': String(tab === id), onclick: () => { tab = id; redraw(); } }, label);
    const head = h('div');
    const redraw = () => { MQ.clear(head).appendChild(h('div', { class: 'tabs' }, tabBtn('ringkasan', 'Ringkasan'), tabBtn('badge', 'Badge'), tabBtn('riwayat', 'Riwayat'))); draw(); };
    holder.appendChild(h('div', { class: 'card green row' }, MQ.avatar(me.avatar, 120), h('div', { class: 'grow' }, h('h1', { style: { margin: 0 } }, me.full_name),
      h('div', { class: 'row' }, h('span', { class: 'chip' }, me.cls ? me.cls.name : 'Kelas ' + (me.grade || '-')), h('span', { class: 'chip gold' }, `Level ${li.cur.level} · ${li.cur.name}`), h('button', { class: 'btn small ghost', onclick: async () => { await MQ.api.signOut(); } }, 'Keluar')),
      h('div', { class: 'xpbar', style: { marginTop: '10px' } }, h('i', { style: { width: li.pct + '%' } })),
      h('div', { class: 'xplabel' }, li.next ? `${MQ.fmt(li.next.min_xp - me.xp)} XP lagi menuju ${li.next.name}` : 'Level tertinggi! 👑'))));
    holder.appendChild(head); holder.appendChild(body); redraw();
    return holder;
  }
  function ledgerName(l) {
    const K = { answer: 'Jawaban benar', bonus: 'Bonus tanpa bantuan', mission: 'Misi selesai' + (l.note ? ': ' + l.note : ''), region: 'Wilayah selesai', boss: 'Boss Battle', daily: 'Misi harian lengkap', bonus_coins: 'Bonus 5 misi', stars: 'Bintang baru', purchase: l.note || 'Pembelian', adjust: 'Koreksi guru' + (l.note ? ': ' + l.note : '') };
    return K[l.kind] || l.kind;
  }
  MQ.ledgerName = ledgerName;
  MQ.route = route;
})();
